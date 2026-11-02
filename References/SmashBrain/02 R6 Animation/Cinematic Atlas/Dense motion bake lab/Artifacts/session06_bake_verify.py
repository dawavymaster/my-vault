from pathlib import Path
import bpy,json,math,random,hashlib
from mathutils import Vector
O=Path(__file__).parent;D=O/'session06-bake';N=['rear_upper','rear_lower','front_upper','front_lower','arm_upper','arm_lower']
rng=random.Random(6016);times=sorted(rng.uniform(1,72) for _ in range(401))
def settime(t):bpy.context.scene.frame_set(math.floor(t),subframe=t-math.floor(t));bpy.context.view_layer.update()
def bones():
 rig=bpy.data.objects['Original support rig'];r=rig.evaluated_get(bpy.context.evaluated_depsgraph_get())
 return {n:[r.matrix_world@r.pose.bones[n].head,r.matrix_world@r.pose.bones[n].tail] for n in N}
def ends(n):
 o=bpy.data.objects[n+' render proxy'];h=(.55 if n.startswith('arm') else .6)/2
 return [o.matrix_world@Vector((0,0,-h)),o.matrix_world@Vector((0,0,h))]
rows=[];checks=[];controls=[];renderrows=[]
for variant in ['planted','following']:
 bpy.ops.wm.open_mainfile(filepath=str(O/'session05-support'/(variant+'.blend')))
 refs={}
 for t in times:settime(t);refs[t]=bones()
 reverse=0
 for t in reversed(times):
  settime(t)
  for n,pair in bones().items():reverse=max(reverse,*[(a-b).length for a,b in zip(pair,refs[t][n])])
 checks.append({'name':variant+' fresh source random evaluation is order stable','pass':reverse<1e-5,'maxDelta':reverse})
 for mode in ['raw','compatible']:
  folder=D if mode=='raw' else D/'compatible-euler'
  for step in [1,.5,.25,.125]:
   bpy.ops.wm.open_mainfile(filepath=str(folder/f'{variant}-step-{str(step).replace(".","p")}.blend'))
   maximum=0;worst=None
   for t in reversed(times):
    settime(t)
    for n in N:
     for a,b in zip(ends(n),refs[t][n]):
      e=(a-b).length
      if e>maximum:maximum=e;worst={'frame':t,'bone':n}
   rows.append({'variant':variant,'conversion':mode,'stepFrames':step,'randomProbeTimes':401,'maxError':maximum,'worst':worst})
   if mode=='compatible' and step==.125:
    settime(30);o=bpy.data.objects['arm_upper render proxy'];o.animation_data_clear();o.location.x+=.02;bpy.context.view_layer.update();ev=bones()
    residual=max((a-b).length for a,b in zip(ends('arm_upper'),ev['arm_upper']))
    controls.append({'variant':variant,'deliberateXOffset':.02,'detectedEndpointError':residual,'saved':False})
    checks.append({'name':variant+' deliberate transform offset detected','pass':residual>.019,'measured':residual})
 # Render same known failed raw time, corrected and direct source, source at same time.
 t=21.3125
 for mode in ['raw','compatible','source']:
  folder=D if mode=='raw' else D/'compatible-euler'
  file=O/'session05-support'/(variant+'.blend') if mode=='source' else folder/f'{variant}-step-0p125.blend'
  bpy.ops.wm.open_mainfile(filepath=str(file));settime(t)
  if mode=='source':
   for n,(a,b) in bones().items():
    o=bpy.data.objects[n+' render proxy'];o.animation_data_clear();o.location=(a+b)*.5;o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler()
   bpy.context.view_layer.update()
  out=D/f'{variant}-flip-{mode}.png';bpy.context.scene.render.filepath=str(out);bpy.ops.render.render(write_still=True)
  renderrows.append({'variant':variant,'conversion':mode,'frame':t,'path':out.name,'sha256':hashlib.sha256(out.read_bytes()).hexdigest()})
for v in ['planted','following']:
 f=lambda m,s:next(r['maxError'] for r in rows if r['variant']==v and r['conversion']==m and r['stepFrames']==s)
 checks.extend([{'name':v+' random probes reproduce raw dense regression','pass':f('raw',.125)>f('raw',1)}, {'name':v+' compatible finest improves over compatible step1','pass':f('compatible',.125)<f('compatible',1)}, {'name':v+' compatible finest under declared 0.002 scene-unit diagnostic bound','pass':f('compatible',.125)<.002}])
out={'blender':bpy.app.version_string,'seed':6016,'randomTimes':times,'results':rows,'checks':checks,'negativeControls':controls,'freshProcess':True,'renders':renderrows,'scope':'401 new reproducible random off-grid times per artifact, reverse-order saved-bake evaluation. Diagnostic tolerance is not a production animation acceptance threshold. No source or game scene changed.'}
(D/'verification.json').write_text(json.dumps(out,indent=2),encoding='utf-8');print('RESULT',json.dumps(checks));assert all(x['pass'] for x in checks)
