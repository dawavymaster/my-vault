from pathlib import Path
import bpy,json
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
O=Path(__file__).parent/'session04-camera';bpy.ops.wm.open_mainfile(filepath=str(O/'contact_camera_blocking.blend'))
s=bpy.context.scene;data=[]
for f in [23,24,30,47,48]:
 s.frame_set(f);bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get()
 for cam in [bpy.data.objects['01 Shared opening'],bpy.data.objects['02 Same-side contact'],bpy.data.objects['Control opposite-side contact']]:
  for n in ['A','B']:
   torso=bpy.data.objects[n+' torso'];center=torso.matrix_world.translation;direction=(center-cam.location).normalized()
   hit,loc,norm,idx,obj,matrix=s.ray_cast(dg,cam.location,direction,distance=(center-cam.location).length+.1)
   coords=[]
   for o in bpy.data.objects:
    if o.name.startswith(n+' '):coords.extend(world_to_camera_view(s,cam,o.matrix_world@Vector(c)) for c in o.bound_box)
   cornerHits=[]
   for corner in torso.bound_box:
    target=torso.matrix_world@Vector(corner);v=target-cam.location
    ch,_,_,_,co,_=s.ray_cast(dg,cam.location,v.normalized(),distance=v.length+.01)
    cornerHits.append(co.name if ch else None)
   data.append({'frame':f,'camera':cam.name,'actor':n,'firstHit':obj.name if hit else None,'cornerRayFirstHits':cornerHits,'expectedTorso':torso.name,'centerRayHitsOwnActor':bool(hit and obj.name.startswith(n+' ')),'allBoundsWithinFrame':all(0<=p.x<=1 and 0<=p.y<=1 and p.z>0 for p in coords),'bounds':[min(p.x for p in coords),min(p.y for p in coords),max(p.x for p in coords),max(p.y for p in coords)]})
checks=[{'name':'opposite camera pillar blocks A center at contact','pass':next(x for x in data if x['frame']==30 and x['actor']=='A' and x['camera'].startswith('Control'))['firstHit']=='Vertical landmark 0'},{'name':'same-side contact centers visible','pass':all(x['centerRayHitsOwnActor'] for x in data if x['frame']==30 and x['camera']=='02 Same-side contact')},{'name':'center-framing check fails to ensure full body containment','pass':any(not x['allBoundsWithinFrame'] for x in data if x['camera']=='02 Same-side contact')}]
(O/'visibility-probes.json').write_text(json.dumps({'probes':data,'initialHypotheses':checks,'hypothesisNote':'False values reject initial visual hypotheses; they are not silently converted into passed tests. Partial occlusion requires more than a center ray.','limit':'Torso-center/corner rays and projected object boxes; not full silhouette, per-pixel visibility or view-dependent shadow proof.'},indent=2),encoding='utf-8')
frames=O/'timeline';frames.mkdir(exist_ok=True)
s.render.resolution_x=640;s.render.resolution_y=360
for f in range(1,73):
 s.frame_set(f);s.render.filepath=str(frames/f'{f:03d}.png');bpy.ops.render.render(write_still=True)
print('VISIBILITY AND TIMELINE COMPLETE')
