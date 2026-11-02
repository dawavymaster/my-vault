"""Original transform-bake comparison. Does not export to Roblox or modify source scenes."""
from pathlib import Path
import bpy,json,math,hashlib,statistics
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

O=Path(__file__).parent;D=O/'session06-bake/compatible-euler';D.mkdir(exist_ok=True)
SOURCE=O/'session05-support'
NAMES=['rear_upper','rear_lower','front_upper','front_lower','arm_upper','arm_lower']
STEPS=[1,.5,.25,.125]
# Uniform offset and asymmetric probes; the latter includes48.5, a key for dense schedules.
PROBES=sorted(set([1+i*.125+.0625 for i in range(568)]+[12.137+i*.713 for i in range(66)]))
def pose(t):
 s=bpy.context.scene;s.frame_set(math.floor(t),subframe=t-math.floor(t));bpy.context.view_layer.update()
 rig=bpy.data.objects['Original support rig'];ev=rig.evaluated_get(bpy.context.evaluated_depsgraph_get())
 return {n:[list(ev.matrix_world@ev.pose.bones[n].head),list(ev.matrix_world@ev.pose.bones[n].tail)] for n in NAMES}
def ends(n):
 o=bpy.data.objects[n+' render proxy'];half=(.55 if n.startswith('arm') else .6)/2
 return [o.matrix_world@Vector((0,0,-half)),o.matrix_world@Vector((0,0,half))]
def pixels(v):
 s=bpy.context.scene;p=world_to_camera_view(s,s.camera,Vector(v));return Vector((p.x*640,p.y*360))
def stamp_proxies(state,t,key=False):
 for n,(a,b) in state.items():
  a,b=Vector(a),Vector(b);o=bpy.data.objects[n+' render proxy'];o.location=(a+b)*.5;o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler('XYZ',PREVIOUS[n]) if n in PREVIOUS else (b-a).to_track_quat('Z','Y').to_euler();PREVIOUS[n]=o.rotation_euler.copy()
  if key:
   o.keyframe_insert(data_path='location',frame=t);o.keyframe_insert(data_path='rotation_euler',frame=t)
 bpy.context.view_layer.update()
PREVIOUS={};results=[];references={};files=[]
for variant in ['planted','following']:
 bpy.ops.wm.open_mainfile(filepath=str(SOURCE/(variant+'.blend')))
 refs={str(t):pose(t) for t in PROBES};references[variant]=refs
 # Measure original saved proxy, then regenerate all density variants from unchanged source solver.
 for step in STEPS:
  PREVIOUS.clear()
  bpy.ops.wm.open_mainfile(filepath=str(SOURCE/(variant+'.blend')))
  for n in NAMES:bpy.data.objects[n+' render proxy'].animation_data_clear()
  keys=[1+i*step for i in range(round(71/step)+1)]
  for t in keys:stamp_proxies(pose(t),t,True)
  for n in NAMES:
   for fc in bpy.data.objects[n+' render proxy'].animation_data.action.fcurves:
    for k in fc.keyframe_points:k.interpolation='LINEAR'
  tag=str(step).replace('.','p');dest=D/f'{variant}-step-{tag}.blend'
  bpy.context.scene.frame_set(1);bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(dest))
  errors=[];projected=[];worst=None;lengths=[];keyerrors=[]
  for t in keys:
   state=pose(t)
   for n in NAMES:
    for actual,expected in zip(ends(n),state[n]):keyerrors.append((actual-Vector(expected)).length)
  for t in PROBES:
   pose(t)
   for n in NAMES:
    endpoints=ends(n);lengths.append(abs((endpoints[1]-endpoints[0]).length-(.55 if n.startswith('arm') else .6)))
    for j,(actual,expected) in enumerate(zip(endpoints,refs[str(t)][n])):
     error=(actual-Vector(expected)).length;px=(pixels(actual)-pixels(expected)).length
     errors.append(error);projected.append(px)
     if worst is None or error>worst['error']:worst={'time':t,'bone':n,'endpoint':j,'error':error,'screenPixels':px,'proxyPoint':list(actual),'sourcePoint':expected}
  row={'variant':variant,'stepFrames':step,'sampleTimesPerRod':len(keys),'scalarKeyValuesSixRods':len(keys)*6*6,'probeTimes':len(PROBES),'offGridProbeTimes':sum(abs((t-1)/step-round((t-1)/step))>1e-8 for t in PROBES),'endpointComparisons':len(errors),'maxWorldEndpointError':max(errors),'rmsWorldEndpointError':math.sqrt(statistics.mean(e*e for e in errors)),'p95WorldEndpointError':sorted(errors)[int(.95*(len(errors)-1))],'maxProjectedPixelError':max(projected),'maxKeyEndpointError':max(keyerrors),'maxProxySegmentLengthError':max(lengths),'worst':worst,'scene':dest.name,'sceneBytes':dest.stat().st_size,'sha256':hashlib.sha256(dest.read_bytes()).hexdigest()}
  results.append(row)
  print('MEASURED',json.dumps(row),flush=True)

