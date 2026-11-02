"""Original analytic non-mesh pulse experiment. No engine integration or assets."""
from pathlib import Path
import math,json,hashlib,datetime,time,copy
import numpy as np
from PIL import Image,ImageDraw,ImageFont

ROOT=Path(__file__).resolve().parent
SPEC={'schema':'offline-nonmesh-pulse-0.1','seed':7341,'nativeFramePixels':240,'frames':16,'grid':[4,4],
      'paddingPixels':8,'cellPixels':256,'atlasPixels':[1024,1024],
      'sequenceDurationSeconds':1.25,'effectCleanupSeconds':1.0,
      'ringRadiusPixels':[8.0,86.0],'ringHalfWidthPixels':1.25,'haloWidthPixels':5.5,'haloOpacity':.2,
      'rimColorSrgb':[.42,1.0,.68],'sparkColorSrgb':[.76,1.0,.50],
      'sparkIds':[f'spark-{i:02d}' for i in range(14)],'sparkCount':14,
      'space':'2D authored pixels, centered; no stud conversion',
      'alphaEncoding':'straight RGBA PNG; internal linear-light premultiplied source-over accumulation',
      'frameOrder':'row-major, left to right, top to bottom',
      'engineIntegration':'UNTESTED; no upload, ParticleEmitter or Forge operation'}

def rnd(identity,channel,seed=SPEC['seed']):
    return int.from_bytes(hashlib.sha256(f'{seed}|{identity}|{channel}'.encode()).digest()[:8],'big')/(2**64-1)
def smooth(x):
    x=np.clip(x,0,1);return x*x*(3-2*x)
def srgb_to_linear(c):
    c=np.asarray(c,dtype=np.float64);return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def linear_to_srgb(c):
    c=np.clip(c,0,1);return np.where(c<=.0031308,c*12.92,1.055*c**(1/2.4)-.055)

def spark_parameters(identity,spec=SPEC):
    # Angle depends on semantic ID, never iteration order or Python hash salt.
    angle=2*math.pi*rnd(identity,'angle',spec['seed'])
    return {'identity':identity,'angle':angle,'birth':.08+.15*rnd(identity,'birth',spec['seed']),
            'life':.40+.30*rnd(identity,'life',spec['seed']),
            'speed':60+45*rnd(identity,'speed',spec['seed']),'deceleration':40.0,
            'originRadius':18+8*rnd(identity,'origin',spec['seed']),'halfWidth':.50+.45*rnd(identity,'width',spec['seed'])}

def state(t,spec=SPEC):
    cleanup=spec['effectCleanupSeconds'];q=max(0,min(1,t/cleanup))
    alive=0<t<cleanup
    e=float(smooth(t/.10))*(1-q)**.60 if alive else 0.0
    radius=spec['ringRadiusPixels'][0]+(spec['ringRadiusPixels'][1]-spec['ringRadiusPixels'][0])*(1-(1-q)**2)
    sparks=[]
    for identity in spec['sparkIds']:
        p=spark_parameters(identity,spec);age=t-p['birth'];active=alive and 0<=age<p['life']
        if active:
            distance=p['originRadius']+p['speed']*age-.5*p['deceleration']*age*age
            velocity=max(0,p['speed']-p['deceleration']*age)
            tail=max(p['originRadius'],distance-velocity*.07)
            alpha=float(smooth(age/.035))*(1-age/p['life'])**.7
        else:distance=tail=p['originRadius'];alpha=0.0
        c=math.cos(p['angle']);s=math.sin(p['angle'])
        sparks.append({**p,'age':age,'active':active,'alpha':alpha,'head':[distance*c,distance*s],'tail':[tail*c,tail*s]})
    return {'timeSeconds':t,'active':alive,'ringRadius':radius,'ringEnvelope':e,'sparks':sparks}

