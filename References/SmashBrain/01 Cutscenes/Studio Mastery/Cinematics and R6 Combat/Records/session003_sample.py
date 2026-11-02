from pathlib import Path
import subprocess,json,hashlib
from PIL import Image,ImageDraw
import imageio_ffmpeg
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat')
M=L/'Media'
jobs={'departure-detail':[round(44.15+i*.05,2) for i in range(12)]}
recs=json.loads((L/'Records/session003-video-samples.json').read_text())
for name,times in jobs.items():
 sheet=Image.new('RGB',(1440,4*298),(20,23,28));d=ImageDraw.Draw(sheet)
 for i,t in enumerate(times):
  p=M/f'T6wnbfVDmVE-{name}-{t}.jpg'
  subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-hide_banner','-loglevel','error','-ss',str(t),'-i',str(M/'T6wnbfVDmVE-video-only.mp4'),'-frames:v','1','-vf','scale=480:270','-y',str(p)],check=True)
  x=i%3*480;y=i//3*298;sheet.paste(Image.open(p),(x,y+26));d.text((x+8,y+5),f'T6wnbfVDmVE / {t:.3f}s',(255,255,255))
 p=M/f'T6wnbfVDmVE-{name}-sheet.jpg';sheet.save(p,quality=94)
 recs.append({'times_seconds':times,'sheet':'Media/'+p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'review':'generated; inspection pending'})
(L/'Records/session003-video-samples.json').write_text(json.dumps(recs,indent=2),encoding='utf-8')
print('Overview generated; review pending.')
