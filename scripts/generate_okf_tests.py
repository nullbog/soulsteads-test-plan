#!/usr/bin/env python3
"""Generate one OKF test concept per named test under tests/."""
from pathlib import Path
import json, re
root=Path(__file__).resolve().parents[1]; out=root/'tests'; out.mkdir(exist_ok=True)
phase_by_prefix=[('WEB-','discovery'),('START-','onboarding'),('MGR-','manager'),('CHATAPP-','chat'),('SEC-','security'),('HARNESS-','harness')]
def meta(tid,path):
    phase=next((p for pre,p in phase_by_prefix if tid.startswith(pre)),path.stem)
    # Use UI evidence for user-facing actions; explicit contract lanes carry API evidence.
    if tid in ('WEB-01','ONBOARD-01','MGR-ONBOARD-01'): cls,ev='human',['url','screenshot','tester-observation']
    elif tid=='HARNESS-RUN-01': cls,ev='static',['manifest','validation-log']
    elif tid=='HARNESS-RUN-04': cls,ev='browser',['screenshot','dom-snapshot','console-log']
    elif tid.startswith(('CHATAPP-','MSG-')): cls,ev='chat',['transcript','screenshot']
    elif tid.startswith(('WEB-','MGR-UI-','UI-','A11Y-','MOB-','UX-','BOARD-','SKILL-','FORGE-','GATE-','ROUTER-')) or re.fullmatch(r'MGR-\d+',tid): cls,ev='browser',['screenshot','dom-snapshot','console-log','observed-result']
    elif tid.startswith('CONTRACT-'): cls,ev='api',['api-response','log','observed-result']
    elif tid.startswith(('ACP-','HARNESS-01','HOME-','CHAT-')): cls,ev='cli',['terminal','log','observed-result']
    elif tid=='FEATURE-01': cls,ev='static',['url','screenshot']
    else: cls,ev='journey',['log','screenshot','observed-result']
    return phase,cls,ev
count=0; seen={}
# Reject ambiguous source IDs before writing any generated concept.
source_paths=[p for p in root.rglob('*.md') if 'tests' not in p.parts and p.name!='index.md']
source_ids=[m.group(1) for p in source_paths for m in re.finditer(r'^## ([A-Z][A-Z0-9-]*-\d+): (.+)$',p.read_text(),re.M)]
if len(source_ids)!=len(set(source_ids)): raise SystemExit('Duplicate test IDs: resolve names before generating concepts')
# Add the acceptance lane after the existing cases so their ordering remains stable.
for path in sorted(root.rglob('*.md'), key=lambda p: (p.name == '29-ui-first-acceptance.md', p)):
    if 'tests' in path.parts or path.name=='index.md': continue
    text=path.read_text(); prev=None
    for m in re.finditer(r'^## ([A-Z][A-Z0-9-]*-\d+): (.+)$',text,re.M):
        tid,title=m.groups(); start=m.end(); nxt=re.search(r'^## [A-Z][A-Z0-9-]*-\d+:',text[start:],re.M); chunk=text[start:start+nxt.start() if nxt else len(text)].strip()
        related=re.search(r'^\*\*Related journey:\*\* \[([A-Z][A-Z0-9-]*-\d+)\]',chunk,re.M)
        classification_id=related.group(1) if related else tid
        phase,cls,ev=meta(classification_id,path); deps=[prev] if prev else []
        gate=classification_id.startswith(('CHATAPP-','SEC-','ADMIN-')) or classification_id=='WEB-01'
        if classification_id=='WEB-01': cls='human'
        explicit_gate=re.search(r'^\*\*Human gate:\*\* (true|false)\b',chunk,re.M)
        if explicit_gate: gate=explicit_gate.group(1)=='true'
        if tid.startswith(('MGR-UI-','UI-DETAIL-')):
            deps=[]  # revised cases define independent fixtures explicitly
        if tid.startswith('UI-ACCEPT-'):
            # Each acceptance test defines its own prerequisites and explicit human gate.
            # Do not serialize unrelated fixture jobs or assume a browser can replace a human.
            cls=re.search(r'^\*\*Automation class:\*\* (browser|journey|human)$',chunk,re.M).group(1)
            gate=re.search(r'^\*\*Human gate:\*\* (true|false)\b',chunk,re.M).group(1)=='true'
            phase='ui-first-acceptance'; ev=['screenshot','observed-result','build-provenance','redacted-log']; deps=[]
        fm={'type':'Soulsteads Test Case','title':f'{tid}: {title}','description':f'Executable Soulsteads test case {tid}.','tags':['soulsteads','test-case',phase,cls],'timestamp':'2026-12-24T23:04:00Z','x-soulsteads-test-id':tid,'x-soulsteads-source':str(path.relative_to(root)),'x-soulsteads-phase':phase,'x-soulsteads-order':count+1,'x-soulsteads-automation-class':cls,'x-soulsteads-human-gate':gate,'x-soulsteads-depends-on':deps,'x-soulsteads-evidence':ev,'x-soulsteads-result-schema':'templates/harness-test-task.md'}
        if tid.startswith('UI-ACCEPT-'):
            fm['timestamp']='2026-12-24T23:15:00Z'
            fm['x-soulsteads-severity']=re.search(r'^\*\*Severity:\*\* (P[0-3])$',chunk,re.M).group(1)
        yaml='\n'.join(f'{k}: {json.dumps(v)}' for k,v in fm.items())
        body=f"---\n{yaml}\n---\n\n# {tid}: {title}\n\nSource: [{path.relative_to(root)}](../{path.relative_to(root)})\n"
        if deps: body+=f"\nDepends on: [{deps[0]}]({deps[0]}.md)\n"
        body+='\n'+chunk+'\n'
        seen[tid]=tid; (out/f'{tid}.md').write_text(body); prev=tid; count+=1
(out/'index.md').write_text('# Soulsteads test cases\n\nOne OKF concept per named test. Harness reads frontmatter graph and executes ready tests.\n\n## Pass criteria\n\n- Every named test has a concept file with execution metadata and pass/fail criteria.\n\n## Fail criteria\n\n- Missing, duplicate, or metadata-free test concepts.\n')
print(count)
