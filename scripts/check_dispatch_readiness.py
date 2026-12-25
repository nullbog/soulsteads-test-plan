#!/usr/bin/env python3
"""Evaluate a test plan's recorded prerequisite receipts only; never dispatch or execute a test."""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SCOPE_FIELDS = ('run_id', 'fixture_id', 'baseline', 'builds', 'lane', 'roles', 'device')


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def identity_map(value):
    return isinstance(value, dict) and bool(value) and all(nonempty(k) and nonempty(v) for k, v in value.items())


def scope_valid(scope):
    return (isinstance(scope, dict) and all(k in scope for k in SCOPE_FIELDS)
            and all(nonempty(scope[k]) for k in ('run_id', 'fixture_id', 'baseline', 'lane', 'device'))
            and identity_map(scope['builds']) and identity_map(scope['roles']))


def matching(receipt, scope):
    if not isinstance(receipt, dict) or not scope_valid(receipt.get('scope')):
        return False
    if any(receipt['scope'][k] != scope[k] for k in SCOPE_FIELDS):
        return False
    evidence = receipt.get('evidence')
    return isinstance(evidence, list) and bool(evidence) and all(nonempty(link) for link in evidence)


def assess(case, contract, scope, receipts):
    """Return a metadata-only decision for one specific requested case and test lane.

    Receipts must be produced by a reviewed fixture preflight or actual prerequisite
    result. This checker compares declarations; it cannot verify runtime evidence,
    grant permission, or replace the independent reviewer or executor.
    """
    tid = case['test_id']
    if not scope_valid(scope):
        return {'test_id': tid, 'dispatchable': False, 'blocked': ['missing exact run/fixture/build/lane/role/device scope']}
    if not isinstance(receipts, list):
        return {'test_id': tid, 'dispatchable': False, 'blocked': ['receipts must be a list of reviewed records']}
    rule = contract['cases'].get(tid, {})
    blocked = []
    if rule.get('allowed_lanes') and scope['lane'] not in rule['allowed_lanes']:
        blocked.append('requested lane does not cover this case; record local observations separately')
    if rule.get('physical_phone_required') and scope['device'] != 'physical-phone':
        blocked.append('combined case requires actual physical-phone evidence, not emulation')
    if any(key not in scope['builds'] for key in rule.get('required_build_keys', [])) or len(scope['builds']) < rule.get('min_builds', 1):
        blocked.append('required product build identities missing')
    roles = rule.get('required_roles', [])
    if any(r not in scope['roles'] for r in roles):
        blocked.append('required fixture roles missing')
    elif len({scope['roles'][r] for r in roles}) != len(roles):
        blocked.append('required fixture roles must be independently identified')

    def has(kind, name, allowed_statuses):
        # For an ordering waiver or gate, record evidence of the owner's explicit
        # decision. A waived/failed/blocked fixture receipt never establishes readiness.
        # Require exactly one current scoped record. Conflicting/duplicate records
        # must be reconciled by the reviewer, not silently choose an older pass.
        records = [r for r in receipts if isinstance(r, dict) and r.get('kind') == kind
                   and r.get('name') == name and scope_valid(r.get('scope'))
                   and all(r['scope'][k] == scope[k] for k in SCOPE_FIELDS)]
        return (len(records) == 1 and matching(records[0], scope)
                and records[0].get('status') in allowed_statuses
                and nonempty(records[0].get('reviewed_by')))

    if not has('preflight', tid, {'pass'}):
        blocked.append('case-specific fixture preflight missing')
    if case.get('human_gate') and not has('human-gate', tid, {'approved'}):
        blocked.append('required human decision missing')
    for dep in case.get('depends_on', []):
        if not has('ordering-result', dep, {'pass', 'waived'}):
            blocked.append(f'ordering prerequisite {dep} missing')
    for req in rule.get('required_receipts', []):
        if not has('fixture', req, {'pass'}):
            blocked.append(f'matching passed fixture receipt missing: {req}')
    return {'test_id': tid, 'dispatchable': not blocked, 'blocked': blocked}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest', type=Path, help='generated test manifest JSON')
    parser.add_argument('request', type=Path, help='one exact case request and reviewed fixture receipt JSON')
    args = parser.parse_args()
    try:
        manifest = json.loads(args.manifest.read_text())
        request = json.loads(args.request.read_text())
        contract = json.loads((ROOT / 'reference/dispatch-prerequisites.json').read_text())
        if not isinstance(request, dict) or not nonempty(request.get('test_id')):
            raise ValueError('missing test_id')
        cases = [x for x in manifest['tests'] if x['test_id'] == request['test_id']]
        if len(cases) != 1:
            raise ValueError('test ID must resolve to exactly one manifest entry')
        decision = assess(cases[0], contract, request.get('scope'), request.get('receipts'))
    except (OSError, ValueError, TypeError, KeyError) as error:
        print(json.dumps({'dispatchable': False, 'blocked': [f'invalid readiness input: {error}']}))
        return 2
    print(json.dumps(decision, indent=2))
    return 0 if decision['dispatchable'] else 1


if __name__ == '__main__':
    sys.exit(main())
