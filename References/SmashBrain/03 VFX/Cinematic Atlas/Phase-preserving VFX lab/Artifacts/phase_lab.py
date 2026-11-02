"""A one-cell capture-time revision, not a Roblox playback implementation."""
from pathlib import Path
import copy, datetime, hashlib, json, math, sys, time
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import directional_renderer as R

ROOT=Path(__file__).resolve().parent
SPEC=copy.deepcopy(R.SPEC)
N=16; DURATION=1.2; STEP=DURATION/N
UNIFORM=[i*STEP for i in range(N)]
FONT=ImageFont.truetype('C:/Windows/Fonts/consola.ttf',13)

def accent(t):
    a=np.asarray(t,dtype=float)-SPEC['contactAccentOnset']
    return np.where((a>=0)&(a<SPEC['contactAccentLife']),R.smooth(a/SPEC['contactAccentRise'])*np.maximum(0.,1-a/SPEC['contactAccentLife'])**1.2,0.)

def selected_index(t,times,source_clock=False):
    if t<0 or t>=DURATION:return None
    if source_clock:return max(0,int(np.searchsorted(times,t,side='right')-1))
    return min(N-1,int(math.floor((t+1e-12)/STEP)))

def hold_alpha(t,times,source_clock=False):
    i=selected_index(t,times,source_clock)
    return 0. if i is None else float(accent(times[i]))

def draw_cell(sheet,pixels,x,y,label,light=False):
    sheet.paste(R.preview(pixels,light),(x,y));ImageDraw.Draw(sheet).text((x+4,y+245),label,font=FONT,fill=(225,235,245))

