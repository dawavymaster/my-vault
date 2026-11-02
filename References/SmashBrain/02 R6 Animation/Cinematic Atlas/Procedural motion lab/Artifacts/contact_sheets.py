"""Assemble diagnostic contact sheets from original rendered frames, then audit pixels."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageChops
import json, hashlib, datetime
ROOT=Path(__file__).resolve().parent
font=ImageFont.truetype('C:/Windows/Fonts/consola.ttf',14)
variants=['linear','ease-in-out','snap-release']
for variant in variants:
    sheet=Image.new('RGB',(1920,1320),(12,18,25));draw=ImageDraw.Draw(sheet)
    frames=[]
    for i,path in enumerate(sorted((ROOT/'frames'/variant).glob('*.png'))):
        frame=Image.open(path).convert('RGB');x=(i%4)*480;y=(i//4)*330
        sheet.paste(frame,(x,y));draw.text((x+9,y+306),f'{variant} | {i/12:.3f}s | frame {i:02}',font=font,fill=(220,230,235))
        frames.append(frame)
    sheet.save(ROOT/(variant+'-contact.png'))
    # Preview only: GIF rounds timing to its centisecond resolution.
    frames[0].save(ROOT/(variant+'-preview.gif'),save_all=True,append_images=frames[1:],duration=80,loop=0)
ids=[0,3,6,9,12,15]
compare=Image.new('RGB',(2880,990),(12,18,25));draw=ImageDraw.Draw(compare)
for row,variant in enumerate(variants):
    for column,i in enumerate(ids):
        frame=Image.open(ROOT/'frames'/variant/f'{i:03d}.png').convert('RGB')
        compare.paste(frame,(column*480,row*330));draw.text((column*480+9,row*330+306),f'{variant} {i/12:.3f}s',font=font,fill=(220,230,235))
compare.save(ROOT/'timing-comparison.png')

checks=[]
def check(name,passed,details):checks.append({'name':name,'passed':bool(passed),'details':details})
for variant in variants:
    paths=sorted((ROOT/'frames'/variant).glob('*.png'))
    check(variant+' frame inventory',len(paths)==16 and all(Image.open(p).size==(480,300) for p in paths),{'frames':len(paths)})
    start=Image.open(paths[0]).convert('RGB');end=Image.open(paths[-1]).convert('RGB')
    check(variant+' ending equals empty initial render',ImageChops.difference(start,end).getbbox() is None,{'comparison':'decoded RGB pixels, not file hash'})
    peak=Image.open(paths[6]).convert('RGB')
    check(variant+' contains visible effect at0.5seconds',ImageChops.difference(start,peak).getbbox() is not None,{})
render=json.loads((ROOT/'render-results.json').read_text())
reopen=json.loads((ROOT/'reopen-probe.json').read_text())
expected=next(r for r in render['renders'] if r['variant']=='ease-in-out' and r['index']==6)
check('fresh process numeric state matches',expected['numericStateHash']==reopen['numericStateHash'],{'hash':reopen['numericStateHash']})
old=Image.open(ROOT/expected['path']).convert('RGB');new=Image.open(ROOT/'reopened-ease-in-out-006.png').convert('RGB')
diff=ImageChops.difference(old,new)
check('fresh process same-version same-device representative image matches',diff.getbbox() is None,{'maxChannelDifference':max(high for low,high in diff.getextrema()),'notClaimed':'cross-device or arbitrary version pixel identity'})
report={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'checks':checks,'passed':sum(c['passed'] for c in checks),'total':len(checks),'gifScope':'80ms frame preview; exact sample times are in PNG labels and manifest, not GIF playback'}
(ROOT/'image-validation.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps(report,indent=2))
