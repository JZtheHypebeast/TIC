"""Tests for Ollama preflight diagnostics."""

import json
import unittest
from urllib.error import URLError
from unittest.mock import Mock, patch

from app.services.llm.client import LLMClient


class LLMClientTest(unittest.TestCase):
    def test_connection_refused_explains_how_to_start_and_verify_ollama(self):
        refusal = URLError(ConnectionRefusedError(10061, "actively refused"))
        client = LLMClient(provider="ollama", enabled=True)

        with patch("app.services.llm.client.urlopen", side_effect=refusal):
            with self.assertRaisesRegex(RuntimeError, "ollama serve") as raised:
                client.ensure_ready()

        message = str(raised.exception)
        self.assertIn("Ollama is required but not reachable at http://localhost:11434", message)
        self.assertIn("connection was refused", message)
        self.assertIn("ollama list", message)
        self.assertIn("ollama pull llama3.1:8b", message)

    def test_non_refused_errors_keep_the_original_diagnostic(self):
        timeout = URLError(TimeoutError("request timed out"))
        client = LLMClient(provider="ollama", enabled=True)

        with patch("app.services.llm.client.urlopen", side_effect=timeout):
            with self.assertRaisesRegex(RuntimeError, "request timed out") as raised:
                client.ensure_ready()

        self.assertNotIn("connection was refused", str(raised.exception))

    def test_reachable_ollama_without_models_identifies_the_missing_model(self):
        response = Mock()
        response.__enter__ = Mock(return_value=response)
        response.__exit__ = Mock(return_value=False)
        response.read.return_value = json.dumps({"models": []}).encode()
        client = LLMClient(provider="ollama", enabled=True, model="llama3.1")

        with patch("app.services.llm.client.urlopen", return_value=response):
            with patch.object(client, "_probe_ollama_generate", return_value=False):
                with patch.object(client, "_probe_openai_compat", return_value=False):
                    with self.assertRaisesRegex(RuntimeError, "ollama pull llama3.1"):
                        client.ensure_ready()


if __name__ == "__main__":
    unittest.main()
