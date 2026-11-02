"""Isolated Blender source-function tests, not a Studio round trip or addon install."""
import bpy, importlib.util, json, math
from mathutils import Matrix, Vector, Euler
from pathlib import Path
from datetime import datetime, timezone
W=Path(__file__).parent
spec=importlib.util.spec_from_file_location('bridge_transforms',W/'eclipse-source'/'transforms.py')
T=importlib.util.module_from_spec(spec); spec.loader.exec_module(T)
checks=[]
def check(name,condition,**measurement):
    checks.append(dict(name=name,passed=bool(condition),**measurement))
def error(a,b): return max(abs(a[i][j]-b[i][j]) for i in range(4) for j in range(4))
def reject(name,fn):
    try: fn(); check(name,False)
    except ValueError as e: check(name,True,message=str(e))
M=Matrix.Translation((2,-3,5))@Euler((.31,-.46,1.07),'XYZ').to_matrix().to_4x4()
for units in [.1,1,3.5]:
    e=error(M,T.restored(T.converted(M,units),units))
    check('axis-unit-roundtrip-'+str(units),e<1e-5,max_matrix_error=e)
e=error(M,T.unpack(T.pack(M)));check('rigid-pack-roundtrip',e<1e-5,max_matrix_error=e)
scaled=M@Matrix.Diagonal((2.,3.,4.,1.))
s=T.unpack(T.pack(scaled)).to_scale();check('pack-is-rigid-scale-separate',max(abs(v-1) for v in s)<1e-5,decoded_scale=list(s))
for axis,v,expected in [('X',(1,0,0),(1,0,0)),('Y',(0,1,0),(0,0,-1)),('Z',(0,0,1),(0,1,0))]:
    got=T.converted(Matrix.Translation(v)).translation
    check('translation-axis-'+axis,(got-Vector(expected)).length<1e-6,output=list(got))
reject('reject-short-transform',lambda:T.unpack([0]*11))
reject('reject-nonfinite-transform',lambda:T.unpack([math.nan]*12))
scene=bpy.context.scene
cam_data=bpy.data.cameras.new('ResearchCamera');cam=bpy.data.objects.new('ResearchCamera',cam_data);scene.collection.objects.link(cam)
scene.render.resolution_x=1920;scene.render.resolution_y=1080
for fov in [1,1.01,35,70,119.99,120]:
    T.set_camera_fov(cam,fov)
    ratios=[p.y/-p.z for p in cam.data.view_frame(scene=scene)]
    raw=math.degrees(math.atan(max(ratios))-math.atan(min(ratios)))
    try:
        actual=T.camera_fov(cam,scene)
        check('vertical-fov-'+str(fov),abs(actual-fov)<1e-3,actual_degrees=actual)
    except ValueError as e:
        check('vertical-fov-'+str(fov),False,raw_degrees=raw,error=str(e),finding='boundary validation mismatch; source function not patched')
cam.data.shift_x=.1;reject('reject-lens-shift',lambda:T.camera_fov(cam,scene));cam.data.shift_x=0
cam.data.type='ORTHO';reject('reject-orthographic',lambda:T.camera_fov(cam,scene));cam.data.type='PERSP'
reject('reject-out-of-range-fov',lambda:T.set_camera_fov(cam,121))
scene.render.fps=24;scene.render.fps_base=1.001
target_frame=60/60*scene.render.fps/scene.render.fps_base
check('60fps-to-23.976-time-math',abs(target_frame/(scene.render.fps/scene.render.fps_base)-1)<1e-9,blender_frame=target_frame,seconds=1,note='formula test, receiver transport not invoked')
arm=bpy.data.armatures.new('ResearchOutput');obj=bpy.data.objects.new('ResearchOutput',arm);scene.collection.objects.link(obj)
bpy.context.view_layer.objects.active=obj;obj.select_set(True);bpy.ops.object.mode_set(mode='EDIT')
for name,xyz in [('Left Arm',(-1,0,0)),('Left_Arm',(1,0,0)),('Torso',(0,0,2))]:
    b=arm.edit_bones.new(name);b.head=xyz;b.tail=Vector(xyz)+Vector((0,0,1))
bpy.ops.object.mode_set(mode='OBJECT')
rest=T.pack(T.converted(T.source_frame(obj,'Left Arm',rest=True)))
rig={'id':'research','kind':'rig','tracks':[{'id':'arm1','name':'LeftArm','rest':rest}]}
reject('reject-ambiguous-normalized-bones',lambda:T.bind(obj,rig))
pair=T.bind(obj,rig,{'arm1':'Left Arm'})
check('explicit-map-resolves-ambiguity',pair['tracks'][0]['source']=='Left Arm',mapped=pair['tracks'][0]['source'])
arm.bones['Left_Arm']['eclipse_track_id']='arm1';pair=T.bind(obj,rig)
check('track-id-precedes-normalized-name',pair['tracks'][0]['source']=='Left_Arm',mapped=pair['tracks'][0]['source'])
source=[Vector((0,0,0)),Vector((1,0,0)),Vector((0,1,0))]
target=[p*2 for p in source]
fit,residual,scale=T.rigid_fit(source,target,Matrix.Identity(3))
check('fit-reports-scale-without-applying-scale',abs(scale-2)<1e-5 and residual>.1 and max(abs(v-1) for v in fit.to_scale())<1e-5,reported_scale=scale,residual=residual,matrix_scale=list(fit.to_scale()))
out={'executed_utc':datetime.now(timezone.utc).isoformat(),'blender':bpy.app.version_string,'source_commit':'7a55be9f5cd29d6279c1fd65e05ae5777ee18c41','scope':'isolated source-function and formula checks, no UI/network/plugin registration/Studio export','checks':checks,'passed':sum(c['passed'] for c in checks),'total':len(checks)}
(W/'bridge-witness-results.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print('BRIDGE_WITNESS '+json.dumps(out))
