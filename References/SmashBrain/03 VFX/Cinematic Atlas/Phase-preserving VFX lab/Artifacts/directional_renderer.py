"""Original 2D energy/contact experiment. No engine, downloaded assets or meshes."""
from pathlib import Path
import math,json,hashlib,datetime,time,copy
import numpy as np
from PIL import Image,ImageDraw,ImageFont

ROOT=Path(__file__).resolve().parent
SPEC={'schema':'offline-directional-contact-0.1','seed':9182,'nativeFramePixels':240,
      'frames':16,'sequenceSeconds':1.2,'cleanupSeconds':1.05,'cellPixels':256,'paddingPixels':8,'grid':[4,4],
      'curvePoints':[[28.,182.],[77.,56.],[184.,104.]],'contactX':184.,'contactTime':.45,'travelStart':.075,
      'primaryTailParameterLength':.32,'primaryFadeSeconds':.22,
      'contactAccentOnset':.45,'contactAccentLife':.20,'contactAccentRise':.015,
      'aftermathOnset':.475,'aftermathIds':[f'fragment-{i:02d}' for i in range(9)],
      'primaryColorSrgb':[.12,.78,1.0],'contactColorSrgb':[1.,.78,.26],'aftermathColorSrgb':[1.,.46,.14],
      'coordinateConvention':'pixel coordinates, x right and y down; no world-space or stud conversion',
      'alphaConvention':'straight RGBA PNG; internally linear-light premultiplied source-over',
      'contactBoundaryScope':'authored vertical x=184 plane in diagnostic previews only; no collision solver',
      'frameOrder':'row-major left to right, top to bottom','engineExecution':'UNTESTED'}

def smooth(x):
    x=np.clip(x,0,1);return x*x*(3-2*x)
def to_linear(c):
    c=np.asarray(c,dtype=np.float64);return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def to_srgb(c):
    c=np.clip(c,0,1);return np.where(c<=.0031308,c*12.92,1.055*c**(1/2.4)-.055)
def random_channel(identity,channel,seed):
    return int.from_bytes(hashlib.sha256(f'{seed}|{identity}|{channel}'.encode()).digest()[:8],'big')/(2**64-1)
def bezier(u,spec=SPEC):
    a,b,c=[np.array(v,dtype=np.float64) for v in spec['curvePoints']]
    return (1-u)**2*a+2*(1-u)*u*b+u*u*c
def fragment_parameters(identity,spec=SPEC):
    r=lambda ch:random_channel(identity,ch,spec['seed'])
    return {'identity':identity,'birth':spec['aftermathOnset']+.025*r('birth'),
            'life':.27+.17*r('life'),'angle':math.pi+(-.9+1.8*r('angle')),
            'speed':65+45*r('speed'),'gravity':55.,'width':.55+.45*r('width')}
def state(t,spec=SPEC):
    active=0<t<spec['cleanupSeconds'];u=max(0.,min(1.,(t-spec['travelStart'])/(spec['contactTime']-spec['travelStart'])))
    primary=float(smooth((t-spec['travelStart'])/.035))*(1-float(smooth((t-spec['contactTime'])/spec['primaryFadeSeconds']))) if active else 0.
    age=t-spec['contactAccentOnset'];life=spec['contactAccentLife']
    accent=float(smooth(age/spec['contactAccentRise']))*(1-max(0.,age)/life)**1.2 if active and 0<=age<life else 0.
    fragments=[]
    for identity in spec['aftermathIds']:
        p=fragment_parameters(identity,spec);a=t-p['birth'];alive=active and 0<=a<p['life']
        if alive:
            dx=math.cos(p['angle'])*p['speed']*a;dy=math.sin(p['angle'])*p['speed']*a+.5*p['gravity']*a*a
            pos=np.array(spec['curvePoints'][-1])+[dx,dy]
            vel=np.array([math.cos(p['angle'])*p['speed'],math.sin(p['angle'])*p['speed']+p['gravity']*a])
            tail=pos-vel*.035;alpha=float(smooth(a/.025))*(1-a/p['life'])
        else:pos=tail=np.array(spec['curvePoints'][-1]);alpha=0.
        fragments.append({**p,'age':a,'active':alive,'head':pos.tolist(),'tail':tail.tolist(),'alpha':alpha})
    return {'t':t,'u':u,'tip':bezier(u,spec).tolist(),'primaryAlpha':primary,'accentAlpha':accent,'fragments':fragments}

