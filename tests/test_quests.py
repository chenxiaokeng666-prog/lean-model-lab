"""Validation tests for the Tanduna contributor quests catalog."""
from __future__ import annotations

import copy
import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VALIDATOR_PATH = ROOT / 'tools' / 'validate_quests.py'


def _load_validator():
    spec = importlib.util.spec_from_file_location('validate_quests_tool', VALIDATOR_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class QuestsCatalogTests(unittest.TestCase):
    def test_quests_catalog_and_validator_exist_and_pass(self) -> None:
        self.assertTrue(VALIDATOR_PATH.is_file(), 'Missing tools/validate_quests.py')
        quests_path = ROOT / 'tanduna' / 'quests.json'
        self.assertTrue(quests_path.is_file(), 'Missing tanduna/quests.json')
        tool = _load_validator()
        data = json.loads(quests_path.read_text(encoding='utf-8'))
        errors = tool.validate_quests_data(data)
        self.assertEqual(errors, [], f'Unexpected quest validation errors: {errors}')
        self.assertTrue(6 <= len(data['quests']) <= 12)

    def test_validator_rejects_missing_fields_duplicates_and_bad_paths(self) -> None:
        tool = _load_validator()
        base = json.loads((ROOT / 'tanduna' / 'quests.json').read_text(encoding='utf-8'))

        bad_diff = copy.deepcopy(base)
        bad_diff['quests'][0]['difficulty'] = 'impossible'
        self.assertTrue(tool.validate_quests_data(bad_diff))

        dup_id = copy.deepcopy(base)
        dup_id['quests'][1]['id'] = dup_id['quests'][0]['id']
        self.assertTrue(tool.validate_quests_data(dup_id))

        bad_path = copy.deepcopy(base)
        bad_path['quests'][0]['scope_paths'] = ['../outside.py']
        self.assertTrue(tool.validate_quests_data(bad_path))

        missing_label = copy.deepcopy(base)
        missing_label['quests'][0]['labels'] = ['enhancement']
        self.assertTrue(tool.validate_quests_data(missing_label))


if __name__ == '__main__':
    unittest.main()
