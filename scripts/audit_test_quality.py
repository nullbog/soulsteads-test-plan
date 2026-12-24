#!/usr/bin/env python3
"""Audit named test detail: duplicate IDs, shallow steps/criteria, missing evidence."""
from pathlib import Path
import re, collections, json
root=Path(__file__).resolve().parents[1]; ids=[]; shallow=[]
for p in sorted(root.rglob('*.md')):
    if 'tests' in p.parts: continue
    s=p.read_text()
    for m in re.finditer(r'^## ([A-Z][A-Z0-9-]*-\d+): (.+)$',s,re.M):
        ids.append(m.group(1)); chunk=s[m.end():]; nxt=re.search(r'^## [A-Z][A-Z0-9-]*-\d+:',chunk,re.M); chunk=chunk[:nxt.start() if nxt else len(chunk)]
        steps=len(re.findall(r'^\d+\.',chunk,re.M)); crit=len(re.findall(r'^- ',chunk,re.M))
        if steps<4 or crit<6 or 'Evidence:' not in chunk: shallow.append({'id':m.group(1),'file':str(p.relative_to(root)),'steps':steps,'criteria_bullets':crit})
print(json.dumps({'named_tests':len(ids),'unique_ids':len(set(ids)),'duplicate_ids':{k:v for k,v in collections.Counter(ids).items() if v>1},'shallow_tests':shallow},indent=2))
