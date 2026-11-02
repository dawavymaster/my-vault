from pathlib import Path
from PIL import Image,ImageDraw
import subprocess,json,hashlib,imageio_ffmpeg
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records';M=L/'Media'
jobs=[('3sAU1fPK0K4','environment-force',[55,57,59,61,63,65,67,69,71,73,75,77])]
p=R/'session005-video-samples.json';records=json.loads(p.read_text(encoding='utf-8')) if p.exists() else []
for vid,name,times in jobs:
 if not (M/f'{vid}-video-only.mp4').exists():continue
 if any(s['id']==vid and s['name']==name for s in records):continue
 sheet=Image.new('RGB',(1440,1192),(18,21,26));draw=ImageDraw.Draw(sheet);frames=[]
 for i,t in enumerate(times):
  f=M/f'{vid}-s005-{name}-{t}.jpg';cmd=[imageio_ffmpeg.get_ffmpeg_exe(),'-hide_banner','-loglevel','error','-ss',str(t),'-i',str(M/f'{vid}-video-only.mp4'),'-frames:v','1','-vf','scale=480:270:force_original_aspect_ratio=decrease,pad=480:270:(ow-iw)/2:(oh-ih)/2','-y',str(f)];r=subprocess.run(cmd,capture_output=True,text=True)
  if not f.exists():raise RuntimeError(r.stderr)
  im=Image.open(f).convert('RGB');x=i%3*480;y=i//3*298;sheet.paste(im,(x,y+27));draw.text((x+7,y+7),f'{vid} / {t:.3f}s',(255,255,255));frames.append(dict(requested_seconds=t,path=str(f.relative_to(L)).replace('\\','/'),sha256=hashlib.sha256(f.read_bytes()).hexdigest(),decoded_pixels_sha256=hashlib.sha256(im.tobytes()).hexdigest()))
 f=M/f'{vid}-s005-{name}-sheet.jpg';sheet.save(f,quality=94);records.append(dict(id=vid,name=name,times_seconds=times,sheet=str(f.relative_to(L)).replace('\\','/'),sheet_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),frames=frames,state='generated; review pending',aspect_ratio='preserved with letterbox'))
p.write_text(json.dumps(records,indent=2),encoding='utf-8');print('Sheets total: '+str(len(records)))
