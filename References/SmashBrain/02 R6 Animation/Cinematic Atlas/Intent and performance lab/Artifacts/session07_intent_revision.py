"""One-channel A revision: repeated hesitation reach value .52 -> .34."""
from pathlib import Path
import copy,json,hashlib
BASE=Path(__file__).parent
exec((BASE/'session07_intent_lab.py').read_text().split('states={};renders=[];')[0])
original=json.loads((OUT/'experiment.json').read_text())
specs['A2']=copy.deepcopy(specs['A']);specs['A2']['reach']=[(f,.34 if f in (42,52) else v) for f,v in specs['A2']['reach']]
rows=[]
for f in range(1,97):
 s.frame_set(f);rows.append(pose(f,'A2',True))
for o in moving:
 if o.animation_data and o.animation_data.action:
  for fc in o.animation_data.action.fcurves:
   for k in fc.keyframe_points:k.interpolation='LINEAR'
s.frame_set(1);p=OUT/'A2.blend';bpy.ops.wm.save_as_mainfile(filepath=str(p));sceneHash=hashlib.sha256(p.read_bytes()).hexdigest()
renders=[]
for f in [28,32,36,42,46,52,58,64]:
 s.frame_set(f);p=OUT/f'A2-{f:03}.png';s.render.filepath=str(p);bpy.ops.render.render(write_still=True);renders.append({'frame':f,'file':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
sameOtherChannels=all({k:v for k,v in a['state'].items() if k!='reach'}=={k:v for k,v in b['state'].items() if k!='reach'} for a,b in zip(original['states']['A'],rows))
checks=[{'name':'all other authored performance channels unchanged','passed':sameOtherChannels},{'name':'identical intended contact interval','passed':all(abs(rows[f-1]['frontSurfaceGap'])<1e-6 for f in range(64,71))},{'name':'revised hesitation withdraws farther at42','passed':rows[41]['hand'][0]<original['states']['A'][41]['hand'][0]-.10,'difference':original['states']['A'][41]['hand'][0]-rows[41]['hand'][0]}]
(OUT/'revision.json').write_text(json.dumps({'changed':'Repeated reach curve hesitation level .52 -> .34 at frames42 and52; other input channels identical. Elbow follows the analytical solve.','spec':specs['A2'],'scene':'A2.blend','sha256':sceneHash,'states':rows,'renders':renders,'checks':checks,'visualReview':'pending'},indent=2));print(json.dumps(checks));assert all(c['passed'] for c in checks)
