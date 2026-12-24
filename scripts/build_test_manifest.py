#!/usr/bin/env python3
"""Build JSON manifest from named Markdown tests."""
from pathlib import Path
import json, re
root=Path(__file__).resolve().parents[1]
items=[]
def classify(test_id,path):
    if test_id.startswith(('WEB-','START-','FEATURE-')): return 'static'
    if test_id.startswith(('CHATAPP-','MSG-')): return 'chat'
    if test_id.startswith(('MGR-UI-','UI-','A11Y-','MOB-','UX-')): return 'browser'
    if test_id.startswith(('SEC-','GATE-','BOARD-','SKILL-','FORGE-','ROUTER-')): return 'api'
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
        items.append({'test_id':tid,'title':m.group(2),'file':str(path.relative_to(root)),'user_job':job.group(1) if job else '','steps':section('Steps'),'pass_criteria':section('Pass criteria'),'fail_criteria':section('Fail criteria'),'automation_class':cls,'human_gate':gate})
print(json.dumps({'count':len(items),'tests':items},indent=2))
