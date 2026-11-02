from pathlib import Path
import subprocess,json,hashlib
from PIL import Image,ImageDraw
import imageio_ffmpeg
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat')
M=L/'Media'
jobs={'intro':[0,5,10,15,20,25,30,40,50,60,70,80], 'late':[1274,1286,1298,1310,1322,1334,1346,1358,1370,1382,1394,1406], 'finished-a':list(range(1355,1367)), 'finished-b':list(range(1367,1379))}
recs=[]
for name,times in jobs.items():
 sheet=Image.new('RGB',(1440,4*298),(20,23,28));d=ImageDraw.Draw(sheet)
 for i,t in enumerate(times):
  p=M/f'8zpYyH0EmxY-{name}-{t}.jpg'
  subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-hide_banner','-loglevel','error','-ss',str(t),'-i',str(M/'8zpYyH0EmxY-video-only.mp4'),'-frames:v','1','-vf','scale=480:270','-y',str(p)],check=True)
  x=i%3*480;y=i//3*298;sheet.paste(Image.open(p),(x,y+26));d.text((x+8,y+5),f'8zpYyH0EmxY / {t:.3f}s',(255,255,255))
 p=M/f'8zpYyH0EmxY-{name}-sheet.jpg';sheet.save(p,quality=94)
 recs.append({'times_seconds':times,'sheet':'Media/'+p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'review':'generated; inspection pending'})
(L/'Records/session002-video-samples.json').write_text(json.dumps(recs,indent=2),encoding='utf-8')
print('Four contact sheets generated, 48 timestamped samples, review pending.')
