"""Run only in a separate Blender --background --factory-startup process."""
from pathlib import Path
import sys, json, time, datetime, hashlib
import bpy
from mathutils import Vector

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from motion_spec import SPEC, state, run_tests, digest

START=datetime.datetime.now(datetime.timezone.utc).isoformat()
tic=time.monotonic()
# This process is factory-started and isolated. No existing scene is loaded.
for obj in list(bpy.data.objects):
    bpy.data.objects.remove(obj,do_unlink=True)
scene=bpy.context.scene
scene.render.engine='CYCLES'
scene.cycles.device='CPU'
scene.cycles.samples=8
scene.cycles.use_denoising=False
scene.render.resolution_x=480
scene.render.resolution_y=300
scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG'
scene.render.image_settings.color_mode='RGBA'
scene.render.fps=12
scene.frame_start=1
scene.frame_end=16
scene.view_settings.view_transform='AgX'
scene.world.color=(.045,.055,.075)
world=scene.world
world.use_nodes=True
world.node_tree.nodes['Background'].inputs['Color'].default_value=(.018,.024,.04,1)
world.node_tree.nodes['Background'].inputs['Strength'].default_value=.3

def material(name,color,emission=0):
    mat=bpy.data.materials.new(name);mat.diffuse_color=(*color,1);mat.use_nodes=True
    nodes=mat.node_tree.nodes;nodes.clear()
    output=nodes.new('ShaderNodeOutputMaterial')
    if emission:
        shader=nodes.new('ShaderNodeEmission');shader.inputs['Color'].default_value=(*color,1);shader.inputs['Strength'].default_value=emission
    else:
        shader=nodes.new('ShaderNodeBsdfPrincipled');shader.inputs['Base Color'].default_value=(*color,1);shader.inputs['Roughness'].default_value=.7
    mat.node_tree.links.new(shader.outputs[0],output.inputs['Surface'])
    return mat

body_mat=material('LAB_EnergyBody',(0.04,.72,.2),1.4)
edge_mat=material('LAB_Core',(.5,1,.66),4)
floor_mat=material('LAB_Floor',(.027,.038,.055))
anchor_mat=material('LAB_Anchors',(.2,.25,.3))
grid_mat=material('LAB_Grid',(.1,.16,.2),.55)

def mesh_object(name,verts,faces,mat):
    mesh=bpy.data.meshes.new(name+'Mesh');mesh.from_pydata(verts,[],faces);mesh.update()
    obj=bpy.data.objects.new(name,mesh);scene.collection.objects.link(obj);obj.data.materials.append(mat)
    return obj

mesh_object('LAB_Floor',[(-7,-5,0),(7,-5,0),(7,5,0),(-7,5,0)],[(0,1,2,3)],floor_mat)
def polycurve(name,points,radius,mat):
    curve=bpy.data.curves.new(name+'Curve','CURVE');curve.dimensions='3D';curve.resolution_u=1;curve.bevel_depth=radius;curve.bevel_resolution=2
    spline=curve.splines.new('POLY');spline.points.add(len(points)-1)
    for point,co in zip(spline.points,points): point.co=(*co,1)
    obj=bpy.data.objects.new(name,curve);scene.collection.objects.link(obj);curve.materials.append(mat)
    return obj
for x in range(-5,6):polycurve('LAB_GridX'+str(x),[(x,-3,.006),(x,3,.006)],.004,grid_mat)
for y in range(-3,4):polycurve('LAB_GridY'+str(y),[(-5,y,.006),(5,y,.006)],.004,grid_mat)
for name,co in [('Source',SPEC['source']),('Target',SPEC['target'])]:
    polycurve('LAB_'+name+'Post',[(co[0],co[1],0),co],.055,anchor_mat)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=.10,location=co)
    obj=bpy.context.object;obj.name='LAB_'+name+'Anchor';obj.data.materials.append(anchor_mat)

camera_data=bpy.data.cameras.new('LAB_FixedCamera');camera=bpy.data.objects.new('LAB_FixedCamera',camera_data);scene.collection.objects.link(camera)
camera.location=(5.5,-8.5,4.5);target=Vector((0,0,1.45));camera.rotation_euler=(target-camera.location).to_track_quat('-Z','Y').to_euler()
camera.data.type='ORTHO';camera.data.ortho_scale=6.3;scene.camera=camera
light_data=bpy.data.lights.new('LAB_Key','AREA');light=bpy.data.objects.new('LAB_Key',light_data);scene.collection.objects.link(light)
light.location=(0,-2,6);light.rotation_euler=(Vector((0,0,1))-light.location).to_track_quat('-Z','Y').to_euler();light.data.energy=280;light.data.shape='DISK';light.data.size=5

