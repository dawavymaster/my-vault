"""Reopen exported bytes and reject controlled corruptions; no engine inference."""
from pathlib import Path
import copy,datetime,hashlib,json,math
import numpy as np
from PIL import Image
import directional_renderer as R

ROOT=Path(__file__).resolve().parent
report=json.loads((ROOT/'experiment.json').read_text())
shared=json.loads((ROOT/'shared-spec.json').read_text())
checks=[]
def check(name,passed,evidence=None):checks.append({'name':name,'passed':bool(passed),'evidence':evidence})

def validate_schedule(s):
    times=s['sourceTimes']
    if len(times)!=16 or not all(type(x) in (int,float) and math.isfinite(x) and 0<=x<1.2 for x in times):return False
    if not all(a<b for a,b in zip(times,times[1:])):return False
    return s['equalDwellSeconds']==.075 and s['runtimeSeconds']==1.2

def validate_atlas(pixels,expected):
    if pixels.shape!=(1024,1024,4) or pixels.dtype!=np.uint8:return False
    for i,want in enumerate(expected):
        y=(i//4)*256;x=(i%4)*256;cell=pixels[y:y+256,x:x+256]
        if not np.array_equal(cell[8:248,8:248],want):return False
        border=cell.copy();border[8:248,8:248]=0
        if border.any():return False
    return True

arrays={};atlases={};schedules={}
for name in ['uniform','phase']:
    s=json.loads((ROOT/f'schedule-{name}.json').read_text());schedules[name]=s
    frames=[np.array(Image.open(ROOT/name/f'{i:03d}.png')) for i in range(16)];arrays[name]=frames
    a=np.array(Image.open(ROOT/f'atlas-{name}.png'));atlases[name]=a
    check(f'{name} stored schedule finite strictly ordered and declared clock valid',validate_schedule(s))
    check(f'{name} saved RGBA frames native and atlas cells exact with transparent gutters',all(x.shape==(240,240,4) for x in frames) and validate_atlas(a,frames))

check('all32 saved PNG raw-byte hashes match',all(hashlib.sha256((ROOT/f['file']).read_bytes()).hexdigest()==f['sha256'] for f in report['frames']))
matched=[]
for name in ['uniform','phase']:
    for i,t in enumerate(schedules[name]['sourceTimes']):
        matched.append(np.array_equal(R.rgba(t,shared['effectParameters']),arrays[name][i]))
check('fresh audit process reproduces32 decoded RGBA frames',all(matched),{'matched':sum(matched),'total':len(matched)})
check('exactly15 paired native images unchanged',sum(np.array_equal(a,b) for a,b in zip(arrays['uniform'],arrays['phase']))==15)
damaged=atlases['phase'].copy();damaged[0:256,0:256],damaged[256:512,768:1024]=damaged[256:512,768:1024].copy(),damaged[0:256,0:256].copy()
check('reject swapped blank and peak atlas cells',not validate_atlas(damaged,arrays['phase']))
damaged=atlases['phase'].copy();damaged[1,1]=[255,255,255,255]
check('reject contaminated gutter',not validate_atlas(damaged,arrays['phase']))
check('reject truncated atlas',not validate_atlas(atlases['phase'][:-1],arrays['phase']))
bad=copy.deepcopy(schedules['phase']);bad['sourceTimes'][7]=bad['sourceTimes'][6]
check('reject duplicated source timestamp',not validate_schedule(bad))
bad=copy.deepcopy(schedules['phase']);bad['sourceTimes'][7]=float('nan')
check('reject nonfinite source timestamp',not validate_schedule(bad))
result={'checkedUtc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'checks':checks,'passed':sum(x['passed'] for x in checks),'total':len(checks),'scope':'Independent saved-export reader and fresh-process regeneration. Synthetic corruptions existed in memory only. Checks do not emulate GPU filtering, Roblox frame traversal or network clocks.'}
(ROOT/'independent-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2));assert result['passed']==result['total']
