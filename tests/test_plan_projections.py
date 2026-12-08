"""Validation tests for the ambitious 12-month ROADMAP projection."""
from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class PlanProjectionTests(unittest.TestCase):
    def test_roadmap_opens_with_vision_conditions_and_quarterly_milestones(self) -> None:
        plan = json.loads((ROOT / 'plan' / 'tasks.json').read_text(encoding='utf-8'))
        direction = plan.get('direction')
        self.assertIsInstance(direction, dict, 'plan/tasks.json must define top-level direction')
        for field in ('whatChangesForUsers', 'northStar', 'firstUsers', 'v1Proof', 'outOfScope'):
            self.assertTrue(direction.get(field), f'direction.{field} must be non-empty')
        self.assertGreaterEqual(len(direction.get('whatMustBeTrue', [])), 3)
        milestones = direction.get('milestones', [])
        self.assertGreaterEqual(len(milestones), 5, 'direction.milestones must define the full M1-M5 arc')
        roadmap = (ROOT / 'ROADMAP.md').read_text(encoding='utf-8')
        self.assertIn('## 12-Month Vision: What Changes for Users', roadmap)
        self.assertIn('### What Must Be True to Hit This', roadmap)
        self.assertIn('## 12-Month Quarterly Roadmap & Milestones', roadmap)
        for item in milestones:
            self.assertIn(item['id'], roadmap)
            self.assertIn(item['title'], roadmap)
            self.assertTrue(item.get('userCanDo'), f"Milestone {item['id']} missing userCanDo")
            self.assertTrue(item.get('whatShips'), f"Milestone {item['id']} missing whatShips")
            self.assertTrue(item.get('observableOutcomes'), f"Milestone {item['id']} missing observableOutcomes")


if __name__ == '__main__':
    unittest.main()
