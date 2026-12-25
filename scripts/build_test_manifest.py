#!/usr/bin/env python3
"""Build JSON manifest from named Markdown tests."""
from pathlib import Path
import json, re
root=Path(__file__).resolve().parents[1]
items=[]
fixture_contract=json.loads((root/'reference/dispatch-prerequisites.json').read_text())
def classify(test_id,path):
    # A real UI journey is not an API substitute; use contract cases for protocol/API evidence.
    if test_id in ('WEB-01','ONBOARD-01','MGR-ONBOARD-01'): return 'human'
    if test_id=='HARNESS-RUN-01': return 'static'
    if test_id=='HARNESS-RUN-04': return 'browser'
    if test_id.startswith(('CHATAPP-','MSG-')): return 'chat'
    if test_id.startswith(('WEB-','MGR-UI-','UI-','A11Y-','MOB-','UX-','BOARD-','SKILL-','FORGE-','GATE-','ROUTER-')) or re.fullmatch(r'MGR-\d+',test_id): return 'browser'
    if test_id.startswith('CONTRACT-'): return 'api'
    if test_id.startswith(('ACP-','HARNESS-01','HOME-','CHAT-')): return 'cli'
    if test_id=='FEATURE-01': return 'static'
    return 'journey'
for path in sorted(root.rglob('*.md'), key=lambda p: (p.name == '29-ui-first-acceptance.md', p)):
    if 'tests' in path.parts: continue
    text=path.read_text()
    for m in re.finditer(r'^## ([A-Z][A-Z0-9-]*-\d+): (.+)$',text,re.M):
        start=m.end(); nxt=re.search(r'^## [A-Z][A-Z0-9-]*-\d+:',text[start:],re.M)
        chunk=text[start:start+nxt.start() if nxt else len(text)]
        def section(name):
            mm=re.search(rf'### {name}\n\n(.*?)(?=\n### |\Z)',chunk,re.S)
            return mm.group(1).strip() if mm else ''
        job=re.search(r'\*\*User job:\*\* (.+)',chunk)
        tid=m.group(1)
        related=re.search(r'^\*\*Related journey:\*\* \[([A-Z][A-Z0-9-]*-\d+)\]',chunk,re.M)
        classification_id=related.group(1) if related else tid
        cls=classify(classification_id,path); gate=classification_id.startswith(('CHATAPP-','SEC-','ADMIN-')) or classification_id=='WEB-01'
        if classification_id=='WEB-01': cls='human'
        explicit_gate=re.search(r'^\*\*Human gate:\*\* (true|false)\b',chunk,re.M)
        if explicit_gate: gate=explicit_gate.group(1)=='true'
        if tid.startswith('UI-ACCEPT-'):
            cls=re.search(r'^\*\*Automation class:\*\* (browser|journey|human)$',chunk,re.M).group(1)
            gate=re.search(r'^\*\*Human gate:\*\* (true|false)\b',chunk,re.M).group(1)=='true'
        concept=root/'tests'/f'{tid}.md'
        if not concept.exists(): raise SystemExit(f'{tid}: missing generated concept; run generate_okf_tests.py')
        concept_text=concept.read_text()
        deps=re.search(r'^x-soulsteads-depends-on: (\[.*\])$',concept_text,re.M)
        if not deps: raise SystemExit(f'{tid}: missing dependencies metadata')
        items.append({'test_id':tid,'title':m.group(2),'file':str(path.relative_to(root)),'concept_file':str(concept.relative_to(root)),'user_job':job.group(1) if job else '','preconditions':section('Preconditions / fixtures'),'steps':section('Steps'),'negative_recovery':section('Negative / recovery cases'),'pass_criteria':section('Pass criteria'),'fail_criteria':section('Fail criteria'),'blocked_criteria':section('Blocked criteria'),'evidence':section('Evidence'),'cleanup':section('Cleanup'),'automation_class':cls,'human_gate':gate,'depends_on':json.loads(deps.group(1)),'fixture_preflight_required':True,'fixture_requirements':fixture_contract['cases'].get(tid,{})})
ids=[item['test_id'] for item in items]
if len(ids)!=len(set(ids)): raise SystemExit('Duplicate test IDs: resolve names before building manifest')
print(json.dumps({'count':len(items),'tests':items},indent=2))
