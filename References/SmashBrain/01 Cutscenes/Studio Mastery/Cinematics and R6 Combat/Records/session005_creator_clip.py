from pathlib import Path
from datetime import datetime,timezone
import json,yt_dlp,hashlib
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records';M=L/'Media'
url='https://player.vimeo.com/video/936268225?app_id=122963&dnt=1'
opts=dict(quiet=True,no_warnings=True,noprogress=True,ignoreerrors=True,format='bestvideo[height<=720]',max_filesize=120_000_000,socket_timeout=15,retries=1,outtmpl=str(M/'%(id)s-video-only.%(ext)s'))
with yt_dlp.YoutubeDL(opts) as y:info=y.extract_info(url,download=True)
if info:
 p=Path(y.prepare_filename(info));r={k:info.get(k) for k in ['id','title','channel','channel_id','uploader','duration','upload_date','webpage_url','width','height','fps']};r.update(path=str(p.relative_to(L)).replace('\\','/'),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),state='downloaded; samples pending',video_only=True,continuous_viewing=False,audio_review=False,downloaded_utc=datetime.now(timezone.utc).isoformat(),creator_page='https://delphinezn.artstation.com/projects/OGWkz6');d=json.loads((R/'session005-media-receipt.json').read_text(encoding='utf-8'));d['records'].append(r);(R/'session005-media-receipt.json').write_text(json.dumps(d,indent=2,ensure_ascii=False),encoding='utf-8');print(json.dumps(r,indent=2,ensure_ascii=True))
else:print('Vimeo clip unavailable; creator text remains useful without video claims')
