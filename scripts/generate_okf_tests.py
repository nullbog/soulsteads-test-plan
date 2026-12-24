#!/usr/bin/env python3
"""Generate one OKF test concept per named test under tests/."""
from pathlib import Path
import json, re
root=Path(__file__).resolve().parents[1]; out=root/'tests'; out.mkdir(exist_ok=True)
phase_by_prefix=[('WEB-','discovery'),('START-','onboarding'),('MGR-','manager'),('CHATAPP-','chat'),('SEC-','security'),('HARNESS-','harness')]
def meta(tid,path):
    phase=next((p for pre,p in phase_by_prefix if tid.startswith(pre)),path.stem)
    if tid.startswith(('MGR-UI-','UI-','A11Y-','MOB-','UX-')): cls,ev='browser',['screenshot','dom-snapshot','console-log']
    elif tid.startswith(('CHATAPP-','MSG-')): cls,ev='chat',['transcript','screenshot']
    elif tid.startswith(('SEC-','GATE-','BOARD-','SKILL-','FORGE-','ROUTER-')): cls,ev='api',['api-response','log']
    elif tid.startswith(('WEB-','START-','FEATURE-')): cls,ev='static',['url','screenshot']
    else: cls,ev='journey',['log','screenshot']
    return phase,cls,ev
count=0; seen={}
for path in sorted(root.rglob('*.md')):
    if 'tests' in path.parts or path.name=='index.md': continue
    text=path.read_text(); prev=None
    for m in re.finditer(r'^## ([A-Z][A-Z0-9-]*-\d+): (.+)$',text,re.M):
        tid,title=m.groups(); start=m.end(); nxt=re.search(r'^## [A-Z][A-Z0-9-]*-\d+:',text[start:],re.M); chunk=text[start:start+nxt.start() if nxt else len(text)].strip()
        phase,cls,ev=meta(tid,path); deps=[prev] if prev else []
        fm={'type':'Soulsteads Test Case','title':f'{tid}: {title}','description':f'Executable Soulsteads test case {tid}.','tags':['soulsteads','test-case',phase,cls],'timestamp':'2026-12-24T23:04:00Z','x-soulsteads-test-id':tid,'x-soulsteads-source':str(path.relative_to(root)),'x-soulsteads-phase':phase,'x-soulsteads-order':count+1,'x-soulsteads-automation-class':cls,'x-soulsteads-human-gate':tid.startswith(('CHATAPP-','SEC-','ADMIN-')),'x-soulsteads-depends-on':deps,'x-soulsteads-evidence':ev,'x-soulsteads-result-schema':'templates/harness-test-task.md'}
        yaml='\n'.join(f'{k}: {json.dumps(v)}' for k,v in fm.items())
        body=f"---\n{yaml}\n---\n\n# {tid}: {title}\n\nSource: [{path.relative_to(root)}](../{path.relative_to(root)})\n"
        if deps: body+=f"\nDepends on: [{deps[0]}]({deps[0]}.md)\n"
        body+='\n'+chunk+'\n'
        slug=tid if tid not in seen else f"{path.stem}-{tid}"; seen[tid]=slug; (out/f'{slug}.md').write_text(body); prev=tid; count+=1
(out/'index.md').write_text('# Soulsteads test cases\n\nOne OKF concept per named test. Harness reads frontmatter graph and executes ready tests.\n\n## Pass criteria\n\n- Every named test has a concept file with execution metadata and pass/fail criteria.\n\n## Fail criteria\n\n- Missing, duplicate, or metadata-free test concepts.\n')
print(count)
