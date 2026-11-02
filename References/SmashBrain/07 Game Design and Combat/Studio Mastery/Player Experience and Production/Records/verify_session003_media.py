from pathlib import Path
from datetime import datetime, timezone
from PIL import Image
import hashlib, json

R=Path(__file__).resolve().parent
expected=[
    ('Nintendo-Wonder-Difficulty-Selection.jpg','JPEG',(1626,915)),
    ('Roblox-Retention-Cohort-Example.png','PNG',(1600,596)),
]
rows=[]
for name,kind,size in expected:
    p=R/'References'/name
    with Image.open(p) as im:
        fmt=im.format; dimensions=im.size
        im.verify()
    rows.append(dict(file='91 Shared References/Reference Collections/'+name,format=fmt,dimensions=list(dimensions),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),format_and_dimensions_match=fmt==kind and dimensions==size))
receipt=dict(checked_utc=datetime.now(timezone.utc).isoformat(),checks=rows,all_pass=all(x['format_and_dimensions_match'] for x in rows),scope='Local image structural validation only. Actual still-view observations are recorded in the studies and source ledger. No footage/audio/player interaction or whole-vault duplicate scan.')
(R/'session003-image-integrity.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
print(json.dumps(receipt,indent=2))
