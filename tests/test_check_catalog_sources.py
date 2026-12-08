"""Unit tests for tools/check_catalog_sources.py (strictly offline)."""
from __future__ import annotations

import contextlib
import importlib.util
import io
import unittest
import urllib.error
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
CHECKER_PATH = ROOT / 'tools' / 'check_catalog_sources.py'


def _load_checker():
    spec = importlib.util.spec_from_file_location('check_catalog_sources_tool', CHECKER_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class CheckUrlTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tool = _load_checker()

    def test_valid_https_url_passes(self) -> None:
        self.assertEqual(self.tool.check_url('https://arxiv.org/abs/2205.14135'), [])
        self.assertEqual(self.tool.check_url('https://github.com/example/repo'), [])

    def test_http_scheme_rejected(self) -> None:
        errors = self.tool.check_url('http://arxiv.org/abs/2205.14135')
        self.assertTrue(errors)
        self.assertTrue(any('https' in err for err in errors))

    def test_credentials_rejected(self) -> None:
        for bad in (
            'https://user:pass@example.com/paper',
            'https://user@example.com/paper',
            'https://:pass@example.com/paper',
        ):
            errors = self.tool.check_url(bad)
            self.assertTrue(errors, bad)

    def test_query_string_rejected(self) -> None:
        errors = self.tool.check_url('https://example.com/paper?utm_source=test')
        self.assertTrue(errors)
        self.assertTrue(any('query' in err for err in errors))

    def test_fragment_rejected(self) -> None:
        errors = self.tool.check_url('https://example.com/paper#section-1')
        self.assertTrue(errors)
        self.assertTrue(any('fragment' in err for err in errors))

    def test_empty_or_missing_url_rejected(self) -> None:
        for bad in ('', '   ', None, 123):
            errors = self.tool.check_url(bad)
            self.assertTrue(errors, repr(bad))

    def test_missing_host_rejected(self) -> None:
        for bad in ('https:///abs/2205.14135', 'https://', 'https:arxiv.org/abs/2205.14135'):
            errors = self.tool.check_url(bad)
            self.assertTrue(errors, bad)


class CheckSourcesTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tool = _load_checker()

    def test_clean_fixture_list_passes(self) -> None:
        fixtures = [
            {'id': 'src-a', 'url': 'https://arxiv.org/abs/2205.14135'},
            {'id': 'src-b', 'url': 'https://github.com/example/project'},
        ]
        self.assertEqual(self.tool.check_sources(fixtures), [])

    def test_bad_entry_in_fixture_list_flagged_with_id_and_url(self) -> None:
        fixtures = [
            {'id': 'src-ok', 'url': 'https://arxiv.org/abs/2205.14135'},
            {'id': 'src-bad', 'url': 'http://example.com/paper?ref=1#top'},
        ]
        errors = self.tool.check_sources(fixtures)
        self.assertGreaterEqual(len(errors), 3)
        for err in errors:
            self.assertIn('src-bad', err)
            self.assertIn('http://example.com/paper?ref=1#top', err)

    def test_missing_url_entry_flagged(self) -> None:
        fixtures = [{'id': 'src-missing'}]
        errors = self.tool.check_sources(fixtures)
        self.assertEqual(len(errors), 1)
        self.assertIn('src-missing', errors[0])

    def test_duplicate_urls_flagged_mentioning_both_ids(self) -> None:
        fixtures = [
            {'id': 'src-first', 'url': 'https://arxiv.org/abs/2205.14135'},
            {'id': 'src-second', 'url': 'https://arxiv.org/abs/2205.14135'},
        ]
        errors = self.tool.check_sources(fixtures)
        self.assertEqual(len(errors), 1)
        self.assertIn('src-first', errors[0])
        self.assertIn('src-second', errors[0])
        self.assertIn('https://arxiv.org/abs/2205.14135', errors[0])

    def test_duplicate_urls_with_surrounding_whitespace_flagged(self) -> None:
        fixtures = [
            {'id': 'src-first', 'url': 'https://arxiv.org/abs/2205.14135'},
            {'id': 'src-second', 'url': 'https://arxiv.org/abs/2205.14135  '},
        ]
        errors = self.tool.check_sources(fixtures)
        self.assertTrue(
            any('src-first' in e and 'src-second' in e and 'duplicate' in e for e in errors),
            errors,
        )


class OnlineCheckStubTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tool = _load_checker()

    def test_online_status_200_passes_and_uses_head(self) -> None:
        calls: list[tuple[str, str, float]] = []

        def stub_urlopen(req, timeout=None):
            calls.append((req.full_url, req.get_method(), timeout))
            return SimpleNamespace(status=200)

        fixtures = [
            {'id': 'src-1', 'url': 'https://example.com/a'},
            {'id': 'src-2', 'url': 'https://example.com/b'},
        ]
        errors = self.tool.check_sources(fixtures, online=True, timeout=3.5, urlopen=stub_urlopen)
        self.assertEqual(errors, [])
        self.assertEqual(
            calls,
            [
                ('https://example.com/a', 'HEAD', 3.5),
                ('https://example.com/b', 'HEAD', 3.5),
            ],
        )

    def test_online_checks_each_distinct_url_once(self) -> None:
        calls: list[str] = []

        def stub_urlopen(req, timeout=None):
            calls.append(req.full_url)
            return SimpleNamespace(status=200)

        fixtures = [
            {'id': 'src-1', 'url': 'https://example.com/dup'},
            {'id': 'src-2', 'url': 'https://example.com/dup'},
        ]
        errors = self.tool.check_sources(fixtures, online=True, urlopen=stub_urlopen)
        self.assertEqual(calls, ['https://example.com/dup'])
        self.assertEqual(len(errors), 1)
        self.assertIn('duplicate', errors[0])

    def test_online_url_error_fails(self) -> None:
        def stub_urlopen(req, timeout=None):
            raise urllib.error.URLError('connection refused')

        fixtures = [{'id': 'src-err', 'url': 'https://example.com/unreachable'}]
        errors = self.tool.check_sources(fixtures, online=True, urlopen=stub_urlopen)
        self.assertEqual(len(errors), 1)
        self.assertIn('src-err', errors[0])
        self.assertIn('https://example.com/unreachable', errors[0])

    def test_online_http_404_fails(self) -> None:
        def stub_urlopen(req, timeout=None):
            raise urllib.error.HTTPError(req.full_url, 404, 'Not Found', hdrs=None, fp=None)

        fixtures = [{'id': 'src-404', 'url': 'https://example.com/missing'}]
        errors = self.tool.check_sources(fixtures, online=True, urlopen=stub_urlopen)
        self.assertEqual(len(errors), 1)
        self.assertIn('src-404', errors[0])
        self.assertIn('404', errors[0])

    def test_online_http_405_counts_as_reachable(self) -> None:
        def stub_urlopen(req, timeout=None):
            raise urllib.error.HTTPError(
                req.full_url, 405, 'Method Not Allowed', hdrs=None, fp=None
            )

        fixtures = [{'id': 'src-405', 'url': 'https://example.com/no-head'}]
        errors = self.tool.check_sources(fixtures, online=True, urlopen=stub_urlopen)
        self.assertEqual(errors, [])


class RealCatalogOfflineTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tool = _load_checker()

    def test_real_catalog_passes_offline(self) -> None:
        self.assertTrue(CHECKER_PATH.is_file(), 'Missing tools/check_catalog_sources.py')
        sources = self.tool.collect_catalog_sources()
        self.assertGreaterEqual(len(sources), 50)
        errors = self.tool.check_sources(sources)
        self.assertEqual(errors, [], f'Unexpected catalog source errors: {errors}')

    def test_main_offline_returns_zero(self) -> None:
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = self.tool.main([])
        self.assertEqual(rc, 0)
        output = buf.getvalue().strip()
        self.assertTrue(output.startswith('PASS: checked '), output)
        self.assertIn('(offline)', output)


if __name__ == '__main__':
    unittest.main()
