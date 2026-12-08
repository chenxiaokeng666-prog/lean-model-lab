#!/usr/bin/env python3
"""Check technique catalog source URLs for broken or weak links.

Runs an offline format and duplicate check by default. The ``--online`` flag
performs an opt-in, manual-only HTTP HEAD reachability check and must never be
used in CI or automated tests.
"""
from __future__ import annotations

import argparse
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any, Callable

ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = str(ROOT / 'src')
if SRC_DIR not in sys.path:
    sys.path.insert(0, SRC_DIR)

from lean_model_lab.research_catalog import CATALOG  # noqa: E402


def check_url(url: Any) -> list[str]:
    """Validate a single catalog source URL offline and return any errors."""
    if not isinstance(url, str) or not url.strip():
        return ['URL must be a non-empty string']

    parsed = urllib.parse.urlparse(url)
    errors: list[str] = []

    if parsed.scheme != 'https':
        errors.append(f'scheme must be "https" (got {parsed.scheme!r})')
    if not parsed.netloc or not parsed.hostname:
        errors.append('URL must include a host')
    if parsed.username is not None or parsed.password is not None:
        errors.append('URL must not contain credentials (username/password)')
    if parsed.query or '?' in url.split('#', 1)[0]:
        errors.append('URL must not contain a query string')
    if parsed.fragment or '#' in url:
        errors.append('URL must not contain a fragment')

    return errors


def collect_catalog_sources() -> list[dict[str, Any]]:
    """Return {'id', 'url'} entries from CATALOG['sources']."""
    sources: list[dict[str, Any]] = []
    for entry in CATALOG.get('sources', []):
        sources.append({
            'id': entry.get('id'),
            'url': entry.get('url'),
        })
    return sources


def check_online_url(
    url: str,
    timeout: float = 10.0,
    urlopen: Callable[..., Any] | None = None,
) -> str | None:
    """Issue an HTTP HEAD request to check reachability; return error string or None."""
    opener = urlopen if urlopen is not None else urllib.request.urlopen
    request = urllib.request.Request(url, method='HEAD')
    try:
        response = opener(request, timeout=timeout)
    except urllib.error.HTTPError as exc:
        code = exc.code
        close = getattr(exc, 'close', None)
        if callable(close):
            close()
        if code == 405:
            return None
        return f'HTTP {code}: {exc.reason}'
    except urllib.error.URLError as exc:
        return f'URL error: {exc.reason}'
    except TimeoutError as exc:
        return f'timeout: {exc}'
    except OSError as exc:
        return f'network error: {exc}'

    try:
        status = getattr(response, 'status', None)
        if status is None and hasattr(response, 'getcode'):
            status = response.getcode()
    finally:
        close = getattr(response, 'close', None)
        if callable(close):
            close()

    if status is None:
        return 'missing HTTP status'
    if status == 405 or 200 <= status < 400:
        return None
    if status >= 400:
        return f'HTTP {status}'
    return f'unexpected HTTP status {status}'


def check_sources(
    sources: list[dict[str, Any]],
    online: bool = False,
    timeout: float = 10.0,
    urlopen: Callable[..., Any] | None = None,
) -> list[str]:
    """Validate source URLs, flag duplicate URLs, and optionally check reachability."""
    errors: list[str] = []
    seen_urls: dict[str, str] = {}
    checked_online: set[str] = set()

    for idx, entry in enumerate(sources):
        source_id = str(entry.get('id') or f'sources[{idx}]')
        url = entry.get('url')
        url_label = url if isinstance(url, str) and url else repr(url)

        url_errors = check_url(url)
        for err in url_errors:
            errors.append(f'{source_id} ({url_label}): {err}')

        if isinstance(url, str) and url.strip():
            normalized = url.strip()
            if normalized in seen_urls:
                first_id = seen_urls[normalized]
                errors.append(
                    f'{source_id} ({normalized}): duplicate URL (also used by {first_id})'
                )
            else:
                seen_urls[normalized] = source_id

            if online and not url_errors and normalized not in checked_online:
                checked_online.add(normalized)
                online_err = check_online_url(normalized, timeout=timeout, urlopen=urlopen)
                if online_err is not None:
                    errors.append(
                        f'{source_id} ({normalized}): online check failed: {online_err}'
                    )

    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        '--online',
        action='store_true',
        help='Opt-in manual reachability check via HTTP HEAD (never run in CI).',
    )
    parser.add_argument(
        '--timeout',
        type=float,
        default=10.0,
        help='Per-request timeout in seconds for --online checks (default: 10.0).',
    )
    args = parser.parse_args(argv)

    sources = collect_catalog_sources()
    errors = check_sources(sources, online=args.online, timeout=args.timeout)
    mode = 'online' if args.online else 'offline'
    if errors:
        print(f'FAIL: {len(errors)} errors\n' + '\n'.join(f'- {e}' for e in errors))
        return 1
    print(f'PASS: checked {len(sources)} catalog source URLs ({mode})')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
