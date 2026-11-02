"""Saved-image verification in a fresh process; originals are never rewritten."""
from pathlib import Path
import json,hashlib,datetime
import numpy as np
from PIL import Image
import directional_lab as lab
ROOT=Path(__file__).resolve().parent
def audit(atlas,frames):
    if atlas.shape!=(1024,1024,4):return ['atlas dimensions/channels']
    if len(frames)!=16:return ['frame count']
    issues=[]
    for i,p in enumerate(frames):
        row,col=divmod(i,4);cell=atlas[row*256:(row+1)*256,col*256:(col+1)*256]
        if p.shape!=(240,240,4):issues.append(f'frame {i} dimensions');continue
        if not np.array_equal(cell[8:248,8:248],p):issues.append(f'frame {i} order/payload')
        mask=np.ones((256,256),bool);mask[8:248,8:248]=False
        if cell[:,:,3][mask].any():issues.append(f'frame {i} gutter alpha')
    return issues
tests=[];repeat=[]
for variant in ['aligned','delayed']:
    spec=json.loads((ROOT/f'spec-{variant}.json').read_text(encoding='utf-8'))
    paths=sorted((ROOT/variant).glob('*.png'));frames=[np.array(Image.open(p).convert('RGBA')) for p in paths]
    atlas=np.array(Image.open(ROOT/f'atlas-{variant}.png').convert('RGBA'))
    errors=audit(atlas,frames);tests.append({'name':variant+' original atlas','passed':not errors,'errors':errors})
    corrupted=atlas.copy();a=corrupted[0:256,512:768].copy();corrupted[0:256,512:768]=corrupted[256:512,512:768];corrupted[256:512,512:768]=a
    errors=audit(corrupted,frames);tests.append({'name':variant+' wrong frame order rejected','passed':any('order' in e for e in errors),'errors':errors})
    corrupted=atlas.copy();corrupted[1,1,3]=255;errors=audit(corrupted,frames)
    tests.append({'name':variant+' gutter contamination rejected','passed':any('gutter' in e for e in errors),'errors':errors})
    errors=audit(atlas[:1000],frames);tests.append({'name':variant+' truncated atlas rejected','passed':bool(errors),'errors':errors})
    for i,(t,old,p) in enumerate(zip(spec['sampleTimes'],frames,paths)):
        original_hash=hashlib.sha256(p.read_bytes()).hexdigest()
        fresh=lab.rgba(t,spec)
        repeat.append({'variant':variant,'frame':i,'identicalDecodedRgba':bool(np.array_equal(old,fresh)),
                       'sourceFileUnchanged':hashlib.sha256(p.read_bytes()).hexdigest()==original_hash})
report={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'tests':tests,'passed':sum(t['passed'] for t in tests),'total':len(tests),
        'freshProcessFrames':repeat,'allFreshProcessFramesMatch':all(r['identicalDecodedRgba'] and r['sourceFileUnchanged'] for r in repeat),
        'scope':'Same installed machine, independent saved-image layout checks and fresh Python process. No GPU mip, Roblox playback, contact physics or runtime sync test.'}
(ROOT/'independent-audit.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
assert report['passed']==report['total'] and report['allFreshProcessFramesMatch']
print(json.dumps({'exportChecks':f"{report['passed']}/{report['total']}",'freshProcessFrames':len(repeat),'allMatch':report['allFreshProcessFramesMatch']},indent=2))