checks=[]
for variant in ['planted','following']:
 rows=[x for x in results if x['variant']==variant]
 checks += [{'name':variant+' all bakes match own key samples within 5e-5','pass':all(x['maxKeyEndpointError']<5e-5 for x in rows)},
 {'name':variant+' all proxy segments retain length within 1e-5','pass':all(x['maxProxySegmentLengthError']<1e-5 for x in rows)},
 {'name':variant+' finest bake reduces withheld max error relative to step1','pass':rows[-1]['maxWorldEndpointError']<rows[0]['maxWorldEndpointError']}]

# Visually compare all three representations at the SAME worst baseline withheld time.
renders=[]
for variant in ['planted','following']:
 t=next(x['worst']['time'] for x in results if x['variant']==variant and x['stepFrames']==1)
 for label,step in [('step1',1),('step0p125',.125),('live-source',None)]:
  path=SOURCE/(variant+'.blend') if step is None else D/f'{variant}-step-{str(step).replace(".","p")}.blend'
  bpy.ops.wm.open_mainfile(filepath=str(path));state=pose(t)
  if step is None:
   for n in NAMES:bpy.data.objects[n+' render proxy'].animation_data_clear()
   stamp_proxies(state,t)
  s=bpy.context.scene;out=D/f'{variant}-{label}.png';s.render.filepath=str(out);bpy.ops.render.render(write_still=True)
  renders.append({'variant':variant,'label':label,'frame':t,'path':out.name,'sha256':hashlib.sha256(out.read_bytes()).hexdigest()})

out={'blender':bpy.app.version_string,'source':'Session05 final v3 fixed-length diagnostic; unchanged rig/control animation. Only six rod transform bakes regenerated.','sourceHashes':{v:hashlib.sha256((SOURCE/(v+'.blend')).read_bytes()).hexdigest() for v in ['planted','following']},'nativePixels':[640,360],'fps':24,'keyInterpolation':'LINEAR location and Euler component F-curves; Euler compatibility reference uses prior baked Euler, no quaternion or smoothing','stepsFrames':STEPS,'probeTimes':PROBES,'probeScheduleCorrection':'Independent review found probe48.5 coincides with a stored key for steps0.5,0.25,0.125. Schedule remains634 total positions, with633 off-grid at those steps and634 off-grid at step1. Measured results and saved scenes unchanged.','results':results,'checks':checks,'renders':renders,'visualReview':'pending','limits':['Probe maxima are finite-grid results, not a continuous-time proof.','World errors in scene units; no meters or Roblox stud mapping.','Camera projection estimates endpoint displacement, not perceptual visibility or pixel image difference.','Only six rods oversampled; hand/foot/head/torso animation is inherited and not a complete rig export.','No skinned mesh, glTF/FBX export, motion blur, runtime import, network or device test.']}
(D/'experiment.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
(D/'probe-reference.json').write_text(json.dumps(references),encoding='utf-8')
assert all(x['pass'] for x in checks),checks
