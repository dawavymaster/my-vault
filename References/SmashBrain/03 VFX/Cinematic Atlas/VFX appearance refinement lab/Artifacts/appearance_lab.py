"""Width-only analytic appearance experiment using the archived original renderer.
No Roblox/engine execution, device test, collision, texture download or physical simulation.
"""
from pathlib import Path
import json,copy,datetime,hashlib,time,sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
import baseline_renderer as R
D=Path(__file__).parent

def specs():
    baseline=json.loads((D/'baseline-spec.json').read_text())
    wider=copy.deepcopy(baseline);wider['trailWidthAtBirth']=4.6
    return {'baseline':baseline,'wider':wider}

def main():
    start=datetime.datetime.now(datetime.timezone.utc).isoformat();tic=time.monotonic()
    variants=specs();times=[i*.075 for i in range(16)];compare=[.25,.40,.55,.70,.825,.95]
    font=ImageFont.truetype('C:/Windows/Fonts/consola.ttf',13);frames=[];arrays={};tests=[];metrics={}
    def check(name,passed,detail=None):tests.append({'name':name,'passed':bool(passed),'details':detail})
    for name,s in variants.items():
        (D/name).mkdir(exist_ok=True);atlas=Image.new('RGBA',(1024,1024));sequence=Image.new('RGB',(960,1088),(6,10,18));arr=[]
        for i,t in enumerate(times):
            a=R.rgba(t,s);arr.append(a);p=D/name/f'{i:03d}.png';Image.fromarray(a).save(p)
            atlas.paste(Image.fromarray(a),((i%4)*256+8,(i//4)*256+8))
            sequence.paste(R.preview(a),((i%4)*240,(i//4)*272));ImageDraw.Draw(sequence).text(((i%4)*240+3,(i//4)*272+245),f'{name} {t:.3f}s',font=font,fill='white')
            frames.append({'variant':name,'index':i,'seconds':t,'path':p.relative_to(D).as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
        atlas.save(D/f'atlas-{name}.png');sequence.save(D/f'sequence-{name}.png');arrays[name]=arr
        (D/f'spec-{name}.json').write_text(json.dumps(s,indent=2),encoding='utf-8')
        metrics[name]={str(t):{'liveSegments':len(R.state(t,s)['segments']),'trailAlphaPixelSum':int(R.rgba(t,s,'trail')[:,:,3].sum()),'nonzeroTrailPixels':int((R.rgba(t,s,'trail')[:,:,3]>0).sum())} for t in compare}
    for layer,filename in [('all','width-comparison.png'),('trail','trail-only-comparison.png')]:
        sheet=Image.new('RGB',(1440,1088),(6,10,18));draw=ImageDraw.Draw(sheet)
        for row,(name,light) in enumerate([('baseline',False),('wider',False),('baseline',True),('wider',True)]):
            for col,t in enumerate(compare):
                a=R.rgba(t,variants[name],layer);sheet.paste(R.preview(a,light),(col*240,row*272));draw.text((col*240+3,row*272+245),f'{name} {t:.3f}s',font=font,fill='white')
        sheet.save(D/filename)
    b,w=variants.values()
    check('Only trailWidthAtBirth differs',[k for k in b if b[k]!=w[k]]==['trailWidthAtBirth'])
    check('Birth ledger and drift unchanged',R.births(b)==R.births(w))
    def stripwidth(x):
        d=copy.deepcopy(x)
        for seg in d['segments']:del seg['halfWidth']
        return d
    check('Travel emission age opacity death unchanged at 241 common instants',all(stripwidth(R.state(t/200,b))==stripwidth(R.state(t/200,w)) for t in range(241)))
    check('Head-only pixels unchanged at all capture and diagnostic times',all(np.array_equal(R.rgba(t,b,'head'),R.rgba(t,w,'head')) for t in sorted(set(times+compare))))
    check('Wider halfwidth follows the same normalized-age shrink curve',all(abs(sw['halfWidth']-sb['halfWidth']-1.8*(1-sb['age']/.3))<1e-12 for t in compare for sb,sw in zip(R.state(t,b)['segments'],R.state(t,w)['segments'])))
    check('Deterministic rerender matches both representative images',all(np.array_equal(arrays[n][7],R.rgba(times[7],s)) for n,s in variants.items()))
    changed=copy.deepcopy(w);changed['seed']+=1
    check('Different seed changes drift appearance',not np.array_equal(R.rgba(.55,w),R.rgba(.55,changed)))
    check('24 and60 evaluation agree at mathematically shared times',all(R.state(2*k/24,w)==R.state(5*k/60,w) for k in range(15)))
    check('Travel head and trail cleanup times are unchanged',all(R.state(.7,s)['tip']==[211.,139.] and R.state(.74,s)['headAlpha']==0 and not R.rgba(.975,s)[:,:,3].any() and not R.rgba(1.5,s)[:,:,3].any() for s in variants.values()))
    check('All native image edges are fully transparent',all(not np.concatenate([a[0,:,3],a[-1,:,3],a[:,0,3],a[:,-1,3]]).any() for arr in arrays.values() for a in arr))
    check('Transparent stored pixels carry zero RGB',all(not a[a[:,:,3]==0,:3].any() for arr in arrays.values() for a in arr))
    check('Wider coverage never reduces alpha at same pixel in comparison frames',all(np.all(R.rgba(t,w)[:,:,3]>=R.rgba(t,b)[:,:,3]) for t in compare))
    check('Blank pre-start and ending frames stay identical',all(np.array_equal(arrays['baseline'][i],arrays['wider'][i]) and not arrays['wider'][i][:,:,3].any() for i in [0,1,13,14,15]))
    result={'startedUtc':start,'endedUtc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'executionSeconds':time.monotonic()-tic,'software':{'Python':sys.version,'NumPy':np.__version__,'Pillow':__import__('PIL').__version__},'change':{'field':'trailWidthAtBirth','baseline':2.8,'wider':4.6,'units':'pixel halfwidth amplitude; actual halfwidth adds0.25 and shrinks with normalized age'},'captureTimes':times,'diagnosticTimes':compare,'frames':frames,'metrics':metrics,'tests':tests,'passed':sum(x['passed'] for x in tests),'total':len(tests),'visualReview':'pending','scope':'Original analytic PNG authoring, width-only comparison. Baseline intentionally reproduced from prior session, not claimed new reference footage. No collision/range change or runtime equivalence.'}
    (D/'experiment.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(json.dumps({k:result[k] for k in ['passed','total','executionSeconds','metrics']},indent=2));assert all(x['passed'] for x in tests)
if __name__=='__main__':main()
