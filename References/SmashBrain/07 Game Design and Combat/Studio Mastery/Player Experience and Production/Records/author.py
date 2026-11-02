from pathlib import Path
import json,re,hashlib
from urllib.parse import quote,unquote
from datetime import datetime,timezone
D=Path(__file__).resolve().parent.parent
R=D/'Records';R.mkdir(exist_ok=True)
def add(n,title,sources,body,peers):
    filename=f'{n:02d} {title}.md'
    text=f'---\ntitle: "{title}"\ndate: 2026-10-25\ntags: [studio-mastery, player-experience, production-study]\nevidence: primary-text-study-and-original-proposed-experiment\nimplementation_tested: false\n---\n# {title}\n\n'+body.strip()+'\n\nRelated: [Track index](INDEX.md), [Source ledger](SOURCES.md)\n'
    (D/filename).write_text(text,encoding='utf-8')
    (R/f'{n:02d}.json').write_text(json.dumps(dict(id=n,title=title,file=filename,source_ids=sources,peer_ids=peers,evidence='primary source text read; original adaptation proposed',runtime_tested=False,footage_viewed=False,audio_reviewed=False),indent=2),encoding='utf-8')
