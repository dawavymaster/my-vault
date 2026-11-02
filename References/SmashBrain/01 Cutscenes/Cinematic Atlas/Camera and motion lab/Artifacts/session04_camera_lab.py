"""Original camera/blocking experiment; isolated Blender factory-startup only."""
from pathlib import Path
import bpy, math, json, hashlib, sys
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
OUT=Path(__file__).parent/'session04-camera';OUT.mkdir(exist_ok=True)
scene=bpy.context.scene
for o in list(bpy.data.objects):bpy.data.objects.remove(o,do_unlink=True)
scene.render.engine='CYCLES';scene.cycles.device='CPU';scene.cycles.samples=8;scene.cycles.use_denoising=False
scene.render.resolution_x=640;scene.render.resolution_y=360;scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG';scene.render.image_settings.color_mode='RGBA'
scene.render.fps=24;scene.frame_start=1;scene.frame_end=72
scene.world.use_nodes=True;scene.world.node_tree.nodes['Background'].inputs['Color'].default_value=(.16,.19,.24,1)
scene.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.7
scene.view_settings.view_transform='Standard'
def mat(n,c):
 m=bpy.data.materials.new(n);m.diffuse_color=(*c,1);m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=.85
 return m
cyan=mat('Actor A cyan',(.025,.5,.65));orange=mat('Actor B orange',(.8,.22,.045));floor=mat('Stage',(.08,.10,.14));gray=mat('Landmarks',(.25,.3,.36));white=mat('Contact marker',(.9,.9,.75))
def cube(n,loc,scale,m):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=n;o.scale=scale;o.data.materials.append(m);return o
def sphere(n,r,m):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=8,radius=r);o=bpy.context.object;o.name=n;o.data.materials.append(m);return o
def bone(n,r,m):
 bpy.ops.mesh.primitive_cylinder_add(vertices=12,radius=r,depth=1);o=bpy.context.object;o.name=n;o.data.materials.append(m);return o
def segment(o,a,b):
 a,b=Vector(a),Vector(b);d=b-a;o.location=(a+b)*.5;o.rotation_euler=d.to_track_quat('Z','Y').to_euler();o.scale.z=d.length
cube('Stage',(0,0,-.10),(12,8,.2),floor)
for x in [-3,0,3]:cube('Vertical landmark '+str(x),(x,2.5,1.8),(.15,.15,3.6),gray)
for x in range(-5,6):cube('Floor stripe X'+str(x),(x,0,.001),(.015,6,.003),gray)
for y in range(-3,4):cube('Floor stripe Y'+str(y),(0,y,.002),(10,.015,.003),gray)
actors={}
for n,m in [('A',cyan),('B',orange)]:
 actors[n]={'body':cube(n+' torso',(0,0,1.35),(.48,.44,.75),m),'head':sphere(n+' head',.22,m),'upper':bone(n+' upper arm',.085,m),'fore':bone(n+' forearm',.075,m),'hand':sphere(n+' hand',.10,m),'legL':bone(n+' left leg',.11,m),'legR':bone(n+' right leg',.11,m),'footL':cube(n+' left foot',(0,0,0),(.34,.22,.14),m),'footR':cube(n+' right foot',(0,0,0),(.34,.22,.14),m)}
contact=sphere('Authored contact point',.045,white);contact.location=(.86,-.27,1.5)
def smooth(x):x=min(1,max(0,x));return x*x*(3-2*x)
def state(f):
 # Small arm gesture with translating body proxy. This is not a biomechanical rig.
 reach=smooth((f-12)/18) if f<=30 else 1-smooth((f-36)/24)
 ax=-1.3+.95*reach;bx=1.1
 reaction=.16*smooth((f-30)/6)*(1-smooth((f-42)/18))
 hand=(-.70+1.56*reach,-.27,1.5)
 return {'A':ax,'B':bx,'reach':reach,'reaction':reaction,'hand':hand}
samples=[]
for f in range(1,73):
 st=state(f);scene.frame_set(f)
 for n in ['A','B']:
  ob=actors[n];x=st[n];r=st['reaction'] if n=='B' else -.08*st['reach']
  ob['body'].location=(x,0,1.3);ob['body'].rotation_euler=(0,r,0);ob['head'].location=(x+.45*r,0,1.94)
  shoulder=(x,-.27,1.57)
  hand=st['hand'] if n=='A' else (x-.28,-.27,1.35)
  elbow=((shoulder[0]+hand[0])/2,-.45,1.2 if n=='A' else 1.25)
  segment(ob['upper'],shoulder,elbow);segment(ob['fore'],elbow,hand);ob['hand'].location=hand
  for side,y in [('L',-.14),('R',.14)]:
   toe=(x+(-.10 if side=='L' else .10),y,.08)
   ob['foot'+side].location=toe;segment(ob['leg'+side],(x,y,.95),(toe[0],y,.20))
  for o in ob.values():
   for path in ['location','rotation_euler','scale']:o.keyframe_insert(data_path=path,frame=f)
 samples.append({'frame':f,**st,'contactGap':(Vector(st['hand'])-contact.location).length})
