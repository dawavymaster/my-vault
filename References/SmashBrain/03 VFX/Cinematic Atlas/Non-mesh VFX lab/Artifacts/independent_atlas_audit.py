"""Inspect saved PNGs independently of construction and test corrupt examples."""
from pathlib import Path
import json,datetime
import numpy as np
from PIL import Image
ROOT=Path(__file__).resolve().parent
def audit(atlas,frames):
    issues=[]
    if atlas.shape!=(1024,1024,4):return ['atlas dimensions or channels invalid']
    for i,payload in enumerate(frames):
        row,col=divmod(i,4);cell=atlas[row*256:(row+1)*256,col*256:(col+1)*256]
        if payload.shape!=(240,240,4):issues.append(f'frame{i} dimensions invalid');continue
        if not np.array_equal(cell[8:248,8:248],payload):issues.append(f'frame{i} payload/order mismatch')
        mask=np.ones((256,256),bool);mask[8:248,8:248]=False
        if cell[:,:,3][mask].any():issues.append(f'frame{i} alpha gutter contamination')
    return issues
tests=[]
for version,folder in [('v1','frames'),('v2','frames-v2')]:
    atlas=np.array(Image.open(ROOT/f'pulse-atlas-{version}.png').convert('RGBA'))
    frames=[np.array(Image.open(p).convert('RGBA')) for p in sorted((ROOT/folder).glob('*.png'))]
    errors=audit(atlas,frames);tests.append({'name':version+' saved payload and gutter audit','passed':len(frames)==16 and not errors,'errors':errors})
    swapped=atlas.copy();a=swapped[0:256,256:512].copy();swapped[0:256,256:512]=swapped[256:512,0:256];swapped[256:512,0:256]=a
    errors=audit(swapped,frames);tests.append({'name':version+' swapped cells rejected','passed':any('payload/order' in e for e in errors),'errors':errors})
    dirty=atlas.copy();dirty[3,3,3]=255;errors=audit(dirty,frames);tests.append({'name':version+' alpha in gutter rejected','passed':any('gutter' in e for e in errors),'errors':errors})
    errors=audit(atlas[:1000],frames);tests.append({'name':version+' truncated dimensions rejected','passed':bool(errors),'errors':errors})
# A bounded numeric demonstration of why a transparent border does not certify sampling.
# Filtering unassociated RGB and alpha independently differs from premultiplied filtering.
color=np.array([.2,.7,.3]);a0=0.0;a1=.5
naive_rgb=color*.5;alpha=.25;naive_contribution=naive_rgb*alpha
premultiplied_contribution=(color*a1)*.5
tests.append({'name':'straight versus premultiplied filter distinction observed','passed':not np.array_equal(naive_contribution,premultiplied_contribution),
              'details':{'naiveContribution':naive_contribution.tolist(),'premultipliedContribution':premultiplied_contribution.tolist(),'scope':'two-texel numeric example, not measured Roblox sampling'}})
report={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'tests':tests,'passed':sum(t['passed'] for t in tests),'total':len(tests),
        'scope':'saved image layout/alpha checks and deliberate corrupt inputs; no GPU mip or device verification'}
(ROOT/'independent-atlas-audit.json').write_text(json.dumps(report,indent=2),encoding='utf-8');print(json.dumps(report,indent=2))
assert report['passed']==report['total']
