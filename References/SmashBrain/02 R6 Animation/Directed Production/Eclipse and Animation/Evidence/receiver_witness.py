"""Offline creator TakeWriter experiment; no registration, server, or Studio connection."""
import bpy, importlib, types, sys, math, json
from pathlib import Path
from datetime import datetime, timezone
from mathutils import Matrix, Vector

W=Path(__file__).parent
pkg=types.ModuleType('reviewed_eclipse'); pkg.__path__=[str(W/'eclipse-source')]
sys.modules[pkg.__name__]=pkg
T=importlib.import_module('reviewed_eclipse.transforms')
R=importlib.import_module('reviewed_eclipse.receiver')
scene=bpy.context.scene; scene.render.fps=24; scene.render.fps_base=1
checks=[]
def check(name,ok,**details):checks.append(dict(name=name,passed=bool(ok),**details))
def err(a,b):return max(abs(a[i][j]-b[i][j]) for i in range(4) for j in range(4))
def create_obj(name,data):
    obj=bpy.data.objects.new(name,data);scene.collection.objects.link(obj);return obj
arm=create_obj('WitnessRigidRig',bpy.data.armatures.new('WitnessRigidRig'))
bpy.context.view_layer.objects.active=arm;arm.select_set(True);bpy.ops.object.mode_set(mode='EDIT')
root=arm.data.edit_bones.new('Torso');root.head=(0,0,0);root.tail=(0,0,2)
limb=arm.data.edit_bones.new('Left Arm');limb.head=(-1,0,1.5);limb.tail=(-1,0,2.5);limb.parent=root
bpy.ops.object.mode_set(mode='OBJECT')
arm.pose.bones['Torso'].rotation_mode='QUATERNION';arm.pose.bones['Left Arm'].rotation_mode='XYZ'
tracks=[]
for i,name in enumerate(['Torso','Left Arm']):
    row={'id':'b'+str(i),'name':name,'rest':T.pack(T.converted(T.source_frame(arm,name,rest=True)))}
    if i:row['parent']='b0'
    tracks.append(row)
pair=T.bind(arm,{'id':'rig','kind':'rig','tracks':tracks})
parent=create_obj('StaticCameraParent',None);parent.matrix_world=Matrix.Translation((7,-3,1))@Matrix.Rotation(.35,4,'Z')
camera=create_obj('WitnessCamera',bpy.data.cameras.new('WitnessCamera'))
camera.parent=parent;camera.matrix_parent_inverse=Matrix.Identity(4);camera.rotation_mode='QUATERNION'
camera_pair={'rig':'cam','object':camera.name,'kind':'camera','units':1}
frames=[];expected=[]
for i,frame in enumerate([0,20,40,60]):
    root=arm.pose.bones['Torso'];limb=arm.pose.bones['Left Arm']
    root.location=(i*.2,0,0);root.rotation_quaternion=Matrix.Rotation(math.radians(179+i),4,'Z').to_quaternion()
    limb.rotation_euler=(0,0,math.radians(i*120))
    camera.matrix_world=Matrix.Translation((i,2,5))@Matrix.Rotation(math.radians(179+i),4,'Z')
    T.set_camera_fov(camera,70)
    bpy.context.view_layer.update();deps=bpy.context.evaluated_depsgraph_get()
    frames.append({'frame':frame,'rigs':[T.sample(pair,scene,deps),T.sample(camera_pair,scene,deps)]})
    expected.append({'frame':frame*24/60,'camera':camera.matrix_world.copy(),'bones':{b.name:b.matrix.copy() for b in arm.pose.bones}})
old=bpy.data.actions.new('PreexistingWitnessAction');arm.animation_data_create().action=old
writer=R.TakeWriter([pair,camera_pair],{'fps':60,'frames':frames})
while not writer.step(.02):pass
muted=writer.finish()
check('created-and-assigned-armature-action',bool(arm.animation_data.action.get('eclipse_take')))
check('preexisting-action-retained-with-fake-user',old.use_fake_user and old.name in bpy.data.actions)
check('source-60fps-samples-write-to-24fps',sorted(set(f for c in writer.channels.values() for f,v in c['keys']))==[0,8,16,24])
check('camera-data-action-and-vertical-fit',camera.data.animation_data.action is not None and camera.data.sensor_fit=='VERTICAL')
for exp in expected:
    scene.frame_set(int(exp['frame']));bpy.context.view_layer.update()
    ce=err(camera.matrix_world,exp['camera'])
    check('static-parent-camera-at-'+str(exp['frame']),ce<1e-4,max_matrix_error=ce)
    for name,m in exp['bones'].items():
        be=err(arm.pose.bones[name].matrix,m)
        check(name+'-pose-at-'+str(exp['frame']),be<1e-4,max_matrix_error=be)
    fov=T.camera_fov(camera,scene)
    check('vertical-fov-at-'+str(exp['frame']),abs(fov-70)<1e-3,degrees=fov)