def camera(n,pos,target,lens):
 d=bpy.data.cameras.new(n);o=bpy.data.objects.new(n,d);scene.collection.objects.link(o);o.location=pos;o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler();d.lens=lens;return o
c1=camera('01 Shared opening',(3.6,-8,3.4),(0,0,1.0),42)
c2=camera('02 Same-side contact',(.2,-5.5,2.4),(.2,0,1.25),45)
c3=camera('03 Shared recovery',(3.6,-8,3.4),(0,0,1.0),42)
bad=camera('Control opposite-side contact',(.2,5.5,2.4),(.2,0,1.25),45)
for n,f,c in [('Opening',1,c1),('Contact',24,c2),('Recovery',48,c3)]:
 m=scene.timeline_markers.new(n,frame=f);m.camera=c
ld=bpy.data.lights.new('Key','AREA');lo=bpy.data.objects.new('Key',ld);scene.collection.objects.link(lo);lo.location=(-2,-3,6);ld.energy=500;ld.size=5
lo.rotation_euler=(Vector((0,0,1))-lo.location).to_track_quat('-Z','Y').to_euler()
scene.camera=c1;scene.frame_set(1);bpy.context.view_layer.update()
text=bpy.data.texts.new('README - scope');text.write('Original 72-frame object-keyed blocking laboratory. Camera markers switch at 1/24/48. Primitive mannequins have stretching segments and translating feet; NOT a finished combat animation or skeletal rig. Opposite-side camera is a deliberate continuity control. No Roblox export/runtime test. Rendered stills sample the baked timeline; source code is adjacent.')
bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'contact_camera_blocking.blend'))
proj=[]
for f in [23,24,30,47,48]:
 scene.frame_set(f);bpy.context.view_layer.update();st=state(f)
 for cam in [c1,c2,c3,bad]:
  a=world_to_camera_view(scene,cam,Vector((st['A'],0,1.3)));b=world_to_camera_view(scene,cam,Vector((st['B'],0,1.3)))
  proj.append({'frame':f,'camera':cam.name,'aScreen':list(a),'bScreen':list(b),'horizontalOrder':b.x-a.x})
checks=[{'name':'72 authored frame states','pass':len(samples)==72},{'name':'contact point meets hand at frame30','pass':samples[29]['contactGap']<1e-5},{'name':'no precontact receiver tilt','pass':all(s['reaction']==0 for s in samples[:30])},{'name':'recovery ends on no reaction','pass':samples[-1]['reaction']==0},{'name':'same-side ordering positive at probes','pass':all(p['horizontalOrder']>0 for p in proj if p['camera']!=bad.name)},{'name':'opposite-side ordering reverses at probes','pass':all(p['horizontalOrder']<0 for p in proj if p['camera']==bad.name)},{'name':'same-side projected centers in frame','pass':all(0<p['aScreen'][0]<1 and 0<p['aScreen'][1]<1 and 0<p['bScreen'][0]<1 and 0<p['bScreen'][1]<1 for p in proj if p['camera']!=bad.name)}]
assert all(c['pass'] for c in checks),checks
frames=[]
for f in [1,12,23,24,28,29,30,31,36,47,48,60,72]:
 scene.frame_set(f);scene.camera=c1 if f<24 else c2 if f<48 else c3
 path=OUT/f'safe-{f:03d}.png';scene.render.filepath=str(path);bpy.ops.render.render(write_still=True);frames.append({'frame':f,'variant':'same-side','camera':scene.camera.name,'path':path.name,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
for f in [24,30,36]:
 scene.frame_set(f);scene.camera=bad;path=OUT/f'crossed-{f:03d}.png';scene.render.filepath=str(path);bpy.ops.render.render(write_still=True);frames.append({'frame':f,'variant':'opposite-side','camera':bad.name,'path':path.name,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
scene.frame_set(1);scene.camera=c1
(OUT/'experiment.json').write_text(json.dumps({'blender':bpy.app.version_string,'buildHash':bpy.app.build_hash.decode(),'fps':24,'frameRange':[1,72],'renderPixels':[640,360],'states':samples,'projections':proj,'checks':checks,'frames':frames,'limits':['Object-based mannequin blocking; limbs stretch and feet translate. No biomechanical realism or contact-force test.','Contact is a designed point coincidence, not collision detection.','No source playback, sound, Roblox implementation, rig export or runtime testing.','Only 16 stills rendered from 72-frame keyframed scene; no continuous visual review.']},indent=2),encoding='utf-8')
print('EXPERIMENT COMPLETE',len(frames),'renders',len(checks),'checks')
