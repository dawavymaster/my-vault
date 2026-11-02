"""Original analytic moving source with independently aged deposited segments.
This is neither Roblox Trail emulation nor a collision/fluids simulation.
"""
from pathlib import Path
import copy,datetime,hashlib,json,math,sys,time
import numpy as np
from PIL import Image,ImageDraw,ImageFont

ROOT=Path(__file__).resolve().parent
SPEC={'schema':'offline-moving-streak-0.1','seed':602913,'framePixels':240,'frameCount':16,'displaySeconds':1.2,
      'pathPoints':[[25.,184.],[93.,31.],[211.,139.]],'travelStart':.10,'travelStop':.70,
      'headFadeSeconds':.04,'emissionStep':.025,'emissionCount':24,'trailLifetime':.12,
      'trailWidthAtBirth':2.8,'trailColorSrgb':[.12,.53,.92],'headColorSrgb':[.25,.95,1.],
      'driftPixelsPerSecond':[8.,16.],'cellPixels':256,'padding':8,'grid':[4,4],
      'coordinates':'pixels, x right, y down; no world/stud conversion',
      'storage':'straight RGBA PNG; internal linear-light premultiplied composition'}

def smooth(x):x=np.clip(x,0,1);return x*x*(3-2*x)
def linear(c):c=np.asarray(c,dtype=float);return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def srgb(c):c=np.clip(c,0,1);return np.where(c<=.0031308,c*12.92,1.055*c**(1/2.4)-.055)
def rand(identifier,channel,seed):return int.from_bytes(hashlib.sha256(f'{seed}:{identifier}:{channel}'.encode()).digest()[:8],'big')/(2**64-1)
def trajectory(t,s=SPEC):
    u=np.clip((t-s['travelStart'])/(s['travelStop']-s['travelStart']),0,1)
    a,b,c=np.array(s['pathPoints']);return (1-u)**2*a+2*(1-u)*u*b+u*u*c
def tangent(t,s=SPEC):
    u=np.clip((t-s['travelStart'])/(s['travelStop']-s['travelStart']),0,1);a,b,c=np.array(s['pathPoints']);v=2*(1-u)*(b-a)+2*u*(c-b);return v/np.linalg.norm(v)
def births(s=SPEC):
    rows=[]
    for i in range(s['emissionCount']):
        name=f'trace-{i:03d}';t=s['travelStart']+i*s['emissionStep'];v=tangent(t,s);normal=np.array([-v[1],v[0]])
        speed=s['driftPixelsPerSecond'][0]+rand(name,'normal-speed',s['seed'])*(s['driftPixelsPerSecond'][1]-s['driftPixelsPerSecond'][0]);sign=-1 if rand(name,'side',s['seed'])<.5 else 1
        rows.append({'id':name,'birth':t,'a':trajectory(max(s['travelStart'],t-s['emissionStep']),s).tolist(),'b':trajectory(t,s).tolist(),'drift':(normal*speed*sign).tolist()})
    return rows
def state(t,s=SPEC):
    tip=trajectory(t,s);headAlpha=float(smooth((t-s['travelStart'])/.008))*(1-float(smooth((t-s['travelStop'])/s['headFadeSeconds']))) if t>=s['travelStart'] else 0.
    live=[]
    for b in births(s):
        age=t-b['birth'];life=s['trailLifetime']
        if age>=0 and age+1e-12<life:
            phase=age/life;shift=np.array(b['drift'])*age
            live.append({**b,'age':age,'death':b['birth']+life,'aNow':(np.array(b['a'])+shift).tolist(),'bNow':(np.array(b['b'])+shift).tolist(),'alpha':float(smooth(age/.008))*(1-phase)**1.5,'halfWidth':s['trailWidthAtBirth']*(1-phase)+.25})
    return {'time':t,'tip':tip.tolist(),'headAlpha':headAlpha,'segments':live,'emissionActive':s['travelStart']<=t<s['travelStop']}

