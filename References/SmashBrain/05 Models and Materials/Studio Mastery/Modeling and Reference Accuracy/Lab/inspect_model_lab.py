from pathlib import Path
import numpy as np,json,hashlib
from PIL import Image,ImageDraw
R=Path('C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/05 Models and Materials/Studio Mastery/Modeling and Reference Accuracy/Lab')
sheet=Image.new('RGB',(900,640),'#181b20');d=ImageDraw.Draw(sheet);rows=[]
for y,variant in enumerate(['reference','shallow_candidate']):
 for x,name in enumerate(['Front','Side','ThreeQuarter']):
  p=R/variant/(name+'_0000.png');im=Image.open(p).convert('RGBA');im.thumbnail((300,280));sheet.paste(im,(x*300,y*320+30),im);d.text((x*300+5,y*320+5),variant+' / '+name,fill='white')
for name in ['Front','Side','ThreeQuarter']:
 a=np.asarray(Image.open(R/'reference'/(name+'_0000.png')).convert('RGBA'))[:,:,3]>127;b=np.asarray(Image.open(R/'shallow_candidate'/(name+'_0000.png')).convert('RGBA'))[:,:,3]>127
 inter=int((a&b).sum());union=int((a|b).sum());rows.append(dict(view=name,reference_pixels=int(a.sum()),candidate_pixels=int(b.sum()),intersection=inter,union=union,iou=inter/union))
sheet.save(R/'comparison-sheet.jpg',quality=94)
tests=[dict(name='front masks identical despite depth error',passed=rows[0]['iou']==1),dict(name='side shows major difference',passed=rows[1]['iou']<.7),dict(name='three-quarter detects difference',passed=rows[2]['iou']<.95)]
(R/'results.json').write_text(json.dumps(dict(results=rows,tests=tests,passed=all(t['passed'] for t in tests),visual_review='pending',interpretation='Synthetic counterexample only; IoU is not an artistic acceptance score.'),indent=2),encoding='utf-8')
print(json.dumps({'results':rows,'tests':tests}))
