from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,yt_dlp
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records';M=L/'Media'
ids=['PKYVvPNhRR0','MUKNiK5g-RM','6Y1sQPyhz5s','ZUOIEhiX6VE']
receipts=[]
for vid in ids:
 opts=dict(quiet=True,no_warnings=True,ignoreerrors=True,format='bestvideo[height<=720][ext=mp4]',max_filesize=220_000_000,socket_timeout=20,retries=1,outtmpl=str(M/'%(id)s-video-only.%(ext)s'))
 with yt_dlp.YoutubeDL(opts) as y:
  info=y.extract_info('https://www.youtube.com/watch?v='+vid,download=True)
 if not info:receipts.append(dict(id=vid,status='unavailable'));continue
 p=M/(vid+'-video-only.mp4')
 r={k:info.get(k) for k in ['id','title','channel','channel_id','duration','upload_date','webpage_url','width','height','fps']}
 r.update(status='downloaded; inspection pending',downloaded_utc=datetime.now(timezone.utc).isoformat(),path=str(p.relative_to(L)).replace('\\','/'),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),video_only=True,continuous_review=False,audio_review=False)
 receipts.append(r)
(R/'session004-media-receipt.json').write_text(json.dumps(dict(records=receipts,dedup='Source-ID search across vault Markdown/JSON/CSV: no prior matches for Reunion, Yoruichi, Samurai best fights. Deadpool appeared as a discovery candidate only; no local video file found.',unavailable=['1_u0FybE8dQ']),indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps(receipts,indent=2,ensure_ascii=True))
