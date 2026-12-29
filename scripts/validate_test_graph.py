#!/usr/bin/env python3
"""Validate plan structure and executable test graph, not product runtime results."""
from pathlib import Path
import collections
import json
import re
import subprocess
import sys

sys.dont_write_bytecode = True
from generate_okf_tests import reference_index

root = Path(__file__).resolve().parents[1]
required = ('Preconditions / fixtures', 'Steps', 'Expected results', 'Negative / recovery cases', 'Pass criteria', 'Fail criteria', 'Blocked criteria', 'Evidence', 'Cleanup')
manifest = json.loads(subprocess.check_output([sys.executable, str(root/'scripts/build_test_manifest.py')], text=True))
audit = json.loads(subprocess.check_output([sys.executable, str(root/'scripts/audit_test_quality.py')], text=True))
by_id = {item['test_id']: item for item in manifest['tests']}
errors = []
contract=json.loads((root/'reference/dispatch-prerequisites.json').read_text())
if contract.get('version')!=1 or contract.get('required_per_case')!='case-preflight' or not {'UI-ACCEPT-05','UI-ACCEPT-18'} <= set(contract.get('cases',{})):
    errors.append('Invalid fixture prerequisites contract')
for tid,rule in contract.get('cases',{}).items():
    if tid not in by_id or not rule.get('allowed_lanes') or not rule.get('required_receipts') or not rule.get('required_roles'):
        errors.append(f'{tid}: incomplete fixture receipt requirements')
    if 'variant_model' in rule and set(rule['variant_model']) != set(by_id.get(tid, {}).get('variants', [])):
        errors.append(f'{tid}: each model variant needs an exact provider ID')
    for name in ('required_roles', 'required_build_keys', 'required_receipts', 'allowed_lanes'):
        labels = rule.get(name, [])
        if (not isinstance(labels, list) or any(not isinstance(k, str) or not k.strip() for k in labels)
                or len(set(labels)) != len(labels)):
            errors.append(f'{tid}: invalid or duplicate {name}')
for tid,item in by_id.items():
    if item.get('fixture_preflight_required') is not True or item.get('fixture_requirements')!=contract.get('cases',{}).get(tid,{}):
        errors.append(f'{tid}: manifest fixture prerequisite mismatch')
if len(by_id) != manifest['count'] or len(by_id) != audit['named_tests'] or audit['duplicate_ids']:
    errors.append('Duplicate or missing source/manifest test IDs')
if audit['shallow_tests']:
    errors.append('Shallow source sections: '+', '.join(x['id'] for x in audit['shallow_tests']))
concepts = {p.stem for p in (root/'tests').glob('*.md') if p.name != 'index.md'}
if concepts != set(by_id):
    errors.append('Missing/stale standalone concepts: '+', '.join(sorted(concepts ^ set(by_id))))
index_ids = re.findall(r'^\| ([A-Z][A-Z0-9-]*-\d+) \|', (root/'reference/test-index.md').read_text(), re.M)
if len(index_ids) != len(set(index_ids)) or set(index_ids) != set(by_id):
    errors.append('Test index has duplicate, missing or stale identifiers')
if (root/'reference/test-index.md').read_text() != reference_index(by_id.values()):
    errors.append('Stale test index. Run scripts/generate_okf_tests.py')

def get_section(text, name):
    match = re.search(rf'^### {re.escape(name)}\s*\n\n(.*?)(?=\n### |\Z)', text, re.M | re.S)
    return match.group(1).strip() if match else ''

for tid,item in by_id.items():
    if item["variants"] and tid not in contract["cases"]:
        errors.append(f"{tid}: missing fixture requirements for variants")
    p = root / item['concept_file']
    if not p.exists(): continue
    s = p.read_text()
    source = (root/item['file']).read_text()
    match = re.search(r'^## '+re.escape(tid)+r': .+$', source, re.M)
    if not match:
        errors.append(f'{tid}: missing source section'); continue
    rest = source[match.end():]
    next_case = re.search(r'^## [A-Z][A-Z0-9-]*-\d+:', rest, re.M)
    chunk = rest[:next_case.start()] if next_case else rest
    marker = re.search(r'^x-soulsteads-test-id: "([^"]+)"$', s, re.M)
    if not marker or marker.group(1) != tid:
        errors.append(f'{tid}: incorrect concept identity')
    for field in required:
        actual = get_section(s, field); expected = get_section(chunk, field)
        # Both body sections must contain actual text, not just a heading or checklist placeholder.
        if not expected or actual != expected:
            errors.append(f'{tid}: missing or mismatched {field}')
    if f'x-soulsteads-human-gate: {str(item["human_gate"]).lower()}' not in s:
        errors.append(f'{tid}: human gate mismatch')
    if f'x-soulsteads-automation-class: "{item["automation_class"]}"' not in s:
        errors.append(f'{tid}: automation class mismatch')
    for dependency in item['depends_on']:
        if dependency not in by_id: errors.append(f'{tid}: missing prerequisite {dependency}')

visiting=set();done=set()
def visit(tid):
    if tid in visiting:
        errors.append(f'Dependency cycle involving {tid}');return
    if tid in done:return
    visiting.add(tid)
    for dep in by_id[tid]['depends_on']:
        if dep in by_id:visit(dep)
    visiting.remove(tid);done.add(tid)
for tid in by_id:visit(tid)
if errors:
    print('\n'.join(errors));sys.exit(1)
print(f'Validated {len(by_id)} unique test IDs, complete index, source/concept criteria and human gates, acyclic dependency graph, zero shallow sections. This is test-plan validation only.')
