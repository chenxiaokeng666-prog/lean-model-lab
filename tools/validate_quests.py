#!/usr/bin/env python3
"""Validate tanduna/quests.json schema and contributor quest invariants."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
QUEST_ID_RE = re.compile(r'^Q-\d{3}$')
GITHUB_ISSUE_RE = re.compile(r'^https://github\.com/thepianistdirector/lean-model-lab/issues/[1-9]\d*$')
DIFFICULTIES = {'easy', 'medium', 'hard'}
MILESTONES = {'M2', 'M3', 'M4', 'M5'}
STATUSES = {'OPEN', 'DONE'}
REQUIRED_TOP_KEYS = {'schema_version', 'project', 'repo', 'tanduna_url', 'quests'}
REQUIRED_QUEST_KEYS = {
    'id',
    'title',
    'objective',
    'acceptance_criteria',
    'scope_paths',
    'test_command',
    'expected_deliverable',
    'difficulty',
    'milestone',
    'labels',
    'github_issue',
    'status',
}


def _nonempty_str(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _is_safe_rel_path(value: Any) -> bool:
    if not _nonempty_str(value):
        return False
    if value.startswith('/') or value.startswith('\\'):
        return False
    parts = Path(value).parts
    return bool(parts) and '..' not in parts


def validate_quests_data(data: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ['top level must be a JSON object']
    missing_top = sorted(REQUIRED_TOP_KEYS - set(data))
    if missing_top:
        errors.append(f'missing top-level keys: {", ".join(missing_top)}')
    if data.get('schema_version') != 1:
        errors.append('schema_version must be 1')
    if data.get('project') != 'lean-model-lab':
        errors.append('project must be lean-model-lab')
    if not _nonempty_str(data.get('repo')) or not str(data.get('repo')).startswith('https://github.com/'):
        errors.append('repo must be an https://github.com/ URL')
    if not _nonempty_str(data.get('tanduna_url')) or not str(data.get('tanduna_url')).startswith('https://tanduna.com/'):
        errors.append('tanduna_url must be an https://tanduna.com/ URL')

    quests = data.get('quests')
    if not isinstance(quests, list) or not all(isinstance(q, dict) for q in quests):
        return errors + ['quests must be a list of objects']
    if not 6 <= len(quests) <= 12:
        errors.append(f'quest count must be between 6 and 12 (found {len(quests)})')

    seen_ids: set[str] = set()
    seen_titles: set[str] = set()
    seen_issues: set[str] = set()
    for idx, q in enumerate(quests):
        label = str(q.get('id', f'quests[{idx}]'))
        missing = sorted(REQUIRED_QUEST_KEYS - set(q))
        if missing:
            errors.append(f'{label}: missing keys: {", ".join(missing)}')
            continue
        qid = q['id']
        if not isinstance(qid, str) or not QUEST_ID_RE.fullmatch(qid):
            errors.append(f'{label}: id must match Q-NNN')
        elif qid in seen_ids:
            errors.append(f'{label}: duplicate quest id')
        else:
            seen_ids.add(qid)

        title = q['title']
        if not _nonempty_str(title):
            errors.append(f'{label}: title must be non-empty')
        else:
            norm = title.strip().lower()
            if norm in seen_titles:
                errors.append(f'{label}: duplicate quest title')
            seen_titles.add(norm)

        for field in ('objective', 'test_command', 'expected_deliverable'):
            if not _nonempty_str(q[field]):
                errors.append(f'{label}: {field} must be a non-empty string')

        criteria = q['acceptance_criteria']
        if not isinstance(criteria, list) or not criteria or not all(_nonempty_str(c) for c in criteria):
            errors.append(f'{label}: acceptance_criteria must be a non-empty list of strings')

        paths = q['scope_paths']
        if not isinstance(paths, list) or not paths or not all(_is_safe_rel_path(p) for p in paths):
            errors.append(f'{label}: scope_paths must be a non-empty list of safe relative paths')

        difficulty = q['difficulty']
        if not isinstance(difficulty, str) or difficulty not in DIFFICULTIES:
            errors.append(f'{label}: difficulty must be one of {sorted(DIFFICULTIES)}')

        milestone = q['milestone']
        if not isinstance(milestone, str) or milestone not in MILESTONES:
            errors.append(f'{label}: milestone must be one of {sorted(MILESTONES)}')

        labels = q['labels']
        if not isinstance(labels, list) or not all(_nonempty_str(lb) for lb in labels) or 'quest' not in labels:
            errors.append(f'{label}: labels must be a string list containing "quest"')
        elif difficulty == 'easy' and 'good first issue' not in labels:
            errors.append(f'{label}: easy quests must include "good first issue" label')

        status = q['status']
        if not isinstance(status, str) or status not in STATUSES:
            errors.append(f'{label}: status must be one of {sorted(STATUSES)}')

        gh_issue = q['github_issue']
        if not isinstance(gh_issue, str) or not GITHUB_ISSUE_RE.fullmatch(gh_issue):
            errors.append(f'{label}: github_issue must be a positive numeric GitHub issue URL for lean-model-lab')
        elif gh_issue in seen_issues:
            errors.append(f'{label}: duplicate github_issue URL')
        else:
            seen_issues.add(gh_issue)

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    args = parser.parse_args()
    quests_path = args.root.resolve() / 'tanduna' / 'quests.json'
    if not quests_path.is_file():
        print(f'FAIL: missing {quests_path}')
        return 1
    try:
        data = json.loads(quests_path.read_text(encoding='utf-8'))
    except ValueError as exc:
        print(f'FAIL: invalid JSON in {quests_path}: {exc}')
        return 1
    errors = validate_quests_data(data)
    if errors:
        print(f'FAIL: {len(errors)} errors\n' + '\n'.join(f'- {e}' for e in errors))
        return 1
    print(f"PASS: {len(data['quests'])} Tanduna contributor quests validated in tanduna/quests.json")
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
