from pathlib import Path
from datetime import datetime, timezone
import json, hashlib, yt_dlp
from yt_dlp.utils import download_range_func
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat')
url='https://www.youtube.com/watch?v=8zpYyH0EmxY'
rec={'url':url,'requested_utc':datetime.now(timezone.utc).isoformat(),'source_start_seconds':0,'source_end_seconds':1549,'target_review_interval':[1274,1414],'scope':'Video-only primary tutorial download for targeted sampled visual inspection; download does not imply whole-video review','continuous_viewing':False,'audio_review':False}
class Quiet:
 def debug(self,msg):pass
 def warning(self,msg):pass
 def error(self,msg):pass
try:
 with yt_dlp.YoutubeDL({'quiet':True,'no_warnings':True,'logger':Quiet(),'noplaylist':True,'socket_timeout':20,'retries':1,'extractor_retries':1,'format':'bestvideo[height<=720][ext=mp4]','outtmpl':str(L/'Media/8zpYyH0EmxY-video-only.%(ext)s'),'max_filesize':120_000_000}) as y:
  info=y.extract_info(url,download=True)
  p=Path(y.prepare_filename(info))
  rec.update({k:info.get(k) for k in ['title','channel','channel_url','channel_id','duration','width','height','fps','upload_date']})
  if p.exists():rec.update(path='Media/'+p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),state='downloaded; not yet visually reviewed')
  else:rec['error']='No output file found.'
except Exception as e:rec['error']=str(e)[:700]
rec['completed_utc']=datetime.now(timezone.utc).isoformat()
(L/'Records/session002-media-receipt.json').write_text(json.dumps(rec,indent=2),encoding='utf-8')
print(json.dumps(rec,indent=2))