def rgba(t,s=SPEC,layer='all'):
    n=s['framePixels'];a=np.arange(n,dtype=float)+.5;X,Y=np.meshgrid(a,a);rgb=np.zeros((n,n,3));alpha=np.zeros((n,n));st=state(t,s)
    def capsule(p,q,w,soft=.65):
        p=np.array(p);q=np.array(q);v=q-p;d=float(v@v);u=np.clip(((X-p[0])*v[0]+(Y-p[1])*v[1])/(d if d>1e-12 else 1),0,1);distance=np.hypot(X-p[0]-u*v[0],Y-p[1]-u*v[1]);return 1-smooth((distance-w+soft)/(2*soft))
    def over(mask,color):
        nonlocal rgb,alpha
        mask=np.clip(mask,0,1);rgb=linear(color)*mask[:,:,None]+rgb*(1-mask[:,:,None]);alpha=mask+alpha*(1-mask)
    if layer in ('all','trail'):
        for b in st['segments']:
            over(capsule(b['aNow'],b['bNow'],b['halfWidth']+2.0,1.5)*b['alpha']*.15,s['trailColorSrgb'])
            over(capsule(b['aNow'],b['bNow'],b['halfWidth'])*b['alpha'],s['trailColorSrgb'])
    if layer in ('all','head') and st['headAlpha']>0:
        back=trajectory(max(s['travelStart'],min(t,s['travelStop'])-.022),s);tip=st['tip']
        over(capsule(back,tip,6.3,2)*st['headAlpha']*.13,s['headColorSrgb']);over(capsule(back,tip,3.0,.8)*st['headAlpha'],s['headColorSrgb'])
    straight=np.divide(rgb,alpha[:,:,None],out=np.zeros_like(rgb),where=alpha[:,:,None]>0)
    out=np.zeros((n,n,4),np.uint8);out[:,:,:3]=np.round(srgb(straight)*255).astype(np.uint8);out[:,:,3]=np.round(alpha*255).astype(np.uint8);out[out[:,:,3]==0,:3]=0;return out

def preview(a,light=False):
    n=a.shape[0];bg=np.zeros((n,n,3))+([.83,.85,.88] if light else [.025,.04,.07]);grid=[.76,.79,.82] if light else [.065,.085,.115]
    bg[::40,:,:]=grid;bg[:,::40,:]=grid;opacity=a[:,:,3:4]/255.;out=linear(a[:,:,:3]/255.)*opacity+linear(bg)*(1-opacity)
    return Image.fromarray(np.round(srgb(out)*255).astype(np.uint8))

