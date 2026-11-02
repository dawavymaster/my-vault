from pathlib import Path
from datetime import datetime,timezone
from PIL import Image,ImageDraw
import subprocess,json,hashlib,imageio_ffmpeg
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records';M=L/'Media'
jobs=[('PKYVvPNhRR0','shootout',list(range(270,294,2))),('ZUOIEhiX6VE','chain-contact',[round(232.5+i*.25,2) for i in range(12)])]
record=R/'session004-video-samples.json';records=json.loads(record.read_text()) if record.exists() else []
for vid,name,times in jobs:
 if any(r['id']==vid and r['name']==name for r in records):continue
 sheet=Image.new('RGB',(1440,1192),(18,21,26));draw=ImageDraw.Draw(sheet);frames=[]
 for i,t in enumerate(times):
  p=M/f'{vid}-s004-{name}-{t}.jpg'
  proc=subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-hide_banner','-loglevel','error','-ss',str(t),'-i',str(M/f'{vid}-video-only.mp4'),'-frames:v','1','-vf','scale=480:270','-y',str(p)],capture_output=True,text=True)
  if not p.exists():raise RuntimeError(proc.stderr+' Missing '+str(p))
  x=i%3*480;y=i//3*298;im=Image.open(p).convert('RGB');sheet.paste(im,(x,y+27));draw.text((x+7,y+7),f'{vid} / {t:.3f}s',(255,255,255))
  frames.append(dict(requested_seconds=t,path=str(p.relative_to(L)).replace('\\','/'),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),decoded_pixels_sha256=hashlib.sha256(im.tobytes()).hexdigest()))
 p=M/f'{vid}-s004-{name}-sheet.jpg';sheet.save(p,quality=94)
 records.append(dict(id=vid,name=name,times_seconds=times,sheet=str(p.relative_to(L)).replace('\\','/'),sheet_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),frames=frames,state='generated; pending visual inspection'))
record.write_text(json.dumps(records,indent=2),encoding='utf-8');print('Generated '+str(len(jobs))+' sheets; inspection pending.')