z=[c for c in writer.channels.values() if c['owner']==arm.pose.bones['Left Arm'] and c['path']=='rotation_euler' and c['index']==2][0]
angles=[math.degrees(v) for f,v in z['keys']]
check('sampled-full-spin-euler-winding',max(abs(a-b) for a,b in zip(angles,[0,120,240,360]))<.01,unwrapped_degrees=angles)
quats=[]
for k in range(4):
    channels=[c for c in writer.channels.values() if c['owner']==arm.pose.bones['Torso'] and c['path']=='rotation_quaternion']
    channels.sort(key=lambda c:c['index']);quats.append(Vector([c['keys'][k][1] for c in channels]))
dots=[a.dot(b) for a,b in zip(quats,quats[1:])]
check('179-to-182-crossing-quaternion-sign-continuity',min(dots)>0,consecutive_dots=dots)
scene.frame_set(4);bpy.context.view_layer.update()
check('mid-interval-euler-spin-evaluates',abs(math.degrees(arm.pose.bones['Left Arm'].rotation_euler.z)-60)<.01,degrees=math.degrees(arm.pose.bones['Left Arm'].rotation_euler.z))
check('mid-interval-camera-translation-evaluates',abs(camera.matrix_world.translation.x-.5)<1e-4,world_x=camera.matrix_world.translation.x)
scene.render.fps_base=1.001
fractional=R.TakeWriter([camera_pair],{'fps':60,'frames':frames})
while not fractional.step(.02):pass
last=max(f for c in fractional.channels.values() for f,v in c['keys'])
effective_fps=scene.render.fps/scene.render.fps_base
check('fractional-fps-receiver-keeps-one-second',abs(last/effective_fps-1)<1e-8,last_frame=last,stored_fps_base=scene.render.fps_base,requested_base_seconds_error=last/(24/1.001)-1,scope='TakeWriter channel generation; not a second finished action; expectation uses Blender stored FPS, not exact decimal 1.001')
scene.render.fps_base=1
moving_parent=create_obj('MovingParentWitness',None)
for frame,x in [(0,0),(12,2),(24,4)]:
    moving_parent.location.x=x;moving_parent.keyframe_insert(data_path='location',frame=frame)
moving_camera=create_obj('MovingParentCamera',bpy.data.cameras.new('MovingParentCamera'))
moving_camera.parent=moving_parent;moving_camera.matrix_parent_inverse=Matrix.Identity(4)
moving_pair={'rig':'moving-camera','object':moving_camera.name,'kind':'camera','units':1}
moving_frames=[]
for frame,x in [(0,0),(30,1),(60,2)]:
    world=Matrix.Translation((x,2,5))
    moving_frames.append({'frame':frame,'rigs':[{'id':'moving-camera','camera':T.pack(T.converted(world)),'fov':70}]})
scene.frame_set(24);bpy.context.view_layer.update()
moving=R.TakeWriter([moving_pair],{'fps':60,'frames':moving_frames})
while not moving.step(.02):pass
moving.finish()
moving_measurements=[]
for frame,x in [(0,0),(12,1),(24,2)]:
    scene.frame_set(frame);bpy.context.view_layer.update()
    moving_measurements.append({'frame':frame,'expected_x':x,'actual_x':moving_camera.matrix_world.translation.x,'error':abs(moving_camera.matrix_world.translation.x-x)})
check('animated-parent-camera-world-parity',max(v['error'] for v in moving_measurements)<1e-4,measurements=moving_measurements,scope='Synthetic camera with an independently animated parent; authoring-time parent evaluation is a limitation candidate, not proof of installed plugin behavior')
out={'executed_utc':datetime.now(timezone.utc).isoformat(),'blender':bpy.app.version_string,'source_commit':'7a55be9f5cd29d6279c1fd65e05ae5777ee18c41','scope':'Offline synthetic TakeWriter action creation and evaluation. Same source functions generate input packets. No Studio transport, installed UI, real character, or production animation tested.','checks':checks,'passed':sum(x['passed'] for x in checks),'total':len(checks),'muted':muted}
(W/'receiver-witness-results.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print('RECEIVER_WITNESS '+json.dumps(out))
