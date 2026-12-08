"""Repository hygiene checks for license header, CI workflow, and review model allowlist."""
from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class RepoHygieneTests(unittest.TestCase):
    def test_license_is_agpl3_without_leading_whitespace(self) -> None:
        text = (ROOT / 'LICENSE').read_text(encoding='utf-8')
        self.assertTrue(
            text.startswith('GNU AFFERO GENERAL PUBLIC LICENSE\n'),
            'LICENSE must start immediately with GNU AFFERO GENERAL PUBLIC LICENSE (no leading whitespace)',
        )
        self.assertIn('Version 3, 19 November 2007', text)
        self.assertIn('Free Software Foundation, Inc.', text)

    def test_ci_workflow_runs_plan_and_unit_tests(self) -> None:
        ci_path = ROOT / '.github' / 'workflows' / 'ci.yml'
        self.assertTrue(ci_path.is_file(), 'Missing .github/workflows/ci.yml')
        content = ci_path.read_text(encoding='utf-8')
        self.assertIn('tools/validate_plan.py --self-test', content)
        self.assertIn('unittest discover -s tests', content)

    def test_review_models_allowlist_maps_current_families(self) -> None:
        allowlist_path = ROOT / '.github' / 'review-models.json'
        self.assertTrue(allowlist_path.is_file(), 'Missing .github/review-models.json')
        data = json.loads(allowlist_path.read_text(encoding='utf-8'))
        self.assertEqual(data.get('claude-opus-5-5'), 'anthropic')
        self.assertEqual(data.get('gpt-6.2-astra'), 'openai')
        self.assertEqual(data.get('gemini-4-neon'), 'google')


if __name__ == '__main__':
    unittest.main()
