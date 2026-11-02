from pathlib import Path
import bpy,json,math
from mathutils import Vector
O=Path(__file__).parent;D=O/'session06-bake';rows=[];N=['rear_upper','rear_lower','front_upper','front_lower','arm_upper','arm_lower']
for v in ['planted','following']:
 for step,t in [(.125,21.3125),(.25,21.406)]:
  bpy.ops.wm.open_mainfile(filepath=str(O/'session05-support'/(v+'.blend')))
  s=bpy.context.scene;s.frame_set(math.floor(t),subframe=t-math.floor(t));bpy.context.view_layer.update();rig=bpy.data.objects['Original support rig'];ev=rig.evaluated_get(bpy.context.evaluated_depsgraph_get())
  ref={n:[ev.matrix_world@ev.pose.bones[n].head,ev.matrix_world@ev.pose.bones[n].tail] for n in N}
  for mode in ['raw','compatible']:
   p=D if mode=='raw' else D/'compatible-euler';bpy.ops.wm.open_mainfile(filepath=str(p/f'{v}-step-{str(step).replace(".","p")}.blend'));bpy.context.scene.frame_set(math.floor(t),subframe=t-math.floor(t));bpy.context.view_layer.update();e=0
   for n in N:
    o=bpy.data.objects[n+' render proxy'];h=(.55 if n.startswith('arm') else .6)/2
    for actual,expected in zip([o.matrix_world@Vector((0,0,-h)),o.matrix_world@Vector((0,0,h))],ref[n]):e=max(e,(actual-expected).length)
   rows.append({'variant':v,'step':step,'frame':t,'mode':mode,'maxError':e})
checks=[{'name':'raw discontinuities reproduced at targeted times','pass':all(r['maxError']>.3 for r in rows if r['mode']=='raw')},{'name':'compatible bakes remain below 0.002 at targeted times','pass':all(r['maxError']<.002 for r in rows if r['mode']=='compatible')}]
(D/'targeted-verification.json').write_text(json.dumps({'results':rows,'checks':checks,'scope':'Fresh-process known-failure-time checks, additional to random sampling. No new source frames or media downloads.'},indent=2),encoding='utf-8');print(json.dumps(rows));assert all(c['pass'] for c in checks)
