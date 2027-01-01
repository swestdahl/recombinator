"""Offline checks for append-only research review events."""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
TRANSITIONS = {
    'pending': {'accepted', 'partially accepted', 'rejected', 'superseded'},
    'partially accepted': {'accepted', 'superseded'},
    'accepted': {'superseded'},
    'rejected': set(),
    'superseded': set(),
}


def pin(value):
    return isinstance(value, str) and re.fullmatch('[a-f0-9]{40}', value) and int(value, 16)


def filled(value):
    return isinstance(value, str) and bool(value.strip())


def check(data):
    assert type(data['schema_version']) is int and data['schema_version'] == 1
    assert isinstance(data['records'], list) and data['records']
    prior = {}
    owners = {}
    for row in data['records']:
        pr, status = row['pr'], row['status']
        assert type(pr) is int and pr > 0 and status in TRANSITIONS
        assert all(filled(row[k]) for k in ('project', 'lesson', 'limitations', 'next_investigation'))
        for field in ('history_gap', 'defects', 'corrections', 'finding'):
            assert row[field] is None or filled(row[field])
        if pr in prior:
            old = prior[pr]
            assert status in TRANSITIONS[old['status']], pr
            assert all(row[k] == old[k] for k in ('project', 'submission'))
        prior[pr] = row
        assert pin(row['submission']) or (pr <= 6 and row['submission'] is None and row['history_gap'])
        pins = row['evidence']
        assert isinstance(pins, dict) and 'recombinator' in pins and all(map(pin, pins.values()))
        if row['project'] in ('GP-001', 'QS-001'):
            assert pin(pins['fingerprint'])
        fixes = row['corrective_commits']
        assert isinstance(fixes, list) and all(map(pin, fixes)) and len(set(fixes)) == len(fixes)
        for field in ('files', 'regression', 'unavailable'):
            assert isinstance(row[field], list) and all(map(filled, row[field]))
        assert row['files']
        for name in row['files']:
            path = (HERE / name).resolve()
            assert path.is_relative_to(HERE) and path.is_file(), name
        if fixes or row['corrections']:
            assert row['regression'] and row['defects'] and row['corrections']
        for field in ('accepted_head', 'integration'):
            assert row[field] is None or pin(row[field])
        tests = row['tests']
        assert isinstance(tests, list)
        for test in tests:
            assert filled(test['command']) and filled(test['scope']) and test['result'] in ('pass', 'fail')
        if status in ('accepted', 'partially accepted'):
            assert row['finding'] and row['integration'] and row['accepted_head'] == pins['recombinator']
            assert owners.setdefault(row['accepted_head'], pr) == pr
            passed = {t['command'] for t in tests if t['result'] == 'pass'}
            assert passed and passed.issuperset(row['regression'])
        elif status != 'superseded':
            assert row['accepted_head'] is None and row['integration'] is None
    return prior


def verify():
    manifest = json.loads((HERE / 'manifest.json').read_text())
    assert manifest['acceptance_ledger'] == 'acceptance-ledger.json'
    data = json.loads((HERE / manifest['acceptance_ledger']).read_text())
    current = check(data)
    assert set(range(1, 13)) <= current.keys()
    for project in ('GP-001', 'QS-001'):
        entry = current[manifest['projects'][project]['accepted_pr']]
        assert entry['project'] == project and entry['status'] == 'accepted'
    # Each mutation must fail independently, including a transition out of acceptance.
    sample = next(r for r in data['records'] if r['pr'] == 11 and r['status'] == 'accepted')
    for mutation in ({}, {'status': 'pending', 'integration': None, 'accepted_head': None}):
        try:
            check(dict(data, records=[sample, dict(sample, **mutation)]))
        except AssertionError:
            continue
        raise AssertionError(mutation)
    for mutation in ({'files': ['absent.file']}, {'tests': []}, {'regression': []},
                     {'evidence': {}}, {'integration': 'main'}, {'status': 'approved'}):
        try:
            check(dict(data, records=[dict(sample, **mutation)]))
        except AssertionError:
            continue
        raise AssertionError(mutation)
