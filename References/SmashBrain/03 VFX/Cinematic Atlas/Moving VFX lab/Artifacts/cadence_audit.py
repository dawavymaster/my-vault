"""Synthetic update clocks and saved-export validation. No engine emission APIs."""
from pathlib import Path
import copy,datetime,hashlib,json,math
import numpy as np
from PIL import Image
import moving_lab as M

ROOT=Path(__file__).resolve().parent
records=json.loads((ROOT/'experiment.json').read_text());checks=[]
def check(n,p,d=None):checks.append({'name':n,'passed':bool(p),'details':d})

def validate(atlas,frames):
    if atlas.shape!=(1024,1024,4):return False
    for i,a in enumerate(frames):
        x=(i%4)*256;y=(i//4)*256;c=atlas[y:y+256,x:x+256]
        if not np.array_equal(c[8:248,8:248],a):return False
        border=c.copy();border[8:248,8:248]=0
        if border.any():return False
    return True

frames={};atlases={};matched=0
for name in ['short','long']:
    spec=json.loads((ROOT/f'spec-{name}.json').read_text());seq=[np.array(Image.open(ROOT/name/f'{i:03d}.png')) for i in range(16)];frames[name]=seq
    atlas=np.array(Image.open(ROOT/f'atlas-{name}.png'));atlases[name]=atlas
    check(name+' atlas contains exact native cells and clean gutters',validate(atlas,seq) and all(a.shape==(240,240,4) for a in seq))
    for a,t in zip(seq,records['sampleTimes']):matched+=int(np.array_equal(a,M.rgba(t,spec)))
check('fresh audit process reproduces32 RGBA frames',matched==32,{'matched':matched,'total':32})
check('32 frame raw-byte hashes match',all(hashlib.sha256((ROOT/r['path']).read_bytes()).hexdigest()==r['sha256'] for r in records['frames']))
broken=atlases['long'].copy();broken[:256,:256],broken[256:512,256:512]=broken[256:512,256:512].copy(),broken[:256,:256].copy();check('reader rejects swapped blank and moving cells',not validate(broken,frames['long']))
broken=atlases['long'].copy();broken[1,1]=[255,255,255,255];check('reader rejects gutter contamination',not validate(broken,frames['long']))
check('reader rejects truncated atlas',not validate(atlases['long'][:-1],frames['long']))

births=M.births();scheduled=[(b['id'],b['birth']) for b in births]
clocks={'24Hz':[i/24 for i in range(25)],'60Hz':[i/60 for i in range(61)],'irregular':[0.,.017,.063,.13,.131,.27,.31,.50,.72,.88,1.]}
results=[]
for name,updates in clocks.items():
    i=0;accepted=[];latencies=[];naive=[]
    for now in updates:
        # Catch up every due birth, preserving its source timestamp and identity.
        while i<len(scheduled) and scheduled[i][1]<=now+1e-12:
            accepted.append(scheduled[i]);latencies.append(max(0.,now-scheduled[i][1]));i+=1
        if M.SPEC['travelStart']<=now<M.SPEC['travelStop']:naive.append(now)
    results.append({'clock':name,'updates':len(updates),'acceptedBirths':len(accepted),'scheduledLedgerMatches':accepted==scheduled,'maximumDispatchLatenessSeconds':max(latencies),'naiveOnePerUpdateBirthCount':len(naive),'naiveBirthTimes':naive})
    check(name+' catches up exact24 birth identities and source times',accepted==scheduled)
check('naive per-update emission changes count with clock',len(set(x['naiveOnePerUpdateBirthCount'] for x in results))>1)
check('catch-up ledger does not claim zero dispatch delay',all(x['maximumDispatchLatenessSeconds']>0 for x in results))
for name in ['short','long']:
    spec=json.loads((ROOT/f'spec-{name}.json').read_text());death=M.births(spec)[-1]['birth']+spec['trailLifetime'];check(name+' exact final death produces no residual pixels',not M.rgba(death,spec)[:,:,3].any(),death)
report={'checkedUtc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'tests':checks,'passed':sum(x['passed'] for x in checks),'total':len(checks),'clocks':results,'scope':'Synthetic CPU scheduling preserves declared birth ledger and historical positions. Dispatch delays are measured. No claim Roblox Emit can backdate particle age; no actual frame-rate, network or GPU test. Corrupted atlas controls are in memory only.'}
(ROOT/'independent-audit.json').write_text(json.dumps(report,indent=2),encoding='utf-8');print(json.dumps(report,indent=2));assert report['passed']==report['total']
