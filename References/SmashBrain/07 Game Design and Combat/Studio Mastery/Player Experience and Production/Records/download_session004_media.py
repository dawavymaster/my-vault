from pathlib import Path
from datetime import datetime,timezone
from urllib.request import Request,urlopen
from PIL import Image
import json,hashlib
R=Path(__file__).resolve().parent
out=R/'References'
items=[
('Lotus-Door-Concept.jpg','https://cmsassets.rgpub.io/sanity/images/dsfx7636/news_live/46ad59fa46fa4a48ebcf20462bc75fb9816b6ff3-1555x875.jpg','S32'),
('Tsushima-Environment-Featured.jpg','https://blog.playstation.com/tachyon/2020/07/200709-GoT-Env-Featured.jpg?crop_strategy=smart&resize=1088%2C612','S33'),
('Amnesia-Administration-Reference.gif','https://media3.giphy.com/media/v1.Y2lkPTc5MGI3NjExMzI2YTc4ZjcxMDFiZGRiOWQ5NzU1Y2Y1OTk1MjljY2ZiNWIxNGQ4YSZlcD12MV9pbnRlcm5hbF9naWZzX2dpZklkJmN0PWc/EnNpeeEVJrtan9ncF8/giphy.gif','S34')]
rows=[]
for name,url,sid in items:
    p=out/name
    try:
        req=Request(url,headers={'User-Agent':'Mozilla/5.0'})
        with urlopen(req,timeout=30) as response: p.write_bytes(response.read())
        with Image.open(p) as im:
            row=dict(file='Records/References/'+name,source_id=sid,url=url,format=im.format,dimensions=list(im.size),frame_count=getattr(im,'n_frames',1),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),visual_review='pending actual image inspection')
            if im.format=='GIF':
                im.seek(0)
                frame=out/'Amnesia-Administration-Frame000.png'
                im.convert('RGB').save(frame)
                row['extracted_frame']=dict(file='Records/References/'+frame.name,index=0,bytes=frame.stat().st_size,sha256=hashlib.sha256(frame.read_bytes()).hexdigest())
        rows.append(row)
    except Exception as e:rows.append(dict(file=name,url=url,source_id=sid,error=str(e)))
(R/'session004-media-download.json').write_text(json.dumps(dict(updated_utc=datetime.now(timezone.utc).isoformat(),items=rows),indent=2),encoding='utf-8')
print(json.dumps(rows,indent=2))