def rgba(t,spec=SPEC,layer=None):
    n=spec['nativeFramePixels'];axis=np.arange(n,dtype=np.float64)+.5;X,Y=np.meshgrid(axis,axis)
    s=state(t,spec);acc=np.zeros((n,n,3));alpha=np.zeros((n,n))
    def over(a,color):
        nonlocal acc,alpha
        a=np.clip(a,0,1);acc=to_linear(color)*a[:,:,None]+acc*(1-a[:,:,None]);alpha=a+alpha*(1-a)
    def capsule(a,b,halfwidth,soft=.75):
        ax,ay=a;bx,by=b;vx,vy=bx-ax,by-ay;d=vx*vx+vy*vy
        q=np.clip(((X-ax)*vx+(Y-ay)*vy)/(d if d>1e-12 else 1.),0,1)
        distance=np.sqrt((X-(ax+q*vx))**2+(Y-(ay+q*vy))**2)
        return 1-smooth((distance-halfwidth+soft)/(2*soft))
    if layer in (None,'primary') and s['primaryAlpha']>0:
        start=max(0.,s['u']-spec['primaryTailParameterLength']);steps=np.linspace(start,s['u'],28)
        core=np.zeros((n,n));halo=np.zeros((n,n))
        for i,(u0,u1) in enumerate(zip(steps[:-1],steps[1:])):
            f=(i+.5)/(len(steps)-1);w=.45+2.6*math.sin(math.pi*f)**.7
            a,b=bezier(u0,spec),bezier(u1,spec)
            core=np.maximum(core,capsule(a,b,w));halo=np.maximum(halo,capsule(a,b,w+3.5,2.0))
        # Visible streak stays on the approach side. This is an authored image mask.
        visible=(X<=spec['contactX']).astype(float)
        over(halo*s['primaryAlpha']*.12*visible,spec['primaryColorSrgb'])
        over(core*s['primaryAlpha']*visible,spec['primaryColorSrgb'])
    if layer in (None,'accent') and s['accentAlpha']>0:
        p=np.array(spec['curvePoints'][-1]);a=np.zeros((n,n))
        for direction,length,width in [([-1,0],25,1.5),([-.25,-1],22,1.1),([-.40,1],18,1.1),([-.75,-.8],16,.85),([-.8,.6],15,.85)]:
            d=np.array(direction);d=d/np.linalg.norm(d);a=np.maximum(a,capsule(p,p+d*length,width))
        # Fixed spatial contact mark; only its opacity envelope changes with age.
        over(a*s['accentAlpha'],spec['contactColorSrgb'])
    if layer in (None,'aftermath'):
        for p in s['fragments']:
            if p['active']:over(capsule(p['tail'],p['head'],p['width'])*p['alpha'],spec['aftermathColorSrgb'])
    straight=np.divide(acc,alpha[:,:,None],out=np.zeros_like(acc),where=alpha[:,:,None]>0)
    out=np.zeros((n,n,4),np.uint8);out[:,:,:3]=np.round(to_srgb(straight)*255).astype(np.uint8);out[:,:,3]=np.round(alpha*255).astype(np.uint8)
    out[out[:,:,3]==0,:3]=0
    return out

def preview(pixels,light=False):
    n=pixels.shape[0];bg=np.zeros((n,n,3))+([.82,.85,.88] if light else [.025,.045,.075])
    # Contact panel is authoring context, absent from exported RGBA.
    bg[38:208,184:222]=[.60,.64,.68] if light else [.15,.20,.25]
    bg[38:208,183:185]=[.35,.40,.45] if light else [.39,.48,.56]
    a=pixels[:,:,3:4]/255.;rgb=to_linear(pixels[:,:,:3]/255.)*a+to_linear(bg)*(1-a)
    return Image.fromarray(np.round(to_srgb(rgb)*255).astype(np.uint8),'RGB')

