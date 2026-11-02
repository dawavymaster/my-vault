from pathlib import Path
import json,hashlib,yt_dlp
from datetime import datetime,timezone
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records';M=L/'Media';records=[]
for vid in ['9NZDwZbyDus','qg1KoyDiqHI','EGgkwLAutgs']:
 opts=dict(quiet=True,noprogress=True,no_warnings=True,ignoreerrors=True,format='bestvideo[height<=720][ext=mp4]',max_filesize=200000000,socket_timeout=15,retries=1,outtmpl=str(M/'%(id)s-video-only.%(ext)s'))
 with yt_dlp.YoutubeDL(opts) as y:info=y.extract_info('https://www.youtube.com/watch?v='+vid,download=True)
 p=M/(vid+'-video-only.mp4')
 if not info or not p.exists():records.append(dict(id=vid,state='unavailable'));continue
 rec={k:info.get(k) for k in ['id','title','channel','channel_id','duration','upload_date','webpage_url','width','height','fps','description']};rec.update(path=p.relative_to(L).as_posix(),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),state='downloaded; samples pending',video_only=True,continuous_viewing=False,audio_review=False);records.append(rec)
 (R/'session009-media-receipt.json').write_text(json.dumps(records,indent=2,ensure_ascii=False),encoding='utf-8');print({k:rec[k] for k in ['id','title','channel','duration','bytes']})