def run():
    started=datetime.datetime.now(datetime.timezone.utc).isoformat();tic=time.monotonic();font=ImageFont.truetype('C:/Windows/Fonts/consola.ttf',13)
    variants={'short':copy.deepcopy(SPEC),'long':copy.deepcopy(SPEC)};variants['long']['trailLifetime']=.30
    samples=[i*1.2/16 for i in range(16)];records=[];arrays={};metrics={}
    for name,s in variants.items():
        (ROOT/name).mkdir(parents=True,exist_ok=True);arr=[];atlas=Image.new('RGBA',(1024,1024),(0,0,0,0));sheet=Image.new('RGB',(960,1088),(6,10,18))
        for i,t in enumerate(samples):
            a=rgba(t,s);arr.append(a);p=ROOT/name/f'{i:03d}.png';Image.fromarray(a).save(p);atlas.paste(Image.fromarray(a),((i%4)*256+8,(i//4)*256+8));sheet.paste(preview(a),((i%4)*240,(i//4)*272));ImageDraw.Draw(sheet).text(((i%4)*240+3,(i//4)*272+245),f'{name} t={t:.3f}s',font=font,fill=(225,235,245))
            records.append({'variant':name,'frame':i,'seconds':t,'path':p.relative_to(ROOT).as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'visiblePixels':int((a[:,:,3]>0).sum())})
        arrays[name]=arr;atlas.save(ROOT/f'atlas-{name}.png');sheet.save(ROOT/f'sequence-{name}.png');(ROOT/f'spec-{name}.json').write_text(json.dumps(s,indent=2),encoding='utf-8')
        metrics[name]={'lastBirth':births(s)[-1]['birth'],'lastSegmentDeath':births(s)[-1]['birth']+s['trailLifetime'],'aliveCounts':{str(t):len(state(t,s)['segments']) for t in [.25,.4,.55,.7,.825,.95,1.0]},'alphaPixelSums':{str(t):int(rgba(t,s,'trail')[:,:,3].sum()) for t in [.4,.7,.825,.95]}}
    compare=[.25,.4,.55,.7,.825,.95];sheet=Image.new('RGB',(1440,1088),(6,10,18));draw=ImageDraw.Draw(sheet)
    for row,(name,light) in enumerate([('short',False),('long',False),('short',True),('long',True)]):
        for col,t in enumerate(compare):sheet.paste(preview(rgba(t,variants[name]),light),(col*240,row*272));draw.text((col*240+3,row*272+245),f'{name} t={t:.3f}s',font=font,fill=(225,235,245))
    sheet.save(ROOT/'persistence-comparison.png')
    layers=Image.new('RGB',(1440,816),(6,10,18));draw=ImageDraw.Draw(layers)
    for row,layer in enumerate(['head','trail','all']):
        for col,t in enumerate(compare):layers.paste(preview(rgba(t,variants['long'],layer)),(col*240,row*272));draw.text((col*240+3,row*272+245),f'{layer} t={t:.3f}s',font=font,fill=(225,235,245))
    layers.save(ROOT/'layer-clock-comparison.png')
    tests=[]
    def test(n,p,d=None):tests.append({'name':n,'passed':bool(p),'details':d})
    test('only trailLifetime differs',[k for k in variants['short'] if variants['short'][k]!=variants['long'][k]]==['trailLifetime'])
    test('births identities positions and drift are identical',births(variants['short'])==births(variants['long']))
    test('head-only images identical across variants',all(np.array_equal(rgba(t,variants['short'],'head'),rgba(t,variants['long'],'head')) for t in compare))
    test('source tip moves monotonically in x until stop',all(trajectory(float(a))[0]<trajectory(float(b))[0] for a,b in zip(np.linspace(.1,.7,101)[:-1],np.linspace(.1,.7,101)[1:])))
    test('exactly24 fixed births before stop',len(births())==24 and all(b['birth']<SPEC['travelStop'] for b in births()))
    test('40Hz birth schedule is not16-cell output schedule',abs(births()[1]['birth']-births()[0]['birth']-.025)<1e-12 and abs(samples[1]-samples[0]-.075)<1e-12)
    test('segment010 position follows stored drift not current source',all(np.linalg.norm(np.array(next(b for b in state(t,variants['long'])['segments'] if b['id']=='trace-010')['bNow'])-(np.array(births()[10]['b'])+np.array(births()[10]['drift'])*(t-births()[10]['birth'])))<1e-12 for t in [.4,.5,.6]))
    test('long trail survives after head vanishes',state(.825,variants['long'])['headAlpha']==0 and len(state(.825,variants['long'])['segments'])>0 and rgba(.825,variants['long'])[:,:,3].any())
    test('short trail is blank by0.825',not rgba(.825,variants['short'])[:,:,3].any())
    test('both variants blank at1.0 and after',all(not rgba(t,s)[:,:,3].any() for s in variants.values() for t in [1.0,1.2,2.0]))
    test('same seed reproduces sampled pixels',np.array_equal(arrays['long'][8],rgba(samples[8],variants['long'])))
    other=copy.deepcopy(variants['long']);other['seed']+=1;test('changed seed changes trail drift pixels',not np.array_equal(rgba(.55,other,'trail'),rgba(.55,variants['long'],'trail')))
    test('common24and60times yield same analytic state',all(state(2*k/24,variants['long'])==state(5*k/60,variants['long']) for k in range(15)))
    test('native borders remain transparent',all(not np.concatenate([a[0,:,3],a[-1,:,3],a[:,0,3],a[:,-1,3]]).any() for arr in arrays.values() for a in arr))
    test('zeroalpha pixels have zero RGB',all(not a[a[:,:,3]==0,:3].any() for arr in arrays.values() for a in arr))
    (ROOT/'birth-ledger.json').write_text(json.dumps(births(),indent=2),encoding='utf-8')
    report={'startedUtc':started,'endedUtc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'elapsedSeconds':time.monotonic()-tic,'software':{'Python':sys.version,'NumPy':np.__version__,'Pillow':__import__('PIL').__version__},'sampleTimes':samples,'compareTimes':compare,'metrics':metrics,'frames':records,'tests':tests,'passed':sum(x['passed'] for x in tests),'total':len(tests),'visualReview':'pending','scope':'Original2D deposition model, not RobloxTrail implementation. Segments have fixed birth-space endpoints plus authored normal drift; head follows continuous path. No collision or physics.'}
    (ROOT/'experiment.json').write_text(json.dumps(report,indent=2),encoding='utf-8');print(json.dumps({k:report[k] for k in ['metrics','passed','total','elapsedSeconds']},indent=2));assert report['passed']==report['total']
if __name__=='__main__':run()
