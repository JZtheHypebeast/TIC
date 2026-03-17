"""Application entrypoint for TIC CLI."""

from __future__ import annotations

import sys
from pathlib import Path

# Allow `python app/main.py` execution while keeping absolute imports stable.
if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.cli.menu import MenuApp
from app.core.logging import configure_logging
from app.core.paths import AppPaths
from app.core.settings import load_settings
from app.storage.repository import Repository


def main() -> None:
    """Initialize app dependencies and launch CLI."""
    project_root = Path(__file__).resolve().parent.parent
    paths = AppPaths.from_project_root(project_root)

    settings = load_settings(paths.config_dir)
    logger = configure_logging(settings.log_level())

    repository = Repository(results_root=paths.results_dir)
    menu = MenuApp(repository=repository, logger=logger, config=settings.data)
    menu.run()


if __name__ == "__main__":
    main()