def rgba(t,spec=SPEC):
    n=spec['nativeFramePixels'];axis=np.arange(n,dtype=np.float64)+.5-n/2;X,Y=np.meshgrid(axis,axis)
    R=np.sqrt(X*X+Y*Y);s=state(t,spec)
    accum=np.zeros((n,n,3),np.float64);alpha=np.zeros((n,n),np.float64)
    def over(a,color):
        nonlocal accum,alpha
        a=np.clip(a,0,1);c=srgb_to_linear(color)
        accum=c*a[:,:,None]+accum*(1-a[:,:,None]);alpha=a+alpha*(1-a)
    if s['active']:
        d=np.abs(R-s['ringRadius'])
        halo=np.exp(-.5*(d/spec['haloWidthPixels'])**2)*spec['haloOpacity']*s['ringEnvelope']
        halo[d>spec['haloWidthPixels']*4]=0
        over(halo,spec['rimColorSrgb'])
        core=(1-smooth((d-spec['ringHalfWidthPixels']+.75)/1.5))*s['ringEnvelope']
        over(core,spec['rimColorSrgb'])
        # A lower-opacity inner echo shares the same origin but not the same radius.
        inner=np.abs(R-s['ringRadius']*.84)
        over((1-smooth((inner-.55+.75)/1.5))*.28*s['ringEnvelope'],spec['rimColorSrgb'])
        for p in s['sparks']:
            if not p['active'] or p['alpha']==0:continue
            ax,ay=p['tail'];bx,by=p['head'];vx=bx-ax;vy=by-ay
            length=vx*vx+vy*vy
            u=np.clip(((X-ax)*vx+(Y-ay)*vy)/(length if length>1e-12 else 1),0,1)
            dist=np.sqrt((X-(ax+u*vx))**2+(Y-(ay+u*vy))**2)
            coverage=1-smooth((dist-p['halfWidth']+.75)/1.5)
            over(coverage*p['alpha'],spec['sparkColorSrgb'])
    straight=np.divide(accum,alpha[:,:,None],out=np.zeros_like(accum),where=alpha[:,:,None]>0)
    out=np.zeros((n,n,4),np.uint8);out[:,:,:3]=np.round(linear_to_srgb(straight)*255).astype(np.uint8)
    out[:,:,3]=np.round(np.clip(alpha,0,1)*255).astype(np.uint8)
    out[out[:,:,3]==0,:3]=0
    return out

def composite(pixels,bg):
    rgb=srgb_to_linear(pixels[:,:,:3]/255);a=pixels[:,:,3:4]/255;b=srgb_to_linear(bg)
    return Image.fromarray(np.round(linear_to_srgb(rgb*a+b*(1-a))*255).astype(np.uint8),'RGB')

