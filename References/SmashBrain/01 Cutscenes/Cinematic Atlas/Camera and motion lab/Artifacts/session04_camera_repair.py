from pathlib import Path
import bpy,json,hashlib
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
O=Path(__file__).parent/'session04-camera'
bpy.ops.wm.open_mainfile(filepath=str(O/'contact_camera_blocking.blend'))
s=bpy.context.scene;bad=bpy.data.objects['Control opposite-side contact'];safe=bpy.data.objects['02 Same-side contact']
m=s.timeline_markers['Contact'];m.camera=bad
records=[]
for f in [24,30,36]:
 s.frame_set(f);bpy.context.view_layer.update();assert s.camera==bad
 p=O/f'crossed-v2-{f:03d}.png';s.render.filepath=str(p);bpy.ops.render.render(write_still=True);assert s.camera==bad
 a=bpy.data.objects['A torso'].matrix_world.translation;b=bpy.data.objects['B torso'].matrix_world.translation
 pa=world_to_camera_view(s,s.camera,a);pb=world_to_camera_view(s,s.camera,b)
 records.append({'frame':f,'actualCameraAfterRender':s.camera.name,'screenOrder':pb.x-pa.x,'path':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
m.camera=safe
checks=[]
def check(n,result):checks.append({'name':n,'pass':bool(result)})
for f,expected in [(1,'01 Shared opening'),(23,'01 Shared opening'),(24,safe.name),(47,safe.name),(48,'03 Shared recovery'),(72,'03 Shared recovery')]:
 s.frame_set(f);bpy.context.view_layer.update();check('fresh-load camera frame '+str(f),s.camera.name==expected)
s.frame_set(30);bpy.context.view_layer.update()
gap=(bpy.data.objects['A hand'].matrix_world.translation-bpy.data.objects['Authored contact point'].matrix_world.translation).length
check('fresh-load actual contact point error',gap<1e-5)
check('corrected control reverses projected order',all(x['screenOrder']<0 for x in records))
check('three corrected files differ from prior mislabeled renders',all(hashlib.sha256((O/f'crossed-{r["frame"]:03d}.png').read_bytes()).hexdigest()!=r['sha256'] for r in records))
assert all(x['pass'] for x in checks)
s.frame_set(1);s.camera=bpy.data.objects['01 Shared opening']
(O/'camera-repair.json').write_text(json.dumps({'error':'Initial scene.camera assignment was overridden by bound timeline marker during rendering; three old crossed renders show safe camera and must not be used as control.','fix':'Bind Contact marker to alternate camera for control render; assert active camera before/after. Restore safe binding afterward.','correctedRenders':records,'freshLoadChecks':checks,'actualContactGapAt30':gap,'savedBlendUnchanged':True,'failedFramesRetained':['crossed-024.png','crossed-030.png','crossed-036.png']},indent=2),encoding='utf-8')
print('REPAIR COMPLETE',len(records),'renders',len(checks),'checks')
