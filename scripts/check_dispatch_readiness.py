#!/usr/bin/env python3
"""Evaluate a test plan's recorded prerequisite receipts only; never dispatch or execute a test."""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SCOPE_FIELDS = ('run_id', 'fixture_id', 'baseline', 'builds', 'lane', 'roles', 'device')


def read_json(path):
    """Reject duplicate keys instead of silently accepting the last decision."""
    def unique(pairs):
        record = {}
        for key, value in pairs:
            if key in record:
                raise ValueError(f'duplicate JSON field {key}')
            record[key] = value
        return record
    return json.loads(path.read_text(), object_pairs_hook=unique)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def identity_map(value):
    return (isinstance(value, dict) and bool(value)
            and all(nonempty(k) and nonempty(v) and k.strip() == k and v.strip() == v
                    for k, v in value.items()))


def scope_valid(scope):
    return (isinstance(scope, dict) and all(k in scope for k in SCOPE_FIELDS)
            and all(nonempty(scope[k]) for k in ('run_id', 'fixture_id', 'baseline', 'lane', 'device'))
            and ('variant' not in scope or nonempty(scope['variant']))
            and ('model' not in scope or nonempty(scope['model']))
            and identity_map(scope['builds']) and identity_map(scope['roles']))


def required_receipts(case, rule):
    yield 'preflight', case['test_id'], ('pass',)
    if case.get('human_gate'):
        yield 'human-gate', case['test_id'], ('approved',)
    for dep in case.get('depends_on', []):
        yield 'ordering-result', dep, ('pass', 'waived')
    for name in rule.get('required_receipts', []):
        yield 'fixture', name, ('pass',)


def matching(receipt, scope):
    if not isinstance(receipt, dict) or not scope_valid(receipt.get('scope')):
        return False
    if receipt['scope'] != scope:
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
    if case.get('fixture_requirements', {}) != rule:
        blocked.append('case fixture requirements have changed')
    if case.get('variants'):
        variant = scope.get('variant', '')
        if not rule:
            blocked.append('missing fixture rule for variant case')
        if variant not in case['variants']:
            blocked.append('an exact named variant is required')
        if rule.get('variant_build') and variant not in scope['builds']:
            blocked.append('requested variant has no matching product build')
        if rule.get('variant_is_lane') and variant != scope['lane']:
            blocked.append('variant must match the selected lane')
        if rule.get('variant_lane_prefix') and not variant.startswith(scope['lane'] + '-'):
            blocked.append('packaged variant must match the selected engine')
        if rule.get('variant_model') and (not scope.get('model') or
                                         scope['model'] != rule['variant_model'].get(variant)):
            blocked.append('variant requires its exact served model ID')
    elif 'variant' in scope:
        blocked.append('case has no named variants')
    if rule.get('lane_build') and scope['lane'] not in scope['builds']:
        blocked.append('missing build identity for selected engine')
    if rule.get('allowed_lanes') and scope['lane'] not in rule['allowed_lanes']:
        blocked.append('requested lane does not cover this case; record local observations separately')
    if rule.get('physical_phone_required') and scope['device'] != 'physical-phone':
        blocked.append('combined case requires actual physical-phone evidence, not emulation')
    if any(key not in scope['builds'] for key in rule.get('required_build_keys', [])) or len(scope['builds']) < rule.get('min_builds', 1):
        blocked.append('required product build identities missing')
    roles = rule.get('required_roles', [])
    if any(r not in scope['roles'] for r in roles):
        blocked.append('required fixture roles missing')
    elif len({scope['roles'][r].casefold() for r in roles}) != len(roles):
        blocked.append('required fixture roles must be independently identified')

    def has(kind, name, allowed_statuses):
        # For an ordering waiver or gate, record evidence of the owner's explicit
        # decision. A waived/failed/blocked fixture receipt never establishes readiness.
        # Require exactly one current scoped record. Conflicting/duplicate records
        # must be reconciled by the reviewer, not silently choose an older pass.
        records = [r for r in receipts if isinstance(r, dict) and r.get('kind') == kind
                   and r.get('name') == name and scope_valid(r.get('scope'))
                   and r['scope'] == scope]
        return (len(records) == 1 and matching(records[0], scope)
                and records[0].get('status') in allowed_statuses
                and nonempty(records[0].get('reviewed_by')))

    for kind, name, statuses in required_receipts(case, rule):
        if not has(kind, name, statuses):
            blocked.append({
                'preflight': 'case-specific fixture preflight missing',
                'human-gate': 'required human decision missing',
                'ordering-result': f'ordering prerequisite {name} missing',
                'fixture': f'matching passed fixture receipt missing: {name}',
            }[kind])
    return {'test_id': tid, 'dispatchable': not blocked, 'blocked': blocked}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest', type=Path, help='generated test manifest JSON')
    parser.add_argument('request', type=Path, help='one exact case request and reviewed fixture receipt JSON')
    args = parser.parse_args()
    try:
        manifest = read_json(args.manifest)
        request = read_json(args.request)
        contract = read_json(ROOT / 'reference/dispatch-prerequisites.json')
        if not isinstance(request, dict) or not nonempty(request.get('test_id')):
            raise ValueError('missing test_id')
        cases = [x for x in manifest['tests'] if x['test_id'] == request['test_id']]
        if len(cases) != 1:
            raise ValueError('test ID must resolve to exactly one manifest entry')
        from plan import cases as current_cases
        if cases[0] != current_cases()[request['test_id']][0]:
            raise ValueError('stale case or execution metadata, rebuild the test manifest')
        decision = assess(cases[0], contract, request.get('scope'), request.get('receipts'))
    except (OSError, ValueError, TypeError, KeyError) as error:
        print(json.dumps({'dispatchable': False, 'blocked': [f'invalid readiness input: {error}']}))
        return 2
    print(json.dumps(decision, indent=2))
    return 0 if decision['dispatchable'] else 1


if __name__ == '__main__':
    sys.exit(main())