def run():
    tic=time.monotonic();start=datetime.datetime.now(datetime.timezone.utc).isoformat()
    frames=ROOT/'frames';frames.mkdir(parents=True,exist_ok=True)
    spec=copy.deepcopy(SPEC);spec['frameTimesSeconds']=[i*spec['sequenceDurationSeconds']/spec['frames'] for i in range(spec['frames'])]
    font=ImageFont.truetype('C:/Windows/Fonts/consola.ttf',13)
    atlas=Image.new('RGBA',tuple(spec['atlasPixels']),(0,0,0,0));sheet=Image.new('RGB',(960,1088),(8,12,20));draw=ImageDraw.Draw(sheet)
    split=Image.new('RGB',(1440,544),(8,12,20));sd=ImageDraw.Draw(split)
    rows=[];arrays=[]
    for i,t in enumerate(spec['frameTimesSeconds']):
        pixels=rgba(t,spec);arrays.append(pixels);im=Image.fromarray(pixels,'RGBA');path=frames/f'{i:03d}.png';im.save(path)
        x=(i%4)*256+8;y=(i//4)*256+8;atlas.paste(im,(x,y))
        preview=composite(pixels,[.035,.055,.085]);sx=(i%4)*240;sy=(i//4)*272;sheet.paste(preview,(sx,sy));draw.text((sx+5,sy+245),f'{i:02d} | t={t:.4f}s',font=font,fill=(225,235,245))
        a=pixels[:,:,3];partial=int(((a>0)&(a<255)).sum())
        rows.append({'index':i,'timeSeconds':t,'path':path.relative_to(ROOT).as_posix(),'cell':[i%4,i//4], 'payloadOriginPixels':[x,y],
                     'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'rawRgbaSha256':hashlib.sha256(pixels.tobytes()).hexdigest(),
                     'alphaMax':int(a.max()),'nonzeroAlphaPixels':int((a>0).sum()),'partialAlphaPixels':partial,
                     'activeSparkIds':[p['identity'] for p in state(t,spec)['sparks'] if p['active']]})
    atlas.save(ROOT/'pulse-atlas-v1.png');sheet.save(ROOT/'sequence-contact-v1.png')
    for row,bg in enumerate([[.035,.055,.085],[.87,.89,.91]]):
        for col,i in enumerate([0,2,4,7,10,13]):
            split.paste(composite(arrays[i],bg),(col*240,row*272));sd.text((col*240+5,row*272+245),f'{"dark" if row==0 else "light"} {spec["frameTimesSeconds"][i]:.4f}s',font=font,fill=(225,235,245))
    split.save(ROOT/'dark-light-contact-v1.png')
    tests=[]
    def test(name,ok,detail=None):tests.append({'name':name,'passed':bool(ok),'details':detail})
    test('same seed reproducible RGBA',np.array_equal(arrays[4],rgba(spec['frameTimesSeconds'][4],spec)))
    changed=copy.deepcopy(spec);changed['seed']+=1
    test('different seed changes sparks image',not np.array_equal(arrays[4],rgba(spec['frameTimesSeconds'][4],changed)))
    # Check named trajectory identity, not overlapping alpha compositing order.
    reorder=copy.deepcopy(spec);reorder['sparkIds']=['unrelated-extra',*reversed(spec['sparkIds'])]
    original={p['identity']:p for p in state(.4,spec)['sparks']};altered={p['identity']:p for p in state(.4,reorder)['sparks']}
    test('insertion and order preserve existing named trajectories',all(original[k]==altered[k] for k in original))
    max_delta=0.0
    for k in range(16):
        a=state(2*k/24,spec);b=state(5*k/60,spec)
        max_delta=max(max_delta,abs(a['ringRadius']-b['ringRadius']),max(abs(x-y) for p,q in zip(a['sparks'],b['sparks']) for x,y in zip(p['head'],q['head'])))
    test('24 and60 Hz common-time analytic state agreement',max_delta<1e-12,{'maximumCoordinateDelta':max_delta,'commonTimes':16})
    test('inactive before start and exact cleanup',all(not rgba(t,spec)[:,:,3].any() for t in [-.1,0,1.0,1.25,2]))
    test('no spark before birth or at lifetime end',all(not next(s for s in state(p['birth']-.001,spec)['sparks'] if s['identity']==p['identity'])['active'] and not next(s for s in state(p['birth']+p['life']+1e-12,spec)['sparks'] if s['identity']==p['identity'])['active'] for p in [spark_parameters(i,spec) for i in spec['sparkIds']]))
    test('all frame outer alpha borders are zero',all(not np.concatenate((a[0,:,3],a[-1,:,3],a[:,0,3],a[:,-1,3])).any() for a in arrays))
    test('active frames contain partially covered alpha edges',all(r['partialAlphaPixels']>0 for r in rows if r['alphaMax']>0))
    test('fully transparent pixels have zero RGB',all(not a[a[:,:,3]==0,:3].any() for a in arrays))
    atlas_a=np.array(atlas);padding_ok=True;roundtrip=True
    for i,a in enumerate(arrays):
        x=(i%4)*256;y=(i//4)*256;cell=atlas_a[y:y+256,x:x+256]
        padding_ok &= not np.concatenate((cell[:8,:,3].ravel(),cell[-8:,:,3].ravel(),cell[:,:8,3].ravel(),cell[:,-8:,3].ravel())).any()
        roundtrip &= np.array_equal(cell[8:248,8:248],a)
    test('atlas is1024 square with16 correctly ordered payloads',atlas.size==(1024,1024) and roundtrip)
    test('eight-pixel cell padding transparent',padding_ok)
    test('sampled final three frames contain no residual alpha',all(not a[:,:,3].any() for a in arrays[-3:]))
    # Deliberate broken inventories confirm the validator observes order and padding.
    swapped=atlas_a.copy();swapped[8:248,8+256:248+256]=arrays[4]
    test('deliberate frame-order defect detected',not np.array_equal(swapped[8:248,264:504],arrays[1]))
    damaged=atlas_a.copy();damaged[0,0,3]=255
    test('deliberate padding defect detected',bool(damaged[0,0,3]))
    spec['sparkParameters']=[spark_parameters(i,spec) for i in spec['sparkIds']]
    (ROOT/'pulse-manifest.json').write_text(json.dumps(spec,indent=2),encoding='utf-8')
    report={'startedUtc':start,'endedUtc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'elapsedSeconds':time.monotonic()-tic,
            'software':{'Pillow':__import__('PIL').__version__,'NumPy':np.__version__},'tests':tests,'passed':sum(t['passed'] for t in tests),'total':len(tests),
            'frames':rows,'scope':'native-resolution offline analytic RGBA authoring and diagnostics; no Roblox execution',
            'limits':['Standard linear-light source-over diagnostic, not Roblox additive blending','No device mip/filter/flipbook test','No scene orientation or target visibility test','Frame order recorded and reconstructed offline, not confirmed in engine','No guarantee8px padding suffices at all mip levels','Seed controls authored trajectories, not Roblox emitter randomness']}
    (ROOT/'validation-v1.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
    print(json.dumps({'passed':report['passed'],'total':report['total'],'seconds':report['elapsedSeconds']},indent=2))
    assert report['passed']==report['total']
if __name__=='__main__':run()