objects=[]
faces=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(SPEC['sampleCount']-1)]
for identity in SPEC['ribbonIds']:
    st=state(.5,'ease-in-out',identity)
    ribbon=mesh_object('LAB_'+identity,st['vertices'],faces,body_mat)
    spine=polycurve('LAB_'+identity+'_Core',st['points'],.012 if identity=='arc-primary' else .006,edge_mat)
    objects.append((identity,ribbon,spine))

def apply_time(t,variant):
    states=[]
    for identity,ribbon,spine in objects:
        st=state(t,variant,identity);states.append(st)
        for vertex,co in zip(ribbon.data.vertices,st['vertices']):vertex.co=co
        ribbon.data.update()
        for point,co in zip(spine.data.splines[0].points,st['points']):point.co=(*co,1)
        spine.data.bevel_depth=(.012 if identity=='arc-primary' else .006)*st['envelope']
        ribbon.hide_render=spine.hide_render=not st['visible']
        ribbon.hide_viewport=spine.hide_viewport=not st['visible']
    bpy.context.view_layer.update()
    return states

tests=run_tests()
assert tests['passed']==tests['total']
(ROOT/'numeric-tests.json').write_text(json.dumps(tests,indent=2),encoding='utf-8')
(ROOT/'motion-manifest.json').write_text(json.dumps(SPEC,indent=2),encoding='utf-8')
# Store editable source text inside the isolated blend as well as on disk.
for file in ['motion_spec.py','build_and_render.py']:
    block=bpy.data.texts.new(file);block.write((ROOT/file).read_text(encoding='utf-8'))
scene['lab_scope']='Offline procedural study; frame sequence is script-evaluated, no baked animation or Roblox runtime effect.'
scene['lab_manifest']=json.dumps(SPEC)
apply_time(.625,'ease-in-out')
bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/'energy_arc_study.blend'))
render_rows=[]
for variant in SPEC['variants']:
    folder=ROOT/'frames'/variant;folder.mkdir(parents=True,exist_ok=True)
    for i,t in enumerate(SPEC['frameTimesSeconds']):
        scene.frame_set(i+1);states=apply_time(t,variant)
        path=folder/f'{i:03d}.png';scene.render.filepath=str(path)
        frame_start=time.monotonic();bpy.ops.render.render(write_still=True)
        render_rows.append({'variant':variant,'index':i,'timeSeconds':t,'path':str(path.relative_to(ROOT)),
                            'durationSeconds':time.monotonic()-frame_start,'numericStateHash':digest(states),
                            'fileSha256':hashlib.sha256(path.read_bytes()).hexdigest(),'bytes':path.stat().st_size})
        print('LAB_FRAME',variant,i,t,flush=True)
report={'startedUtc':START,'endedUtc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'elapsedSeconds':time.monotonic()-tic,
        'blenderVersion':bpy.app.version_string,'blenderBuildHash':bpy.app.build_hash.decode(),
        'engine':scene.render.engine,'device':scene.cycles.device,'samples':scene.cycles.samples,'resolution':[480,300],
        'camera':{'position':list(camera.location),'orthographicScale':camera.data.ortho_scale,'target':list(target)},
        'variantCount':3,'framesPerVariant':16,'renderedFrames':len(render_rows),'renders':render_rows,
        'objectCount':len(bpy.data.objects),'ribbonVerticesPerObject':len(objects[0][1].data.vertices),
        'ribbonFacesPerObject':len(objects[0][1].data.polygons),'meshValidationNeededCorrection':[o[1].data.validate() for o in objects],
        'limits':['No live Blender file opened or mutated','No Roblox or Forge execution','Single fixed orthographic camera','No alpha or texture asset','8-sample CPU Cycles render, no denoise','Timing is script-evaluated; saved blend is a representative still, not baked animation','Numeric repeatability does not guarantee bit-identical renders across systems']}
(ROOT/'render-results.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print('LAB_COMPLETE',len(render_rows),report['elapsedSeconds'],flush=True)
