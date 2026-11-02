"""Disposable Blender 4.4 material interpretation witness; no Studio connection."""
import bpy, math, json, hashlib
from pathlib import Path
from mathutils import Vector
from datetime import datetime, timezone
R=Path('C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/05 Models and Materials/Studio Mastery/Modeling and Reference Accuracy/MaterialLab006')
assert bpy.app.background
R.mkdir(parents=True, exist_ok=True)
if (R/'result.json').exists(): raise RuntimeError('Preserve prior run')
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=32;s.cycles.seed=17
s.render.resolution_x=512;s.render.resolution_y=512;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA'
s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=0;s.view_settings.gamma=1
s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs['Color'].default_value=(.08,.08,.08,1)
s.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.25
def look(o,p):o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
c=bpy.data.objects.new('FixedCamera',bpy.data.cameras.new('FixedCamera'));s.collection.objects.link(c)
c.location=(3,-5,5);look(c,(0,0,0));c.data.type='ORTHO';c.data.ortho_scale=4.8;s.camera=c
l=bpy.data.objects.new('FixedArea',bpy.data.lights.new('FixedArea','AREA'));s.collection.objects.link(l)
l.location=(-3,-4,6);l.data.energy=700;l.data.shape='DISK';l.data.size=1.8;look(l,(0,0,0))
bpy.ops.mesh.primitive_plane_add(size=3,location=(0,0,0));plane=bpy.context.object;plane.name='UVPanel'
bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=1,location=(0,0,0));sphere=bpy.context.object;sphere.name='RoughnessSphere'
for p in sphere.data.polygons:p.use_smooth=True
mat=bpy.data.materials.new('ControlledMaterial');mat.use_nodes=True
plane.data.materials.append(mat);sphere.data.materials.append(mat)
n=mat.node_tree.nodes;links=mat.node_tree.links;p=n.get('Principled BSDF')
p.inputs['Base Color'].default_value=(.35,.35,.35,1);p.inputs['Metallic'].default_value=.7;p.inputs['Roughness'].default_value=.5
t=n.new('ShaderNodeTexImage');t.interpolation='Closest';nm=n.new('ShaderNodeNormalMap');nm.space='TANGENT';nm.uv_map=plane.data.uv_layers.active.name
normal=bpy.data.images.load(str(R/'neutral-normal.png'),check_existing=False)
rough=bpy.data.images.load(str(R/'gray-roughness.png'),check_existing=False)
cases=[]
for name,kind,space in [('normal_unmapped','normal',None),('normal_noncolor','normal','Non-Color'),('normal_srgb','normal','sRGB'),('roughness_noncolor','roughness','Non-Color'),('roughness_srgb','roughness','sRGB')]:
 for socket in (p.inputs['Normal'],p.inputs['Roughness']):
  for link in list(socket.links):links.remove(link)
 for link in list(nm.inputs['Color'].links):links.remove(link)
 plane.hide_render=kind!='normal';sphere.hide_render=kind!='roughness'
 if kind=='normal':
  t.image=normal
  if space:
   normal.colorspace_settings.name=space;links.new(t.outputs['Color'],nm.inputs['Color']);links.new(nm.outputs['Normal'],p.inputs['Normal'])
 else:
  t.image=rough;rough.colorspace_settings.name=space;links.new(t.outputs['Color'],p.inputs['Roughness'])
 s.render.filepath=str(R/(name+'.png'))
 bpy.ops.wm.save_as_mainfile(filepath=str(R/(name+'.blend')))
 bpy.ops.render.render(write_still=True)
 cases.append({'id':name,'kind':kind,'image_colorspace':space,'render':name+'.png','scene':name+'.blend'})
files=[]
for f in sorted(R.iterdir()):
 if f.is_file(): files.append({'path':f.name,'bytes':f.stat().st_size,'sha256':hashlib.sha256(f.read_bytes()).hexdigest()})
result={'created_utc':datetime.now(timezone.utc).isoformat(),'blender_version':bpy.app.version_string,'case_count':len(cases),'samples':32,'seed':17,'resolution':[512,512],'view_transform':'Standard','cases':cases,'files':files,'continuous_viewing':False,'studio_test':False,'audio_review':False,'visual_review':'pending','purpose':'Compare interpretation of identical neutral normal and scalar roughness PNGs under fixed geometry/camera/light. Original synthetic diagnostic, not production assets.'}
(R/'result.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
