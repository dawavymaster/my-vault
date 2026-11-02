"""Fresh-process saved-export checks and a separately labelled minification diagnostic."""
from pathlib import Path
import json,hashlib,datetime,copy
import numpy as np
from PIL import Image,ImageDraw,ImageFont
import baseline_renderer as R
import appearance_lab as L
D=Path(__file__).parent;P=D.parent/'session06-moving';report=json.loads((D/'experiment.json').read_text());tests=[]
def check(n,p,d=None):tests.append({'name':n,'passed':bool(p),'details':d})
specs=L.specs();times=report['captureTimes'];regenerated=[]
for name,s in specs.items():
    a=np.array(Image.open(D/f'atlas-{name}.png'));payload=np.zeros(a.shape[:2],bool);frames=[]
    check(name+' atlas dimensions and RGBA mode',a.shape==(1024,1024,4))
    same=True
    for i,t in enumerate(times):
        p=D/name/f'{i:03d}.png';im=Image.open(p);frame=np.array(im);x=(i%4)*256+8;y=(i//4)*256+8
        payload[y:y+240,x:x+240]=True;same&=np.array_equal(a[y:y+240,x:x+240],frame)
        fresh=R.rgba(t,s);regenerated.append(np.array_equal(fresh,frame))
        assert im.mode=='RGBA' and im.size==(240,240)
        frames.append(frame)
    check(name+' row-major cells exactly match individual native frames',same)
    check(name+' eight-pixel gutters remain zero RGBA',not a[~payload].any())
    wrong=a.copy();wrong[8:248,8:248]=frames[7]
    check(name+' deliberate cell replacement is detected',not np.array_equal(wrong[8:248,8:248],frames[0]))
    wrong=a.copy();wrong[0,0]=[1,2,3,255]
    check(name+' deliberate gutter contamination is detected',bool(wrong[~payload].any()))
check('Separate-process renderer reproduces all32 saved images',len(regenerated)==32 and all(regenerated))
oldmatches=[np.array_equal(np.array(Image.open(D/'baseline'/f'{i:03d}.png')),np.array(Image.open(P/'long'/f'{i:03d}.png'))) for i in range(16)]
check('All16 baseline images reproduce the previous long-lifetime case',all(oldmatches),{'matching':sum(oldmatches),'total':16})
check('Baseline renderer archived without modifications',hashlib.sha256((D/'baseline_renderer.py').read_bytes()).hexdigest()==hashlib.sha256((P/'moving_lab.py').read_bytes()).hexdigest())
check('Saved frame record hashes agree',all(hashlib.sha256((D/f['path']).read_bytes()).hexdigest()==f['sha256'] for f in report['frames']))

# This changes display sampling only, not effect authoring or trajectory parameters.
# Half-size tiles stay at120x120 in the contact sheet; they are never enlarged.
font=ImageFont.truetype('C:/Windows/Fonts/consola.ttf',12)
compare=[.4,.7,.825];sheet=Image.new('RGB',(1440,848),(6,10,18));draw=ImageDraw.Draw(sheet);offset=0
minified=[]
for name,size in [('baseline',240),('wider',240),('baseline',120),('wider',120)]:
    for col,(t,light) in enumerate([(t,light) for light in [False,True] for t in compare]):
        im=Image.fromarray(R.rgba(t,specs[name]))
        if size!=240:im=im.resize((size,size),Image.Resampling.LANCZOS)
        a=np.array(im);sheet.paste(R.preview(a,light),(col*240+(240-size)//2,offset))
        draw.text((col*240+3,offset+size+5),f'{name} {size}px {t:.3f}s',font=font,fill='white')
        minified.append({'variant':name,'nativeEffectPixels':240,'displayPixels':size,'seconds':t,'background':'light' if light else 'dark'})
    offset+=size+32
sheet.save(D/'minification-comparison.png')
out={'reviewedUtc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'tests':tests,'passed':sum(t['passed'] for t in tests),'total':len(tests),'minification':{'file':'minification-comparison.png','method':'Pillow RGBA LANCZOS resize from240 to120, then linear-light preview composition; native and reduced tiles shown at actual pixel dimensions. This is an offline inspection transform, not measured Roblox sampling.','tiles':minified},'limitations':['Transparent gutters alone cannot prove absence of GPU mip bleeding.','Byte and decoded equality do not certify engine imports or playback.','Repeated baseline images are retained controls, not additional source footage.']}
(D/'independent-audit.json').write_text(json.dumps(out,indent=2),encoding='utf-8');print(json.dumps({'passed':out['passed'],'total':out['total'],'baselineMatches':sum(oldmatches)}));assert all(x['passed'] for x in tests)
