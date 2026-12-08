"""Checks for contributor-ready docs and deterministic ROADMAP projections."""
from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class PlanProjectionAndDocsTests(unittest.TestCase):
    def test_required_contributor_docs_exist(self) -> None:
        for rel in ('AGENTS.md', 'PROGRESS.md', 'BLOCKERS.md', 'README.md', 'CONTRIBUTING.md', 'ROADMAP.md'):
            path = ROOT / rel
            self.assertTrue(path.is_file(), f'Missing required contributor file: {rel}')
            self.assertTrue(path.read_text(encoding='utf-8').strip(), f'Empty file: {rel}')

    def test_roadmap_opens_with_north_star_and_observable_milestones(self) -> None:
        plan = json.loads((ROOT / 'plan' / 'tasks.json').read_text(encoding='utf-8'))
        direction = plan.get('direction')
        self.assertIsInstance(direction, dict, 'plan/tasks.json must define top-level direction')
        self.assertTrue(direction.get('northStar'), 'direction.northStar must be non-empty')
        milestones = direction.get('milestones', [])
        self.assertGreaterEqual(len(milestones), 4, 'direction.milestones must define at least 4 milestones')
        roadmap = (ROOT / 'ROADMAP.md').read_text(encoding='utf-8')
        self.assertIn('## 12-Month North Star', roadmap)
        self.assertIn('## Milestones', roadmap)
        for item in milestones:
            self.assertIn(item['id'], roadmap)
            self.assertIn(item['title'], roadmap)
            self.assertTrue(item.get('observableOutcomes'), f"Milestone {item['id']} missing observableOutcomes")

    def test_readme_covers_pitch_status_run_and_tanduna_contribution(self) -> None:
        readme = (ROOT / 'README.md').read_text(encoding='utf-8')
        self.assertIn('tanduna.com', readme)
        self.assertIn('CONTRIBUTING.md', readme)
        self.assertIn('unittest discover -s tests', readme)
        self.assertIn('AGPL-3.0', readme)


if __name__ == '__main__':
    unittest.main()
