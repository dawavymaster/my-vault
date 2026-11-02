from pathlib import Path
from collections import defaultdict
from urllib.parse import urlsplit, quote
import json,re

Q=Path(__file__).resolve().parents[1]
sources=defaultdict(lambda:{'labels':set(),'notes':set()})
for directory in ['References','Characters','Workflows']:
    for p in (Q/directory).glob('*.md'):
        s=p.read_text(encoding='utf-8-sig')
        for label,url in re.findall(r'(?<!!)\[([^\]]+)\]\((https?://[^\s\)]+)\)',s):
            entry=sources[url];entry['labels'].add(label);entry['notes'].add(str(p.relative_to(Q)).replace('\\','/'))
records=[{'url':url,'domain':urlsplit(url).netloc,'labels':sorted(x['labels']),'citing_notes':sorted(x['notes'])} for url,x in sorted(sources.items())]
(Q/'Records/source_catalog.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
out=['''---
title: Quality expansion source catalog
tags: [research, sources, index]
date: 2026-10-14
---

# Quality expansion source catalog

Related: [Expansion index](INDEX.md) · [Reference index](Reference%20index.md) · [Character index](Character%20index.md)

This is a citation inventory, not a claim that every linked film, episode, comic, or tutorial was consumed in full. Each citing note states the actual review scope. The 100 numbered visual studies are the separately word-counted reference deliverables. Additional official profiles, documentation, and study-list sources support the wider research.

''',f'{len(records)} unique external URLs are cited in the research notes. Local media and project-note links are excluded from this count. [Machine-readable catalog](Records/source_catalog.json).\n\n']
groups=defaultdict(list)
for r in records:groups[r['domain']].append(r)
for domain,items in sorted(groups.items()):
    out.append(f'## {domain}\n\n')
    for x in items:
        label=next((l for l in x['labels'] if not l.startswith('Primary source') and l not in ['Source','Official source']),x['labels'][0])
        refs=' · '.join(f'[{Path(n).stem}]({quote(n,safe="/")})' for n in x['citing_notes'])
        out.append(f'- [{label}]({x["url"]}) — {refs}\n')
    out.append('\n')
(Q/'Source catalog.md').write_text(''.join(out),encoding='utf-8')
print(f'Cataloged {len(records)} unique external URLs across {len(groups)} domains.')
