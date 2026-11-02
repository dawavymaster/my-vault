from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import imageio_ffmpeg,subprocess,json,hashlib
O=Path(__file__).parent/'session05-support';font=ImageFont.truetype('C:/Windows/Fonts/consola.ttf',18)
def sheet(items,path,columns=3,width=400):
 h=int(width*360/640);out=Image.new('RGB',(columns*width,((len(items)+columns-1)//columns)*(h+26)),(17,20,26));d=ImageDraw.Draw(out)
 for i,(p,label) in enumerate(items):
  im=Image.open(p).convert('RGB').resize((width,h));x=(i%columns)*width;y=(i//columns)*(h+26);out.paste(im,(x,y));d.text((x+5,y+h+3),label,font=font,fill='white')
 out.save(path)
for half,frames in enumerate([[1,12,24,30],[36,48,60,72]],1):
 sheet([(O/f'{v}-{f:03d}.png',f'{v} frame {f}') for f in frames for v in ['planted','following']],O/f'comparison-{half}.jpg',2,640)
for n in range(6):
 fs=list(range(n*12+1,n*12+13));sheet([(O/'timeline'/f'{f:03d}.png',f'planted frame {f}') for f in fs],O/f'timeline-{n+1}.jpg')
ff=imageio_ffmpeg.get_ffmpeg_exe();p=O/'planted-preview.mp4'
r=subprocess.run([ff,'-v','error','-y','-framerate','24','-i',str(O/'timeline/%03d.png'),'-c:v','libx264','-pix_fmt','yuv420p','-crf','20',str(p)],capture_output=True,text=True);assert r.returncode==0,r.stderr
reader=imageio_ffmpeg.read_frames(str(p));meta=next(reader);count=sum(1 for _ in reader);assert count==72
report={'preview':p.name,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'metadata':meta,'decodedFrames':count,'originalAuthoredMediaNotSourceReference':True,'rootVisualReview':'prepared; pending','renderOperations':120,'renderBreakdown':{'initial':16,'v2':16,'v3':16,'finalTimeline':72},'retainedRevisionScope':'Initial stage full diagnostic retained; v2 only one image, manifest and script retained; v3 current files and timeline.'}
(O/'package.json').write_text(json.dumps(report,indent=2),encoding='utf-8');print(json.dumps(report,indent=2))
