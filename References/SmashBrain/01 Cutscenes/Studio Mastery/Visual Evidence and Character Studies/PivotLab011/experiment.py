import bpy,math,json
from pathlib import Path
from mathutils import Vector,Matrix
from datetime import datetime,timezone
assert bpy.app.background
O=Path('C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Visual Evidence and Character Studies/PivotLab011');O.mkdir(exist_ok=True)
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=8;s.cycles.seed=42
s.render.resolution_x=480;s.render.resolution_y=360;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG';s.render.fps=60
s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=0;s.view_settings.gamma=1
s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.3
def mat(name,c):
 m=bpy.data.materials.new(name);m.diffuse_color=(*c,1);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=.8;return m
blue=mat('Torso',(.08,.25,.6));yellow=mat('Head',(.7,.48,.1));legmat=mat('SupportLeg',(.12,.5,.25));red=mat('Target',(.8,.04,.03));gray=mat('Floor',(.22,.24,.27))
def box(name,p,d,m,parent=None):
 bpy.ops.mesh.primitive_cube_add(size=1,location=p);o=bpy.context.object;o.name=name;o.dimensions=d;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(m)
 if parent:o.parent=parent
 return o
root=bpy.data.objects.new('AuthoredRoot',None);s.collection.objects.link(root)
box('Torso',(0,0,0),(2,1,2),blue,root);box('Head',(0,0,1.5),(2,1,1),yellow,root)
for sign in [-1,1]:box('Arm'+str(sign),(sign*1.5,0,0),(1,1,2),blue,root)
left=box('SupportLeg',(-.5,0,-2),(1,1,2),legmat,root)
right=box('FreeLeg',(0,0,0),(1,1,2),blue,root);right.rotation_euler.x=-math.pi/4;right.location=Vector((.5,0,-1))+Matrix.Rotation(-math.pi/4,3,'X')@Vector((0,0,-1))
marker=bpy.data.objects.new('SoleCenterMarker',None);s.collection.objects.link(marker);marker.parent=left;marker.location=(0,0,-1)
box('Floor',(-.5,.5,-.1),(8,8,.2),gray)
for axis in [0,1]:
 pos=[-.5,0,.005];dims=[.08,.08,.01];dims[axis]=1.8;box('TargetCross'+str(axis),pos,dims,red)
camera=bpy.data.objects.new('Camera',bpy.data.cameras.new('Camera'));s.collection.objects.link(camera);s.camera=camera;camera.location=(7,-10,8);camera.rotation_euler=(Vector((-.5,0,2))-camera.location).to_track_quat('-Z','Y').to_euler();camera.data.lens=50
light=bpy.data.objects.new('Key',bpy.data.lights.new('Key','AREA'));s.collection.objects.link(light);light.location=(2,-3,9);light.data.energy=1300;light.data.size=5;light.rotation_euler=(Vector((0,0,2))-light.location).to_track_quat('-Z','Y').to_euler()
target=Vector((-.5,0,0));local_marker=Vector((-.5,0,-3));reports=[];renderframes=[0,6,12,18,24,30,36,42,48]
for variant in ['endpoint-linear','per-frame-compensated']:
 root.animation_data_clear()
 for f in ([0,48] if variant=='endpoint-linear' else range(49)):
  a=math.pi/2*f/48;root.rotation_euler=(0,0,a);root.location=target-Matrix.Rotation(a,3,'Z')@local_marker
  root.keyframe_insert('location',frame=f);root.keyframe_insert('rotation_euler',frame=f)
 for fc in root.animation_data.action.fcurves:
  for k in fc.keyframe_points:k.interpolation='LINEAR'
 s.frame_start=0;s.frame_end=48;s.frame_set(0);bpy.ops.wm.save_as_mainfile(filepath=str(O/(variant+'.blend')))
 points=[]
 for q in range(193):
  t=q/4;s.frame_set(int(t),subframe=t-int(t));p=marker.matrix_world.translation.copy();err=(p-target).length
  points.append(dict(frame=t,seconds=t/60,point=list(p),error=err))
 for f in renderframes:
  s.frame_set(f);s.render.filepath=str(O/f'{variant}-{f:02d}.png');bpy.ops.render.render(write_still=True)
 reports.append(dict(variant=variant,source_keys_per_channel=2 if variant=='endpoint-linear' else 49,quarter_frame_samples=193,max_error=max(p['error'] for p in points),max_integer_frame_error=max(p['error'] for p in points if p['frame'].is_integer()),endpoint_errors=[points[0]['error'],points[-1]['error']],samples=points,rendered_frames=renderframes))
assert all(max(r['endpoint_errors'])<1e-5 for r in reports)
assert reports[0]['max_error']>.14 and reports[1]['max_error']<.0001
assert reports[1]['max_integer_frame_error']<1e-5
record=dict(created_utc=datetime.now(timezone.utc).isoformat(),blender_version=bpy.app.version_string,scope='Original six rigid cubes, assumed R6-like proportions. One sole-center pivot, other leg intentionally held clear. No approved game rig, engine, dynamics or continuous viewing.',units='arbitrary Blender study units',fps=60,interval_frames=[0,48],interval_seconds=[0,.8],interpolation='Linear scalar location and Euler Z curves in both cases',target=list(target),reports=reports,assertion_groups_passed=3,render_count=18,visual_review='pending',limits=['One sole center held, not an immobile sole surface; turning is intentional.','Compensated key values are exact at integer frames; subframe interpolation is approximate.','No claim that per-frame baking is always best or that more keys improve artistic quality.'])
(O/'result.json').write_text(json.dumps(record,indent=2),encoding='utf-8')
print('LAB_RESULT',json.dumps([{k:v for k,v in r.items() if k!='samples'} for r in reports]))
