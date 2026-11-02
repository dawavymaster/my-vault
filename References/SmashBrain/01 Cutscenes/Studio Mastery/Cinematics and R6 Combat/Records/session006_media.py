from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,yt_dlp
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records';M=L/'Media'
ids=['EjTIWhJ7gEE','rQkOfw5XWeo'];records=[]
for vid in ids:
 opts=dict(quiet=True,noprogress=True,no_warnings=True,ignoreerrors=True,format='bestvideo[height<=720][ext=mp4]',max_filesize=200_000_000,socket_timeout=20,retries=1,outtmpl=str(M/'%(id)s-video-only.%(ext)s'))
 with yt_dlp.YoutubeDL(opts) as y:info=y.extract_info('https://www.youtube.com/watch?v='+vid,download=True)
 if not info:records.append(dict(id=vid,state='unavailable'));continue
 p=M/(vid+'-video-only.mp4');r={k:info.get(k) for k in ['id','title','channel','channel_id','duration','upload_date','webpage_url','width','height','fps']};r.update(path=str(p.relative_to(L)).replace('\\','/'),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),state='downloaded; samples pending',video_only=True,continuous_viewing=False,audio_review=False,downloaded_utc=datetime.now(timezone.utc).isoformat());records.append(r)
(R/'session006-media-receipt.json').write_text(json.dumps(dict(records=records,dedup='Initial exact ID search across vault MD/JSON returned no prior matches. Final size/hash audit pending.'),indent=2,ensure_ascii=False),encoding='utf-8')
