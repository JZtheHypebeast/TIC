"""Safe enumeration and reading of IP indicator input files."""

from __future__ import annotations

from pathlib import Path

from .input_parser import InputError, ParseResult, parse_ip_text


SUPPORTED_SUFFIXES = frozenset({".txt", ".md"})


def list_ip_files(inbox_dir: str | Path) -> list[Path]:
    """List direct regular .txt/.md children of an inbox in stable name order.

    The directory is never traversed recursively. Symlinks are excluded so an
    inbox entry cannot redirect reads outside the supplied directory.
    """
    inbox = Path(inbox_dir)
    try:
        entries = list(inbox.iterdir())
    except (OSError, TypeError, ValueError):
        return []

    files: list[Path] = []
    for entry in entries:
        if entry.suffix.lower() not in SUPPORTED_SUFFIXES or entry.is_symlink():
            continue
        try:
            if entry.is_file():
                files.append(entry)
        except OSError:
            continue
    return sorted(files, key=lambda path: path.name.casefold())


def parse_ip_file(path: str | Path) -> ParseResult:
    """Read and parse one supported UTF-8 text or Markdown file.

    Source files are read only. The function does not move, rename, or delete
    them; callers own any later lifecycle decision.
    """
    result = ParseResult()
    try:
        source = Path(path)
    except (TypeError, ValueError):
        result.errors.append(InputError("invalid_path", "The input file path is invalid."))
        return result

    if source.suffix.lower() not in SUPPORTED_SUFFIXES:
        result.errors.append(
            InputError("unsupported_extension", "Input files must use the .txt or .md extension.", value=str(source))
        )
        return result
    if source.is_symlink():
        result.errors.append(InputError("not_regular_file", "Symbolic links are not accepted as input files.", value=str(source)))
        return result
    try:
        if not source.is_file():
            result.errors.append(InputError("not_regular_file", "The input path is not a regular file.", value=str(source)))
            return result
        content = source.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        result.errors.append(InputError("invalid_encoding", "The file must contain UTF-8 text.", value=str(source)))
        return result
    except OSError as exc:
        result.errors.append(
            InputError("read_error", f"Could not read the input file: {exc.strerror or 'I/O error'}.", value=str(source))
        )
        return result

    return parse_ip_text(content)
