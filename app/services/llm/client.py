"""LLM client for offline-safe operation with optional Ollama integration."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from app.core.http import reachable_loopback_url


@dataclass
class LLMClient:
    """LLM client with deterministic stub mode and optional local provider mode."""

    provider: str = "stub"
    model: str = "local-placeholder"
    enabled: bool = False
    host: str = "http://localhost:11434"
    timeout_seconds: int = 120
    temperature: float = 0.2
    num_ctx: int = 12288
    """Context window in tokens. Ollama otherwise falls back to a small default and silently
    drops the start of longer prompts, which is where the instructions and schema live."""
    num_predict: int = 3072
    """Output token cap, so a runaway generation ends instead of running into the timeout."""
    extra_headers: dict[str, str] = field(default_factory=dict)
    _validated: bool = field(default=False, init=False, repr=False)
    _api_mode: str | None = field(default=None, init=False, repr=False)
    _base_url: str | None = field(default=None, init=False, repr=False)

    def ensure_ready(self) -> None:
        """Public preflight check for provider availability/configuration."""
        self._ensure_ready()

    def summarize(self, prompt: str, context: dict[str, Any] | None = None) -> str:
        """Return summarized text in stub mode or via provider integration."""
        _ = context
        self._ensure_ready()

        payload = self._post_generate(
            prompt=prompt,
            format_spec=None,
            options={"temperature": self.temperature},
        )
        response = payload.get("response")
        if isinstance(response, str) and response.strip():
            return response.strip()
        raise RuntimeError("Ollama returned an empty text response.")

    def generate_json(
        self,
        *,
        prompt: str,
        system_instruction: str | None = None,
        schema: Any = None,
        temperature: float | None = None,
    ) -> dict[str, Any] | None:
        """Generate a JSON object from an LLM prompt with graceful fallback."""
        merged_prompt = f"{system_instruction}\n\n{prompt}" if system_instruction else prompt
        self._ensure_ready()

        payload = self._post_generate(
            prompt=merged_prompt,
            format_spec=schema if schema is not None else "json",
            options={"temperature": self.temperature if temperature is None else temperature},
        )
        raw_response = payload.get("response")
        if not isinstance(raw_response, str):
            raise RuntimeError("Ollama returned no JSON response content.")

        parsed = _extract_json_object(raw_response)
        if parsed is None:
            raise RuntimeError("Ollama response did not contain valid JSON.")
        return parsed

    def _post_generate(self, *, prompt: str, format_spec: Any, options: dict[str, Any] | None) -> dict[str, Any]:
        """POST to provider API and return parsed top-level JSON response."""
        if self.provider != "ollama":
            raise RuntimeError(f"Unsupported LLM provider '{self.provider}'. Ollama is required.")

        if self._api_mode == "ollama_api":
            return self._post_ollama_generate(prompt=prompt, format_spec=format_spec, options=options)
        if self._api_mode == "openai_compat":
            return self._post_openai_compat(prompt=prompt, format_spec=format_spec, options=options)

        # Fallback in case ensure_ready was not called.
        try:
            return self._post_ollama_generate(prompt=prompt, format_spec=format_spec, options=options)
        except RuntimeError as exc:
            if "HTTP Error 404" not in str(exc):
                raise
            return self._post_openai_compat(prompt=prompt, format_spec=format_spec, options=options)

    def _post_ollama_generate(self, *, prompt: str, format_spec: Any, options: dict[str, Any] | None) -> dict[str, Any]:
        """Call Ollama native /api/generate endpoint."""
        body: dict[str, Any] = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
            "options": {**self._model_options(), **(options or {})},
        }
        if format_spec is not None:
            body["format"] = format_spec

        encoded = json.dumps(body).encode("utf-8")
        headers = {"Content-Type": "application/json", **self.extra_headers}
        request = Request(self._url("/api/generate"), data=encoded, headers=headers, method="POST")
        try:
            with urlopen(request, timeout=self.timeout_seconds) as response:
                raw = response.read().decode("utf-8", errors="replace")
            parsed = json.loads(raw)
            return parsed if isinstance(parsed, dict) else {}
        except (OSError, URLError, HTTPError, json.JSONDecodeError) as exc:
            raise RuntimeError(f"Failed to call Ollama generate API at {self.host}: {exc}") from exc

    def _post_openai_compat(self, *, prompt: str, format_spec: Any, options: dict[str, Any] | None) -> dict[str, Any]:
        """Call OpenAI-compatible /v1/chat/completions endpoint and adapt output shape."""
        body: dict[str, Any] = {
            "model": self.model,
            "messages": [{"role": "user", "content": prompt}],
            "stream": False,
            "max_tokens": self.num_predict,
        }
        if isinstance(options, dict) and "temperature" in options:
            body["temperature"] = options["temperature"]
        if format_spec is not None:
            body["response_format"] = {"type": "json_object"}

        encoded = json.dumps(body).encode("utf-8")
        headers = {"Content-Type": "application/json", **self.extra_headers}
        request = Request(self._url("/v1/chat/completions"), data=encoded, headers=headers, method="POST")
        try:
            with urlopen(request, timeout=self.timeout_seconds) as response:
                raw = response.read().decode("utf-8", errors="replace")
            parsed = json.loads(raw)
            if not isinstance(parsed, dict):
                return {}
            choices = parsed.get("choices", [])
            if not isinstance(choices, list) or not choices:
                return {}
            first = choices[0]
            if not isinstance(first, dict):
                return {}
            message = first.get("message", {})
            if not isinstance(message, dict):
                return {}
            content = message.get("content")
            return {"response": content} if isinstance(content, str) else {}
        except (OSError, URLError, HTTPError, json.JSONDecodeError) as exc:
            raise RuntimeError(f"Failed to call Ollama OpenAI-compatible API at {self.host}: {exc}") from exc

    def _ensure_ready(self) -> None:
        """Validate that Ollama is configured and reachable before use."""
        if not self.enabled:
            raise RuntimeError("LLM is required but disabled. Enable `llm.enabled: true`.")
        if self.provider != "ollama":
            raise RuntimeError(f"LLM provider must be `ollama`, got `{self.provider}`.")
        if self._validated:
            return

        # Resolved on every validation, so a server started after a failed check is found again.
        self._base_url = reachable_loopback_url(self.host.rstrip("/"))
        discovered_models: list[str] = []
        tags_ok = False
        request = Request(self._url("/api/tags"), method="GET")
        try:
            with urlopen(request, timeout=self.timeout_seconds) as response:
                raw = response.read().decode("utf-8", errors="replace")
            parsed = json.loads(raw)
            if not isinstance(parsed, dict):
                raise RuntimeError("Unexpected Ollama /api/tags response format.")
            tags_ok = True
            discovered_models = _extract_ollama_models(parsed)
        except (OSError, URLError, HTTPError, json.JSONDecodeError):
            # Fallback for OpenAI-compatible-only deployments.
            compat_request = Request(self._url("/v1/models"), method="GET")
            try:
                with urlopen(compat_request, timeout=self.timeout_seconds) as response:
                    raw = response.read().decode("utf-8", errors="replace")
                parsed = json.loads(raw)
                if not isinstance(parsed, dict):
                    raise RuntimeError("Unexpected /v1/models response format.")
                discovered_models = _extract_openai_models(parsed)
            except (OSError, URLError, HTTPError, json.JSONDecodeError) as exc:
                raise RuntimeError(_ollama_connection_error(self.host, exc)) from exc

        resolved_model = _resolve_model(self.model, discovered_models)
        if resolved_model is not None and resolved_model != self.model:
            self.model = resolved_model

        # Probe actual generation endpoint once to avoid late-run failures.
        if self._probe_ollama_generate():
            self._api_mode = "ollama_api"
        elif self._probe_openai_compat():
            self._api_mode = "openai_compat"
        else:
            model_hint = ""
            if discovered_models:
                preview = ", ".join(discovered_models[:8])
                model_hint = f" Available models: {preview}"
            else:
                model_hint = f" No models were discovered. Pull the configured model with `ollama pull {self.model}`."
            raise RuntimeError(
                f"Ollama is reachable at {self.host} but no generation endpoint worked "
                f"for model '{self.model}'. Check host path and pull model.{model_hint}"
            )
        self._validated = True

    def _url(self, path: str) -> str:
        """Endpoint URL on the configured host, through the loopback address that answers."""
        if self._base_url is None:
            self._base_url = reachable_loopback_url(self.host.rstrip("/"))
        return f"{self._base_url}{path}"

    def _model_options(self) -> dict[str, Any]:
        """Ollama runtime options sent with every native call, the probe included, so the
        model loads once with the same context size instead of reloading on the first real call."""
        return {"num_ctx": self.num_ctx, "num_predict": self.num_predict}

    def _probe_ollama_generate(self) -> bool:
        """Probe native Ollama generate endpoint for this model."""
        # Collection can take several minutes between this preflight and the first real call; keep the model
        # loaded across that gap instead of Ollama's 5-minute default. Real calls restore the default.
        body = {"model": self.model, "prompt": "ping", "stream": False, "keep_alive": "15m", "options": {**self._model_options(), "num_predict": 8}}
        encoded = json.dumps(body).encode("utf-8")
        headers = {"Content-Type": "application/json", **self.extra_headers}
        request = Request(self._url("/api/generate"), data=encoded, headers=headers, method="POST")
        try:
            with urlopen(request, timeout=min(self.timeout_seconds, 30)) as response:
                raw = response.read().decode("utf-8", errors="replace")
            parsed = json.loads(raw)
            return isinstance(parsed, dict) and isinstance(parsed.get("response"), str)
        except (OSError, URLError, HTTPError, json.JSONDecodeError):
            return False

    def _probe_openai_compat(self) -> bool:
        """Probe OpenAI-compatible chat completions endpoint for this model."""
        body = {
            "model": self.model,
            "messages": [{"role": "user", "content": "ping"}],
            "stream": False,
            "temperature": self.temperature,
        }
        encoded = json.dumps(body).encode("utf-8")
        headers = {"Content-Type": "application/json", **self.extra_headers}
        request = Request(
            self._url("/v1/chat/completions"),
            data=encoded,
            headers=headers,
            method="POST",
        )
        try:
            with urlopen(request, timeout=min(self.timeout_seconds, 30)) as response:
                raw = response.read().decode("utf-8", errors="replace")
            parsed = json.loads(raw)
            if not isinstance(parsed, dict):
                return False
            choices = parsed.get("choices", [])
            if not isinstance(choices, list) or not choices:
                return False
            first = choices[0]
            if not isinstance(first, dict):
                return False
            message = first.get("message", {})
            return isinstance(message, dict) and isinstance(message.get("content"), str)
        except (OSError, URLError, HTTPError, json.JSONDecodeError):
            return False


def _ollama_connection_error(host: str, error: Exception) -> str:
    """Make a refused local connection actionable while retaining other errors."""
    reason = getattr(error, "reason", error)
    error_number = getattr(reason, "winerror", None) or getattr(reason, "errno", None)
    connection_refused = isinstance(reason, ConnectionRefusedError) or error_number in {10061, 111}
    message = f"Ollama is required but not reachable at {host}: {error}"
    if not connection_refused:
        return message

    return (
        f"{message}\n"
        "The connection was refused, so Ollama is not running or is not listening on this address. "
        "Start the Ollama app, or run `ollama serve` in a terminal, then verify it with `ollama list`. "
        "If no model is listed, pull the configured model (for example, `ollama pull llama3.1:8b`) "
        "and run the TIC system check again."
    )


def _extract_ollama_models(payload: dict[str, Any]) -> list[str]:
    """Extract model names from Ollama /api/tags response."""
    models = payload.get("models", [])
    if not isinstance(models, list):
        return []
    out: list[str] = []
    for item in models:
        if not isinstance(item, dict):
            continue
        name = item.get("name")
        if isinstance(name, str) and name.strip():
            out.append(name.strip())
    return out


def _extract_openai_models(payload: dict[str, Any]) -> list[str]:
    """Extract model identifiers from OpenAI-compatible /v1/models response."""
    models = payload.get("data", [])
    if not isinstance(models, list):
        return []
    out: list[str] = []
    for item in models:
        if not isinstance(item, dict):
            continue
        model_id = item.get("id")
        if isinstance(model_id, str) and model_id.strip():
            out.append(model_id.strip())
    return out


def _resolve_model(requested: str, available: list[str]) -> str | None:
    """Resolve configured model against discovered available model names."""
    if not available:
        return requested

    req = requested.strip()
    if not req:
        return available[0]

    # Exact match.
    for candidate in available:
        if candidate == req:
            return candidate

    req_lower = req.lower()
    available_lower = {candidate.lower(): candidate for candidate in available}
    if req_lower in available_lower:
        return available_lower[req_lower]

    # Match by base model name (before ':').
    req_base = req_lower.split(":", 1)[0]
    for candidate in available:
        cand_lower = candidate.lower()
        cand_base = cand_lower.split(":", 1)[0]
        if cand_base == req_base:
            return candidate
        if cand_lower.startswith(req_base) or req_base.startswith(cand_base):
            return candidate

    return None


def _extract_json_object(text: str) -> dict[str, Any] | None:
    """Extract a JSON object from raw LLM response text."""
    try:
        parsed = json.loads(text)
        return parsed if isinstance(parsed, dict) else None
    except json.JSONDecodeError:
        start = text.find("{")
        end = text.rfind("}")
        if start >= 0 and end > start:
            try:
                parsed = json.loads(text[start : end + 1])
                return parsed if isinstance(parsed, dict) else None
            except json.JSONDecodeError:
                return None
        return None
