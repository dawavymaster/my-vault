"""A synthetic hidden-depth counterexample, in a disposable Blender process."""
import bpy,sys,json,math,hashlib
from pathlib import Path
from mathutils import Vector
R=Path('C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/05 Models and Materials/Studio Mastery/Modeling and Reference Accuracy/Lab')
if not bpy.app.background:raise RuntimeError('Background process required')
if (R/'experiment.json').exists():raise RuntimeError('Experiment exists; preserve prior evidence')
R.mkdir(parents=True,exist_ok=True)
sys.path.insert(0,'C:/Users/hayks/OneDrive/Documents/RobloxGames/Blender/SmashProductionToolkit/scripts')
from capture_review import capture
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def box(name,loc,dim):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=name;o.dimensions=dim
 bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);return o
head=box('Head',(0,0,2.6),(2.8,1.2,.9));handle=box('Handle',(0,0,1.1),(.3,.3,2.2));collar=box('Collar',(0,0,2.12),(.65,.65,.18))
s=bpy.context.scene
for name,pos in [('Front',(0,-10,1.6)),('Side',(10,0,1.6)),('ThreeQuarter',(6,-8,5))]:
 c=bpy.data.objects.new(name,bpy.data.cameras.new(name));s.collection.objects.link(c);c.location=pos;c.rotation_euler=(Vector((0,0,1.6))-c.location).to_track_quat('-Z','Y').to_euler();c.data.type='ORTHO';c.data.ortho_scale=4
packet={'objects':['Head','Handle','Collar'],'views':[{'id':n,'camera':n,'frames':[1],'resolution':[512,512]} for n in ['Front','Side','ThreeQuarter']]}
reports=[]
for variant,depth in [('reference',1.2),('shallow_candidate',.15)]:
 head.scale.y=depth/1.2;s.frame_set(1);s.camera=bpy.data.objects['Front'];bpy.context.view_layer.update()
 scene=R/(variant+'.blend');bpy.ops.wm.save_as_mainfile(filepath=str(scene))
 rep=capture(packet,R/variant);reports.append({'variant':variant,'head_depth':depth,'source':scene.name,'sha256':hashlib.sha256(scene.read_bytes()).hexdigest(),'capture':str((R/variant/'capture.json').relative_to(R))})
(R/'experiment.json').write_text(json.dumps({'blender_version':bpy.app.version_string,'purpose':'Same front silhouette can hide severe depth error. Synthetic original fixture, not a hero asset.','cases':reports,'visual_review':'pending','live_game_test':False,'eclipse_roundtrip':False},indent=2),encoding='utf-8')
