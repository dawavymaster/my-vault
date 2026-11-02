from pathlib import Path
import bpy,json,math,hashlib
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
BASE=Path(__file__).parent;OUT=BASE/'session07-intent';prefix=(BASE/'session07_intent_lab.py').read_text().split('states={};renders=[];')[0]
rows=[]
def ends(o):return [o.matrix_world@Vector((0,0,z)) for z in (-.5,.5)]
def measure():
 bpy.context.view_layer.update();a,b=ends(bpy.data.objects['reach_upper'])[1],ends(bpy.data.objects['reach_lower'])[0]
 pa=world_to_camera_view(bpy.context.scene,bpy.context.scene.camera,a);pb=world_to_camera_view(bpy.context.scene,bpy.context.scene.camera,b)
 return {'joinGap':(a-b).length,'projectedEndpointSeparationPixels':math.hypot((pa.x-pb.x)*640,(pa.y-pb.y)*360)}
for label,f in [('A',80.5),('B',14.5),('C',21.5)]:
 for kind in ['direct','saved']:
  if kind=='direct':
   exec(prefix);s.frame_set(math.floor(f),subframe=f%1);pose(f,label)
  else:bpy.ops.wm.open_mainfile(filepath=str(OUT/(label+'.blend')));s=bpy.context.scene;s.frame_set(math.floor(f),subframe=f%1)
  metric=measure();p=OUT/f'{label}-{f}-{kind}.png';s.render.filepath=str(p);bpy.ops.render.render(write_still=True)
  rows.append({'label':label,'frame':f,'mode':kind,**metric,'file':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
checks=[{'name':'same-time direct joins within1e-5','passed':all(r['joinGap']<1e-5 for r in rows if r['mode']=='direct')},{'name':'same-time saved gaps reproduce above0.008','passed':all(r['joinGap']>.008 for r in rows if r['mode']=='saved')}]
(OUT/'targeted.json').write_text(json.dumps({'rows':rows,'checks':checks,'limits':'Finite three known times. Projected endpoint distance is not a rendered-pixel difference or perceptual threshold. No files re-saved.'},indent=2));print(json.dumps(rows));assert all(c['passed'] for c in checks)
