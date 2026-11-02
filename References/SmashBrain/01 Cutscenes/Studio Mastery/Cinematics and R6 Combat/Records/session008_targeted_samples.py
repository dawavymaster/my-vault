from pathlib import Path
from PIL import Image,ImageDraw
import subprocess,json,hashlib,imageio_ffmpeg
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records';M=L/'Media'
jobs=[('yP0zYYpE5_o', 'low-support', [26.0, 26.2, 26.4, 26.6, 26.8, 27.0, 27.2, 27.4, 27.6, 27.8, 28.0, 28.2]), ('yP0zYYpE5_o', 'aerial-cinematic', [84.0, 84.2, 84.4, 84.6, 84.8, 85.0, 85.2, 85.4, 85.6, 85.8, 86.0, 86.2]), ('yP0zYYpE5_o', 'camera-coda', [91.0, 91.2, 91.4, 91.6, 91.8, 92.0, 92.2, 92.4, 92.6, 92.8, 93.0, 93.2]), ('-VJMHCs45NE', 'first-exchange', [40.0, 40.2, 40.4, 40.6, 40.8, 41.0, 41.2, 41.4, 41.6, 41.8, 42.0, 42.2]), ('-VJMHCs45NE', 'receiving', [44.0, 44.2, 44.4, 44.6, 44.8, 45.0, 45.2, 45.4, 45.6, 45.8, 46.0, 46.2]), ('-VJMHCs45NE', 'reversal', [48.0, 48.2, 48.4, 48.6, 48.8, 49.0, 49.2, 49.4, 49.6, 49.8, 50.0, 50.2]), ('-VJMHCs45NE', 'finish', [54.0, 54.2, 54.4, 54.6, 54.8, 55.0, 55.2, 55.4, 55.6, 55.8, 56.0, 56.2])]
p=R/'session008-video-samples.json';records=json.loads(p.read_text(encoding='utf-8')) if p.exists() else []
for vid,name,times in jobs:
 if not (M/f'{vid}-video-only.mp4').exists():continue
 if any(s['id']==vid and s['name']==name for s in records):continue
 sheet=Image.new('RGB',(1440,1192),(18,21,26));draw=ImageDraw.Draw(sheet);frames=[]
 for i,t in enumerate(times):
  f=M/f'{vid}-s008-{name}-{t}.jpg';cmd=[imageio_ffmpeg.get_ffmpeg_exe(),'-hide_banner','-loglevel','error','-ss',str(t),'-i',str(M/f'{vid}-video-only.mp4'),'-frames:v','1','-vf','scale=480:270:force_original_aspect_ratio=decrease,pad=480:270:(ow-iw)/2:(oh-ih)/2','-y',str(f)];r=subprocess.run(cmd,capture_output=True,text=True)
  if not f.exists():raise RuntimeError(r.stderr)
  im=Image.open(f).convert('RGB');x=i%3*480;y=i//3*298;sheet.paste(im,(x,y+27));draw.text((x+7,y+7),f'{vid} / {t:.3f}s',(255,255,255));frames.append(dict(requested_seconds=t,path=str(f.relative_to(L)).replace('\\','/'),sha256=hashlib.sha256(f.read_bytes()).hexdigest(),decoded_pixels_sha256=hashlib.sha256(im.tobytes()).hexdigest()))
 f=M/f'{vid}-s008-{name}-sheet.jpg';sheet.save(f,quality=94);records.append(dict(id=vid,name=name,times_seconds=times,sheet=str(f.relative_to(L)).replace('\\','/'),sheet_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),frames=frames,state='generated; review pending',aspect_ratio='preserved with letterbox'))
p.write_text(json.dumps(records,indent=2),encoding='utf-8');print('Sheets total: '+str(len(records)))
