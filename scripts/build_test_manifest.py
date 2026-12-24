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
for path in sorted(root.rglob('*.md')):
    if 'tests' in path.parts: continue
    text=path.read_text()
    for m in re.finditer(r'^## ([A-Z][A-Z0-9-]*-\d+): (.+)$',text,re.M):
        start=m.end(); nxt=re.search(r'^## [A-Z][A-Z0-9-]*-\d+:',text[start:],re.M)
        chunk=text[start:start+nxt.start() if nxt else len(text)]
        def section(name):
            mm=re.search(rf'### {name}\n\n(.*?)(?=\n### |\Z)',chunk,re.S)
            return mm.group(1).strip() if mm else ''
        job=re.search(r'\*\*User job:\*\* (.+)',chunk)
        items.append({'test_id':m.group(1),'title':m.group(2),'file':str(path.relative_to(root)),'user_job':job.group(1) if job else '','steps':section('Steps'),'pass_criteria':section('Pass criteria'),'fail_criteria':section('Fail criteria'),'automation_class':classify(m.group(1),path),'human_gate':m.group(1).startswith(('CHATAPP-','SEC-','ADMIN-'))})
print(json.dumps({'count':len(items),'tests':items},indent=2))
