from pathlib import Path
import copy,json,hashlib,datetime
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from pulse_lab import SPEC,rgba,state,composite,srgb_to_linear
ROOT=Path(__file__).resolve().parent
base=json.loads((ROOT/'pulse-manifest.json').read_text());v2=copy.deepcopy(base);v2['rimColorSrgb']=[.06,.60,.25]
folder=ROOT/'frames-v2';folder.mkdir(exist_ok=True)
atlas=Image.new('RGBA',(1024,1024),(0,0,0,0));font=ImageFont.truetype('C:/Windows/Fonts/consola.ttf',13)
checks=[];rows=[]
for i,t in enumerate(base['frameTimesSeconds']):
    old=np.array(Image.open(ROOT/'frames'/f'{i:03d}.png').convert('RGBA'));new=rgba(t,v2)
    path=folder/f'{i:03d}.png';Image.fromarray(new,'RGBA').save(path);atlas.paste(Image.fromarray(new,'RGBA'),((i%4)*256+8,(i//4)*256+8))
    checks.append({'frame':i,'alphaIdentical':bool(np.array_equal(old[:,:,3],new[:,:,3])),'numericStateIdentical':state(t,base)==state(t,v2)})
    rows.append({'index':i,'timeSeconds':t,'path':path.relative_to(ROOT).as_posix(),'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
atlas.save(ROOT/'pulse-atlas-v2.png')
sheet=Image.new('RGB',(960,1088),(8,12,20));draw=ImageDraw.Draw(sheet)
for row,(version,bg) in enumerate([('v1',[.035,.055,.085]),('v2',[.035,.055,.085]),('v1',[.87,.89,.91]),('v2',[.87,.89,.91])]):
    for col,i in enumerate([2,4,7,10]):
        folder=ROOT/('frames' if version=='v1' else 'frames-v2');pixels=np.array(Image.open(folder/f'{i:03d}.png').convert('RGBA'))
        sheet.paste(composite(pixels,bg),(col*240,row*272));draw.text((col*240+5,row*272+245),f'{version} {"dark" if row<2 else "light"} {base["frameTimesSeconds"][i]:.4f}s',fill=(225,235,245),font=font)
sheet.save(ROOT/'color-v1-v2-dark-light.png')
original=json.loads((ROOT/'validation-v1.json').read_text())
report={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'changedParameter':'rimColorSrgb','before':base['rimColorSrgb'],'after':v2['rimColorSrgb'],
        'preserved':['alpha at every exported pixel','numeric trajectories and timing','spark color','seed','all shape widths','atlas layout and padding','native authored resolution'],
        'checks':checks,'passed':all(c['alphaIdentical'] and c['numericStateIdentical'] for c in checks),
        'v1FrameHashesPreserved':all(hashlib.sha256((ROOT/r['path']).read_bytes()).hexdigest()==r['sha256'] for r in original['frames']),
        'frames':rows,'visualOutcome':'pending direct sheet inspection','blendingScope':'linear-light normal source-over on chosen static backgrounds; no Roblox LightEmission or device shader test'}
(ROOT/'color-revision-results.json').write_text(json.dumps(report,indent=2),encoding='utf-8');(ROOT/'pulse-manifest-v2.json').write_text(json.dumps(v2,indent=2),encoding='utf-8')
print(json.dumps({'checksPass':report['passed'],'v1Preserved':report['v1FrameHashesPreserved']},indent=2))