def run():
    begin=datetime.datetime.now(datetime.timezone.utc).isoformat();tic=time.monotonic()
    search=np.linspace(.45,.65,20001);peak_i=int(np.argmax(accent(search)));peak_t=float(search[peak_i]);peak_a=float(accent(search[peak_i]))
    phase=list(UNIFORM);phase[7]=peak_t;schedules={'uniform':UNIFORM,'phase':phase}
    shared={'effectParameters':SPEC,'durationSeconds':DURATION,'cellCount':N,'layout':[4,4],'payloadPixels':[240,240],'cellPixels':[256,256],'paddingPixels':8,'order':'row-major left-to-right, top-to-bottom','storage':'straight RGBA PNG','defaultDiagnosticPlayback':'equal dwell, source sample-and-hold; not an engine emulator'}
    (ROOT/'shared-spec.json').write_text(json.dumps(shared,indent=2),encoding='utf-8')
    arrays={};records=[]
    for name,times in schedules.items():
        (ROOT/name).mkdir(exist_ok=True);arr=[];atlas=Image.new('RGBA',(1024,1024),(0,0,0,0))
        for i,t in enumerate(times):
            a=R.rgba(t,SPEC);arr.append(a);p=ROOT/name/f'{i:03d}.png';Image.fromarray(a).save(p);atlas.paste(Image.fromarray(a),((i%4)*256+8,(i//4)*256+8))
            records.append({'schedule':name,'index':i,'sourceSeconds':t,'equalDwellStartSeconds':i*STEP,'sourceToDisplayOffsetSeconds':i*STEP-t,'accentEnvelope':float(accent(t)),'file':p.relative_to(ROOT).as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
        arrays[name]=arr;atlas.save(ROOT/f'atlas-{name}.png')
        (ROOT/f'schedule-{name}.json').write_text(json.dumps({'name':name,'sourceTimes':times,'equalDwellSeconds':STEP,'runtimeSeconds':DURATION,'note':'Source capture times are external metadata, not embedded per-cell PNG playback durations.'},indent=2),encoding='utf-8')
    selected=[5,6,7,8,9]
    sheet=Image.new('RGB',(1200,1088),(6,12,20))
    for row,(name,light) in enumerate([('uniform',False),('phase',False),('uniform',True),('phase',True)]):
        for col,i in enumerate(selected):draw_cell(sheet,arrays[name][i],col*240,row*272,f'{name} #{i} src {schedules[name][i]:.5f}',light)
    sheet.save(ROOT/'capture-comparison.png')
    times=[.45,peak_t,.49,.525,.55,.60];cmp=Image.new('RGB',(1440,1088),(6,12,20));timeline=[]
    for row,policy in enumerate(['analytic','uniform equal','phase equal','phase source']):
        for col,t in enumerate(times):
            if policy=='analytic':a=R.rgba(t,SPEC);idx=None;source=t
            else:
                name='uniform' if policy.startswith('uniform') else 'phase';idx=selected_index(t,schedules[name],policy=='phase source');a=arrays[name][idx];source=schedules[name][idx]
            draw_cell(cmp,a,col*240,row*272,f'{policy} t {t:.5f}')
            timeline.append({'policy':policy,'displaySeconds':t,'sourceSeconds':source,'cell':idx,'accentEnvelope':float(accent(source))})
    cmp.save(ROOT/'playback-clock-comparison.png')
    dense=np.arange(0,DURATION,.0001);policies={'analytic':accent(dense),'uniformEqual':np.array([hold_alpha(t,UNIFORM) for t in dense]),'phaseEqual':np.array([hold_alpha(t,phase) for t in dense]),'phaseSource':np.array([hold_alpha(t,phase,True) for t in dense])}
    metrics={}
    for name,a in policies.items():
        salient=dense[a>=.8];metrics[name]={'maxAccentEnvelope':float(a.max()),'firstAtLeastPoint8Seconds':float(salient[0]) if len(salient) else None,'durationAtLeastPoint8Seconds':float(len(salient)*.0001),'integratedEnvelopeSeconds':float(a.sum()*.0001)}
    checks=[]
    def test(n,p,d=None):checks.append({'name':n,'passed':bool(p),'details':d})
    diff=[i for i in range(N) if UNIFORM[i]!=phase[i]]
    test('only capture timestamp seven changed',diff==[7],diff)
    test('all image generation parameters are shared',SPEC==R.SPEC)
    test('both source schedules strictly increase',all(all(a<b for a,b in zip(s,s[1:])) for s in schedules.values()))
    test('both schedules contain sixteen frames within duration',all(len(s)==16 and min(s)>=0 and max(s)<DURATION for s in schedules.values()))
    test('unchanged fifteen captures are byte-identical RGBA',all(np.array_equal(arrays['uniform'][i],arrays['phase'][i]) for i in range(N) if i!=7))
    test('selected peak image differs',not np.array_equal(arrays['uniform'][7],arrays['phase'][7]))
    test('uniform schedule misses high accent threshold',metrics['uniformEqual']['maxAccentEnvelope']<.8)
    test('phase capture preserves high accent threshold',metrics['phaseEqual']['maxAccentEnvelope']>=.8)
    test('equal playback places selected peak sixty milliseconds late',.05<(7*STEP-peak_t)<.07,7*STEP-peak_t)
    test('source-clock peak is held longer than analytic high interval',metrics['phaseSource']['durationAtLeastPoint8Seconds']>metrics['analytic']['durationAtLeastPoint8Seconds'])
    test('cell seven linear envelope crossfade cannot exceed uniform sampled maximum',max((1-w)*float(accent(UNIFORM[6]))+w*float(accent(UNIFORM[7])) for w in np.linspace(0,1,101))<=max(float(accent(t)) for t in UNIFORM))
    test('blank at and after cleanup',all(not R.rgba(t,SPEC)[:,:,3].any() for t in [1.05,1.2,2]))
    test('same seed reproduces selected peak image',np.array_equal(arrays['phase'][7],R.rgba(peak_t,SPEC)))
    test('zero alpha outside every native border',all(not np.concatenate([a[0,:,3],a[-1,:,3],a[:,0,3],a[:,-1,3]]).any() for seq in arrays.values() for a in seq))
    test('decoded zero-alpha pixels have zero RGB',all(not a[a[:,:,3]==0,:3].any() for seq in arrays.values() for a in seq))
    test('sample-and-hold becomes blank outside display lifetime',all(selected_index(t,phase) is None for t in [-.1,1.2,2]))
    report={'startedUtc':begin,'endedUtc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'elapsedSeconds':time.monotonic()-tic,'peakSearch':{'times':20001,'stepSeconds':.00001,'peakSeconds':peak_t,'peakEnvelope':peak_a,'scope':'grid maximum, not a symbolic proof of continuous maximum'},'change':{'index':7,'uniformSourceSeconds':UNIFORM[7],'phaseSourceSeconds':phase[7],'fixedEqualDwellSeconds':STEP},'metrics':metrics,'metricGridStepSeconds':.0001,'timeline':timeline,'frames':records,'tests':checks,'passed':sum(x['passed'] for x in checks),'total':len(checks),'runtime':'UNTESTED Roblox; sample-and-hold policies are original diagnostic models','software':{'Python':sys.version,'NumPy':np.__version__,'Pillow':__import__('PIL').__version__},'visualReview':'pending'}
    (ROOT/'experiment.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
    print(json.dumps({k:report[k] for k in ['peakSearch','change','metrics','passed','total','elapsedSeconds']},indent=2));assert report['passed']==report['total']
if __name__=='__main__':run()