def run():
    began=datetime.datetime.now(datetime.timezone.utc).isoformat();tic=time.monotonic()
    font=ImageFont.truetype('C:/Windows/Fonts/consola.ttf',13)
    variants={'aligned':copy.deepcopy(SPEC),'delayed':copy.deepcopy(SPEC)};variants['delayed']['contactAccentOnset']=.60
    rows=[];all_arrays={}
    for name,spec in variants.items():
        spec['sampleTimes']=[i*spec['sequenceSeconds']/spec['frames'] for i in range(spec['frames'])]
        folder=ROOT/name;folder.mkdir(exist_ok=True);atlas=Image.new('RGBA',(1024,1024),(0,0,0,0));arrays=[]
        sheet=Image.new('RGB',(960,1088),(6,12,20));draw=ImageDraw.Draw(sheet)
        for i,t in enumerate(spec['sampleTimes']):
            a=rgba(t,spec);arrays.append(a);im=Image.fromarray(a,'RGBA');path=folder/f'{i:03d}.png';im.save(path)
            atlas.paste(im,((i%4)*256+8,(i//4)*256+8));sheet.paste(preview(a),((i%4)*240,(i//4)*272))
            draw.text(((i%4)*240+5,(i//4)*272+246),f'{name} {t:.3f}s',font=font,fill=(220,230,240))
            rows.append({'variant':name,'frame':i,'t':t,'path':path.relative_to(ROOT).as_posix(),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'alphaPixels':int((a[:,:,3]>0).sum())})
        atlas.save(ROOT/f'atlas-{name}.png');sheet.save(ROOT/f'sequence-{name}.png');all_arrays[name]=arrays
        (ROOT/f'spec-{name}.json').write_text(json.dumps(spec,indent=2),encoding='utf-8')
    times=[.375,.45,.475,.525,.60,.675];comparison=Image.new('RGB',(1440,1088),(6,12,20));draw=ImageDraw.Draw(comparison)
    for row,(name,light) in enumerate([('aligned',False),('delayed',False),('aligned',True),('delayed',True)]):
        for col,t in enumerate(times):
            a=rgba(t,variants[name]);comparison.paste(preview(a,light),(col*240,row*272));draw.text((col*240+5,row*272+246),f'{name} {t:.3f}s',font=font,fill=(220,230,240))
    comparison.save(ROOT/'timing-comparison.png')
    tests=[]
    def test(name,passed,details=None):tests.append({'name':name,'passed':bool(passed),'details':details})
    diff=[k for k in variants['aligned'] if variants['aligned'][k]!=variants['delayed'][k]]
    test('one declared parameter differs',diff==['contactAccentOnset'],diff)
    test('tip reaches authored boundary at contact',np.linalg.norm(np.array(state(.45)['tip'])-np.array(SPEC['curvePoints'][-1]))<1e-12)
    test('tip remains on approach side over dense sample grid',all(state(float(t))['tip'][0]<=184+1e-12 for t in np.linspace(0,1.2,1001)))
    test('primary and aftermath layers identical across timing variants',all(np.array_equal(rgba(t,variants['aligned'],layer),rgba(t,variants['delayed'],layer)) for t in times for layer in ['primary','aftermath']))
    test('delay moves accent envelope by150ms',all(abs(state(float(t),variants['aligned'])['accentAlpha']-state(float(t)+.15,variants['delayed'])['accentAlpha'])<1e-12 for t in np.linspace(.4,.7,101)))
    test('no accent before declared onset',all(state(s['contactAccentOnset']-.001,s)['accentAlpha']==0 for s in variants.values()))
    test('no aftermath before declared onset',not any(p['active'] for p in state(SPEC['aftermathOnset']-.001)['fragments']))
    test('both variants blank at and after cleanup',all(not rgba(t,s)[:,:,3].any() for s in variants.values() for t in [-.1,0,1.05,1.2,2.]))
    test('all native alpha borders zero',all(not np.concatenate([a[0,:,3],a[-1,:,3],a[:,0,3],a[:,-1,3]]).any() for arr in all_arrays.values() for a in arr))
    test('active frames contain partial coverage',all(np.any((a[:,:,3]>0)&(a[:,:,3]<255)) for arr in all_arrays.values() for a in arr if a[:,:,3].any()))
    test('transparent pixels contain zero RGB',all(not a[a[:,:,3]==0,:3].any() for arr in all_arrays.values() for a in arr))
    test('same seed and parameters reproduce RGBA',np.array_equal(all_arrays['aligned'][8],rgba(.6,variants['aligned'])))
    changed=copy.deepcopy(SPEC);changed['seed']+=1
    test('changed seed changes aftermath',not np.array_equal(rgba(.6,SPEC,'aftermath'),rgba(.6,changed,'aftermath')))
    original={p['identity']:p for p in state(.6)['fragments']};reordered=copy.deepcopy(SPEC);reordered['aftermathIds']=['new-unrelated',*reversed(SPEC['aftermathIds'])]
    after={p['identity']:p for p in state(.6,reordered)['fragments']}
    test('named trajectories survive unrelated insertion',all(original[k]==after[k] for k in original))
    test('24 and60 shared times give identical state',all(state(2*k/24)==state(5*k/60) for k in range(16)))
    report={'startedUtc':began,'endedUtc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'elapsedSeconds':time.monotonic()-tic,
            'software':{'Pillow':__import__('PIL').__version__,'NumPy':np.__version__},'tests':tests,'passed':sum(t['passed'] for t in tests),'total':len(tests),'frames':rows,
            'comparisonTimes':times,'contactBoundary':'diagnostic authored plane only; no physical collision test',
            'visualReview':'pending direct inspection','runtime':'UNTESTED'}
    (ROOT/'validation.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
    print(json.dumps({'passed':report['passed'],'total':report['total'],'elapsedSeconds':report['elapsedSeconds']},indent=2));assert report['passed']==report['total']
if __name__=='__main__':run()
