"""Parse and validate IP addresses from manual input or text documents."""

from __future__ import annotations

from dataclasses import dataclass, field
import ipaddress
import re
from typing import Iterable


@dataclass(frozen=True)
class ParsedAddress:
    """A normalized public address and every line where it appeared."""

    address: str
    line_numbers: tuple[int, ...]


@dataclass(frozen=True)
class InputError:
    """A structured input problem, optionally tied to a source line/value."""

    code: str
    message: str
    line_number: int | None = None
    value: str | None = None


@dataclass
class ParseResult:
    """Addresses accepted for lookup and input errors encountered."""

    addresses: list[ParsedAddress] = field(default_factory=list)
    errors: list[InputError] = field(default_factory=list)


# Capture address-like runs from prose, list items, and Markdown table cells.
# Requiring a dot or colon below avoids interpreting ordinary integers as IPs.
_TOKEN_RE = re.compile(r"(?<![A-Za-z0-9_])[0-9A-Fa-f:.]+(?![A-Za-z0-9_])")


def parse_manual_ip(text: str) -> ParseResult:
    """Parse exactly one manually entered, globally routable IPv4 or IPv6 IP."""
    raw = text.strip() if isinstance(text, str) else ""
    result = ParseResult()
    if not raw:
        result.errors.append(InputError("empty_input", "Enter an IP address."))
        return result

    try:
        address = ipaddress.ip_address(raw)
    except ValueError:
        result.errors.append(InputError("invalid_ip", "Input must be one valid IPv4 or IPv6 address.", 1, raw))
        return result

    if not address.is_global:
        result.errors.append(
            InputError("non_global_ip", "Only globally routable public IP addresses can be looked up.", 1, raw)
        )
        return result

    result.addresses.append(ParsedAddress(str(address), (1,)))
    return result


def parse_ip_text(text: str) -> ParseResult:
    """Parse IP-like tokens in text, retaining their one-based source lines."""
    result = ParseResult()
    locations: dict[str, list[int]] = {}

    for line_number, line in enumerate(text.splitlines(), start=1):
        for match in _TOKEN_RE.finditer(line):
            token = _trim_sentence_punctuation(match.group())
            if "." not in token and ":" not in token:
                continue
            # Markdown horizontal rules and delimiter-like text are not IPs.
            if not any(character.isdigit() for character in token):
                continue
            try:
                address = ipaddress.ip_address(token)
            except ValueError:
                result.errors.append(
                    InputError("invalid_ip", f"'{token}' is not a valid IPv4 or IPv6 address.", line_number, token)
                )
                continue

            normalized = str(address)
            if not address.is_global:
                result.errors.append(
                    InputError(
                        "non_global_ip",
                        f"'{normalized}' is not a globally routable public IP address.",
                        line_number,
                        token,
                    )
                )
                continue
            source_lines = locations.setdefault(normalized, [])
            if line_number not in source_lines:
                source_lines.append(line_number)

    result.addresses = [
        ParsedAddress(address, tuple(lines)) for address, lines in locations.items()
    ]
    return result


def _trim_sentence_punctuation(token: str) -> str:
    """Drop a single trailing sentence period without altering IPv6 syntax."""
    if token.endswith(".") and not token.endswith(".."):
        return token[:-1]
    return token


def merge_parse_results(results: Iterable[ParseResult]) -> ParseResult:
    """Combine parsed rows while deduplicating addresses and preserving lines."""
    locations: dict[str, list[int]] = {}
    errors: list[InputError] = []
    for result in results:
        errors.extend(result.errors)
        for parsed in result.addresses:
            locations.setdefault(parsed.address, []).extend(parsed.line_numbers)
    return ParseResult(
        addresses=[
            ParsedAddress(address, tuple(dict.fromkeys(lines)))
            for address, lines in locations.items()
        ],
        errors=errors,
    )
