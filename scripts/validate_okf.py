#!/usr/bin/env python3
"""Validate OKF-style bundle: root index + concept frontmatter type/title/description/tags."""
from pathlib import Path
import re, sys
root=Path(__file__).resolve().parents[1]; errors=[]
index=root/'index.md'
if not index.exists() or 'okf_version:' not in index.read_text(): errors.append('index.md missing okf_version')
for p in sorted(root.rglob('*.md')):
    if any(part.startswith(".") for part in p.relative_to(root).parts): continue
    for target in re.findall(r'\[[^\]\n]+\]\(([^)\s]+)\)',p.read_text()):
        if target.startswith(('#','https://','http://','mailto:')):
            continue
        destination = (p.parent / target.split('#')[0]).resolve()
        if root not in (destination, *destination.parents) or not destination.exists():
            errors.append(f'{p.relative_to(root)}: unresolved local link {target}')
    if p.name in {'index.md','log.md'}: continue
    s=p.read_text(); rel=p.relative_to(root)
    m=re.match(r'^---\n(.*?)\n---\n',s,re.S)
    if not m: errors.append(f'{rel}: missing YAML frontmatter'); continue
    fm=m.group(1)
    for field in ('type','title','description','tags','timestamp'):
        if not re.search(rf'^{field}:\s*\S',fm,re.M): errors.append(f'{rel}: missing {field}')
if errors:
    print('\n'.join(errors)); sys.exit(1)
print('OKF bundle valid: frontmatter and local file links verified.')
