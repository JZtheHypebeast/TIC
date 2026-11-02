"""Shared helpers for pipeline orchestration."""

from __future__ import annotations

import logging
import inspect
from contextlib import contextmanager
from pathlib import Path
from typing import Any

from app.models.results import PipelineResult
from app.reporting.builders.pdf_layout import organization_name, report_marking
from app.services.export.elastic_exporter import export_to_elastic
from app.services.export.json_exporter import export_json
from app.services.export.markdown_exporter import export_markdown
from app.storage.repository import Repository


def run_pipeline(
    *,
    category: str,
    collector,
    markdown_builder=None,
    pdf_builder=None,
    repository: Repository,
    logger: logging.Logger,
    config: dict[str, Any],
) -> PipelineResult:
    """Execute a category pipeline with shared persistence/export behavior.

    The run's readable result is a designed PDF when `pdf_builder` is given, otherwise Markdown.
    """
    run_info = repository.create_run_dir(category)
    logs_root = repository.results_root.parent / "logs"
    run_log_path = logs_root / run_info.date_key / f"{category}_{run_info.time_key}.log"
    with run_log_context(logger, run_log_path):
        logger.info("Running pipeline for category=%s", category)
        logger.debug("Pipeline run directory=%s", run_info.run_dir)

        try:
            payload = _invoke_collector(
                collector=collector,
                config=config,
                logger=logger,
                run_dir=run_info.run_dir,
                repository=repository,
            )
            markdown = markdown_builder(payload) if markdown_builder is not None else ""
            document = pdf_builder(payload, organization=organization_name(config), marking=report_marking(config, category)) if pdf_builder is not None else None
        except Exception:
            # The web UI only shows the exception message; keep the traceback in the run log.
            logger.exception("Pipeline category=%s failed", category)
            raise

        artifacts = {"json": export_json(repository, run_info.run_dir / f"{category}.json", payload)}
        if markdown_builder is not None:
            artifacts["markdown"] = export_markdown(repository, run_info.run_dir / f"{category}.md", markdown)
        if document is not None:
            artifacts["pdf"] = repository.write_bytes(run_info.run_dir / f"{category}.pdf", document)
        artifacts["log"] = run_log_path
        json_path = artifacts["json"]

        siem_cfg = config.get("siem", {}) if isinstance(config, dict) else {}
        if isinstance(siem_cfg, dict):
            export_result = export_to_elastic(
                payload=payload,
                endpoint=str(siem_cfg.get("elastic_endpoint", "http://localhost:9200")),
                index_name=str(siem_cfg.get("index_name", f"tic_{category}")),
                enabled=bool(siem_cfg.get("enabled", False)),
                api_key=siem_cfg.get("api_key"),
                username=siem_cfg.get("username"),
                password=siem_cfg.get("password"),
                dry_run=bool(siem_cfg.get("dry_run", True)),
                timeout_seconds=int(siem_cfg.get("timeout_seconds", 15)),
                max_retries=int(siem_cfg.get("max_retries", 3)),
                retry_backoff_seconds=float(siem_cfg.get("retry_backoff_seconds", 0.5)),
                batch_size=int(siem_cfg.get("batch_size", 100)),
            )
            artifacts["elastic_result"] = repository.write_json(json_path.parent / "elastic_export.json", export_result)

        logger.info("Completed pipeline category=%s run_dir=%s", category, run_info.run_dir)
        return PipelineResult(
            category=category,
            run_info=run_info,
            payload=payload,
            markdown=markdown,
            artifacts=artifacts,
        )


def _invoke_collector(
    *,
    collector,
    config: dict[str, Any],
    logger: logging.Logger,
    run_dir,
    repository: Repository,
) -> dict[str, Any]:
    """Invoke collector with compatible arguments based on its signature."""
    params = inspect.signature(collector).parameters
    kwargs: dict[str, Any] = {}
    if "logger" in params:
        kwargs["logger"] = logger
    if "run_dir" in params:
        kwargs["run_dir"] = run_dir
    if "repository" in params:
        kwargs["repository"] = repository
    return collector(config, **kwargs)


@contextmanager
def run_log_context(logger: logging.Logger, log_path: Path):
    """Attach a per-run file handler for detailed pipeline diagnostics."""
    log_path.parent.mkdir(parents=True, exist_ok=True)
    handler = logging.FileHandler(log_path, encoding="utf-8")
    handler.setLevel(logging.DEBUG)
    handler.setFormatter(
        logging.Formatter(
            fmt="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
    )
    logger.addHandler(handler)
    try:
        yield
    finally:
        logger.removeHandler(handler)
        handler.close()
