#!/usr/bin/env python3
"""Validate OKF-style bundle: root index + concept frontmatter type/title/description/tags."""
from pathlib import Path
import re, sys
root=Path(__file__).resolve().parents[1]; errors=[]
index=root/'index.md'
if not index.exists() or 'okf_version:' not in index.read_text(): errors.append('index.md missing okf_version')
for p in sorted(root.rglob('*.md')):
    if any(part.startswith(".") for part in p.relative_to(root).parts): continue
    if p.name in {'index.md','log.md'}: continue
    s=p.read_text(); rel=p.relative_to(root)
    m=re.match(r'^---\n(.*?)\n---\n',s,re.S)
    if not m: errors.append(f'{rel}: missing YAML frontmatter'); continue
    fm=m.group(1)
    for field in ('type','title','description','tags','timestamp'):
        if not re.search(rf'^{field}:\s*\S',fm,re.M): errors.append(f'{rel}: missing {field}')
if errors:
    print('\n'.join(errors)); sys.exit(1)
print('OKF bundle valid: root index and all concept files have required frontmatter.')
