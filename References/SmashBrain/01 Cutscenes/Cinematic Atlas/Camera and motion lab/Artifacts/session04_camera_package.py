from pathlib import Path
import json,subprocess,hashlib
from PIL import Image,ImageDraw
import imageio_ffmpeg
O=Path(__file__).parent/'session04-camera'
frames=[1,8,12,18,23,24,28,29,30,31,36,42,47,48,54,60,66,72]
for part in range(3):
 picks=frames[part*6:(part+1)*6];sheet=Image.new('RGB',(1280,3*390),(14,18,25));d=ImageDraw.Draw(sheet)
 for i,f in enumerate(picks):
  im=Image.open(O/'timeline'/f'{f:03d}.png').convert('RGB');x=(i%2)*640;y=(i//2)*390;sheet.paste(im,(x,y));d.text((x+8,y+364),f'frame {f} / source time {(f-1)/24:.4f}s',fill='white')
 sheet.save(O/f'timeline-contact-{part+1}.jpg',quality=92)
comparison=Image.new('RGB',(1280,3*390),(14,18,25));d=ImageDraw.Draw(comparison)
for i,f in enumerate([24,30,36]):
 for j,prefix in enumerate(['safe','crossed-v2']):
  im=Image.open(O/f'{prefix}-{f:03d}.png').convert('RGB');comparison.paste(im,(j*640,i*390));d.text((j*640+8,i*390+364),f'{prefix} frame {f}',fill='white')
comparison.save(O/'camera-side-comparison.jpg',quality=92)
ff=imageio_ffmpeg.get_ffmpeg_exe()
result=subprocess.run([ff,'-y','-v','error','-framerate','24','-start_number','1','-i',str(O/'timeline/%03d.png'),'-frames:v','72','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',str(O/'blocking-preview.mp4')],capture_output=True,text=True)
assert result.returncode==0,result.stderr
r=imageio_ffmpeg.read_frames(str(O/'blocking-preview.mp4'));meta=next(r);decoded=sum(1 for _ in r);assert decoded==72
vis=json.loads((O/'visibility-probes.json').read_text())
summary={'timelineFrameCount':72,'nativePixels':[640,360],'fps':24,'previewSeconds':3,'decodedPreviewFrames':decoded,'sourceReferenceVideos':0,'renderOperations':91,'renderBreakdown':{'initialSameSide':13,'mislabeledControls':3,'correctedControls':3,'timeline':72},'rootReviewSelectedFrames':frames,'reviewState':'contact sheets prepared; root inspection pending','visibilityContactProbes':[x for x in vis['probes'] if x['frame']==30],'previewBytes':(O/'blocking-preview.mp4').stat().st_size,'previewSha256':hashlib.sha256((O/'blocking-preview.mp4').read_bytes()).hexdigest()}
(O/'package.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
print(json.dumps(summary,indent=2))
