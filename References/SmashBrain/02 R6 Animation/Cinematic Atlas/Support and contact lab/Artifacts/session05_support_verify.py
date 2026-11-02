from pathlib import Path
import bpy,json,math,hashlib
from mathutils import Vector
O=Path(__file__).parent/'session05-support';data=json.loads((O/'experiment.json').read_text());results=[]
for variant in ['planted','following']:
 bpy.ops.wm.open_mainfile(filepath=str(O/(variant+'.blend')));s=bpy.context.scene;rig=bpy.data.objects['Original support rig'];maxdelta=0;maxsole=0;maxproxy=0;subproxy=0;maxlen=0
 for f in range(72,0,-1):
  s.frame_set(f);bpy.context.view_layer.update();ev=rig.evaluated_get(bpy.context.evaluated_depsgraph_get());ref=data['states'][variant][f-1]
  for n,r in ref['bones'].items():
   pb=ev.pose.bones[n];a=ev.matrix_world@pb.head;b=ev.matrix_world@pb.tail;maxdelta=max(maxdelta,(a-Vector(r['head'])).length,(b-Vector(r['tail'])).length);maxlen=max(maxlen,abs((b-a).length-(.55 if n.startswith('arm') else .6)))
   proxy=bpy.data.objects[n+' render proxy'];half=(.55 if n.startswith('arm') else .6)/2
   pa=proxy.matrix_world@Vector((0,0,-half));pbp=proxy.matrix_world@Vector((0,0,half));maxproxy=max(maxproxy,(pa-a).length,(pbp-b).length)
  for n in ['rear foot','front foot']:
   foot=bpy.data.objects[n];minz=min((foot.matrix_world@Vector(c)).z for c in foot.bound_box);maxsole=max(maxsole,abs(minz))
 for f in [18.25,24.5,29.75,36.5,47.25]:
  s.frame_set(int(f),subframe=f-int(f));bpy.context.view_layer.update();ev=rig.evaluated_get(bpy.context.evaluated_depsgraph_get())
  for n in ['rear_upper','rear_lower','front_upper','front_lower','arm_upper','arm_lower']:
   pb=ev.pose.bones[n];a=ev.matrix_world@pb.head;b=ev.matrix_world@pb.tail;proxy=bpy.data.objects[n+' render proxy'];half=(.55 if n.startswith('arm') else .6)/2
   subproxy=max(subproxy,(proxy.matrix_world@Vector((0,0,-half))-a).length,(proxy.matrix_world@Vector((0,0,half))-b).length)
 results.append({'variant':variant,'reverseOrderSavedSceneMaxBonePointDelta':maxdelta,'allIntegerFrameMaxSoleFloorDistance':maxsole,'allIntegerFrameProxyEndpointError':maxproxy,'fiveSubframeProxyEndpointError':subproxy,'maximumBoneLengthError':maxlen})
 # Unreachable target is deliberately introduced only in memory; no save.
 s.frame_set(30);target=bpy.data.objects['arm target'];target.animation_data_clear();target.location=(3.5,-.27,1.56);bpy.context.view_layer.update();ev=rig.evaluated_get(bpy.context.evaluated_depsgraph_get());root=ev.matrix_world@ev.pose.bones['arm_upper'].head;tip=ev.matrix_world@ev.pose.bones['arm_lower'].tail
 results[-1]['unreachableControl']={'requestedDistance':(target.location-root).length,'actualTipDistance':(tip-root).length,'remainingTargetError':(tip-target.location).length,'boneLengths':[(ev.pose.bones[n].tail-ev.pose.bones[n].head).length for n in ['arm_upper','arm_lower']]}
checks=[]
for row in results:
 checks += [{'name':row['variant']+' fresh reverse evaluation agrees at integer frames','pass':row['reverseOrderSavedSceneMaxBonePointDelta']<.002},{'name':row['variant']+' soles at floor on all 72 integer frames','pass':row['allIntegerFrameMaxSoleFloorDistance']<.002},{'name':row['variant']+' baked proxy matches chain at all 72 integer frames','pass':row['allIntegerFrameProxyEndpointError']<.002},{'name':row['variant']+' unreachable control does not stretch','pass':all(abs(x-.55)<1e-5 for x in row['unreachableControl']['boneLengths']) and row['unreachableControl']['remainingTargetError']>2}]
# Render saved planted scene, not the deliberately altered in-memory control.
bpy.ops.wm.open_mainfile(filepath=str(O/'planted.blend'));s=bpy.context.scene;p=O/'timeline';p.mkdir(exist_ok=True)
for f in range(1,73):
 s.frame_set(f);s.render.filepath=str(p/f'{f:03d}.png');bpy.ops.render.render(write_still=True)
report={'results':results,'checks':checks,'freshProcess':True,'integerFramesPerVariant':72,'subframeProbesPerVariant':5,'timelineRenders':72,'limits':'Subframe proxies are linearly interpolated baked transforms; discrepancy is measured, not assumed zero. Reach-limit control is numerical and unsaved; no collision or dynamics simulation.'}
(O/'verification.json').write_text(json.dumps(report,indent=2),encoding='utf-8');print('VERIFY',json.dumps(report));assert all(x['pass'] for x in checks)
