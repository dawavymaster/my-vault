"""Disposable background Blender fixture: evaluated constraints, subframes, clock boundary.

Creates only files beneath the explicit output folder. Never load a production
scene. No Studio/Eclipse connection or compatibility assertion is made.
"""
import bpy
import datetime
import hashlib
import json
import math
from mathutils import Vector
from pathlib import Path
import struct
import sys

START=11;END=71
SAMPLES=[11,18,24,24.25,24.5,24.75,25,41,55,71]
OUT=Path(sys.argv[sys.argv.index('--')+1]).resolve()
if OUT.exists() and any(OUT.iterdir()):raise RuntimeError('Use a new empty output folder; existing evidence is never overwritten')
OUT.mkdir(parents=True,exist_ok=True)
checks=[];reports={};started=datetime.datetime.now(datetime.timezone.utc).isoformat()

def dump(name,data):
    (OUT/name).write_text(json.dumps(data,indent=2,allow_nan=False)+'\n',encoding='utf-8')

def check(name,condition,details=None):checks.append({'name':name,'passed':bool(condition),'details':details})

def set_frame(scene,frame):scene.frame_set(math.floor(frame),subframe=frame-math.floor(frame))

def make_empty(name,location=(0,0,0),parent=None):
    ob=bpy.data.objects.new(name,None);bpy.context.collection.objects.link(ob);ob.location=location;ob.parent=parent;return ob

def cube(name,location,scale,color,parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1,location=location);ob=bpy.context.object;ob.name=name;ob.scale=scale
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    ob.parent=parent
    mat=bpy.data.materials.new(name+'_Material');mat.diffuse_color=(*color,1);mat.use_nodes=True
    mat.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value=(*color,1)
    ob.data.materials.append(mat);return ob

def linear(ob):
    if ob.animation_data and ob.animation_data.action:
        for fc in ob.animation_data.action.fcurves:
            for key in fc.keyframe_points:key.interpolation='LINEAR'

def create_scene(multiplier=1,base=1):
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.frame_start=START*multiplier;s.frame_end=END*multiplier;s.render.fps=30*multiplier;s.render.fps_base=base
    root=make_empty('WitnessRoot',(3,-2,.5));root.rotation_euler.z=.35
    torso=cube('Torso',(0,0,3),(2,1,2),(.12,.5,.8),root)
    cube('Head',(0,0,4.6),(1,1,1),(.8,.7,.3),root)
    shoulder=make_empty('Shoulder',(1.5,0,3.8),root)
    cube('Arm',(0,0,-.7),(.8,.8,1.8),(.85,.25,.12),shoulder)
    cube('OtherArm',(-1.5,0,3),(.8,.8,1.8),(.3,.6,.8),root)
    cube('LeftLeg',(-.55,0,1.2),(.9,.9,1.6),(.15,.3,.65),root)
    cube('RightLeg',(.55,0,1.2),(.9,.9,1.6),(.15,.3,.65),root)
    target=make_empty('ConstraintTarget',(0,0,0),root)
    follower=cube('ConstrainedBlock',(8,0,0),(.5,.5,.5),(.2,.9,.35),root)
    con=follower.constraints.new('COPY_LOCATION');con.target=target;con.target_space='WORLD';con.owner_space='WORLD'
    pulse=make_empty('PulsePivot',(-2.8,0,1),root)
    cube('PulseBlock',(0,0,0),(.6,.6,.6),(.85,.1,.7),pulse)
    for frame,x,angle in [(11,3,.35),(41,4.5,.7),(71,6,1.05)]:
        root.location=(x,-2,.5);root.rotation_euler.z=angle;root.keyframe_insert('location',frame=frame*multiplier);root.keyframe_insert('rotation_euler',frame=frame*multiplier)
    for frame,angle in [(11,0),(24,-.3),(25,1.1),(41,.5),(71,0)]:
        shoulder.rotation_euler.x=angle;shoulder.keyframe_insert('rotation_euler',frame=frame*multiplier)
    for frame,x,y,z in [(11,-2.2,.2,3),(41,-2.2,1,3.8),(71,-2.2,.2,3)]:
        target.location=(x,y,z);target.keyframe_insert('location',frame=frame*multiplier)
    for frame,y in [(11,0),(24,0),(24.5,1),(25,0),(71,0)]:
        pulse.location=(-2.8,y,1);pulse.keyframe_insert('location',frame=frame*multiplier)
    for ob in (root,shoulder,target,pulse):linear(ob)
    return s

def geometry():
    dg=bpy.context.evaluated_depsgraph_get();result={}
    for ob in bpy.context.scene.objects:
        if ob.type!='MESH':continue
        evaluated=ob.evaluated_get(dg);mesh=evaluated.to_mesh()
        try:result[ob.name]=[list(evaluated.matrix_world@v.co) for v in mesh.vertices]
        finally:evaluated.to_mesh_clear()
    return result

def compare(a,b):
    result={}
    for name,points in a.items():
        if name not in b:result[name]=None;continue
        result[name]=max(max(min(math.dist(x,y) for y in b[name]) for x in points),max(min(math.dist(y,x) for x in points) for y in b[name]))
    return result

def max_error(rows,integer_only=False,omit_pulse=False):
    values=[]
    for r in rows:
        if integer_only and r['source_frame']!=int(r['source_frame']):continue
        for name,value in r['errors'].items():
            if omit_pulse and name=='PulseBlock':continue
            if value is None:return float('inf')
            values.append(value)
    return max(values,default=0)

def camera_and_render(scene,frame,name):
    set_frame(scene,frame)
    cam=bpy.data.objects.get('EvidenceCamera')
    if cam is None:
        data=bpy.data.cameras.new('EvidenceCamera');cam=bpy.data.objects.new('EvidenceCamera',data);scene.collection.objects.link(cam)
    cam.location=(12,-17,11);cam.rotation_euler=(Vector((3.5,-1.5,2.5))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.type='ORTHO';cam.data.ortho_scale=10
    scene.camera=cam;scene.render.engine='BLENDER_WORKBENCH';scene.render.resolution_x=640;scene.render.resolution_y=480;scene.render.resolution_percentage=100
    if scene.world is None:scene.world=bpy.data.worlds.new('EvidenceWorld')
    scene.display.shading.light='STUDIO';scene.display.shading.color_type='MATERIAL';scene.display.shading.show_shadows=True;scene.display.shading.show_cavity=True;scene.display.shading.background_type='WORLD';scene.world.color=(.035,.035,.035)
    scene.render.image_settings.file_format='PNG';scene.render.filepath=str(OUT/name);bpy.ops.render.render(write_still=True)

def read_glb(path):
    raw=path.read_bytes();magic,version,total=struct.unpack_from('<4sII',raw)
    if magic!=b'glTF' or version!=2 or total!=len(raw):raise ValueError('invalid GLB header')
    offset=12;doc=None;binary=None
    while offset<len(raw):
        size,kind=struct.unpack_from('<II',raw,offset);offset+=8;chunk=raw[offset:offset+size];offset+=size
        if kind==0x4E4F534A:doc=json.loads(chunk)
        elif kind==0x004E4942:binary=chunk
    inputs=[]
    for animation in doc.get('animations',[]):
        for sampler in animation['samplers']:
            accessor=doc['accessors'][sampler['input']]
            if accessor['componentType']!=5126 or accessor['type']!='SCALAR' or 'sparse' in accessor:raise ValueError('unexpected fixture time accessor')
            view=doc['bufferViews'][accessor['bufferView']];begin=view.get('byteOffset',0)+accessor.get('byteOffset',0);stride=view.get('byteStride',4)
            values=[struct.unpack_from('<f',binary,begin+i*stride)[0] for i in range(accessor['count'])]
            inputs.append({'count':len(values),'minimum_s':min(values),'maximum_s':max(values),'interpolation':sampler.get('interpolation','LINEAR')})
    return {'generator':doc.get('asset',{}).get('generator'),'animation_count':len(doc.get('animations',[])),'time_accessors':inputs,'maximum_seconds':max(x['maximum_s'] for x in inputs),'sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw)}

def run_case(name,multiplier,base):
    s=create_scene(multiplier,base);fps=s.render.fps;actual_base=s.render.fps_base
    before={}
    for f in SAMPLES:set_frame(s,f*multiplier);before[str(f)]=geometry()
    set_frame(s,41*multiplier);follower=bpy.data.objects['ConstrainedBlock'];raw=(follower.parent.matrix_world@follower.matrix_basis).translation;actual=follower.evaluated_get(bpy.context.evaluated_depsgraph_get()).matrix_world.translation
    constraint_gap=(actual-raw).length
    intended_seconds=bpy.utils.time_from_frame((END-START)*multiplier,fps=fps,fps_base=actual_base).total_seconds()
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT/(name+'-source.blend')))
    camera_and_render(s,24.5*multiplier,name+'-source-half.png')
    bpy.ops.object.select_all(action='DESELECT')
    for ob in s.objects:
        if ob.type in ('MESH','EMPTY'):ob.select_set(True)
    bpy.context.view_layer.objects.active=bpy.data.objects['WitnessRoot']
    kwargs={'filepath':str(OUT/(name+'.glb')),'export_format':'GLB','use_selection':True,'export_animations':True,'export_animation_mode':'SCENE','export_frame_range':True,'export_force_sampling':True,'export_frame_step':1,'export_yup':True,'export_bake_animation':True,'export_anim_slide_to_zero':True,'export_optimize_animation_size':False,'export_anim_scene_split_object':False}
    bpy.ops.export_scene.gltf(**kwargs);encoded=read_glb(OUT/(name+'.glb'))
    bpy.ops.wm.read_factory_settings(use_empty=True);dest=bpy.context.scene;dest.render.fps=fps;dest.render.fps_base=actual_base
    bpy.ops.import_scene.gltf(filepath=str(OUT/(name+'.glb')))
    rows=[]
    for f in SAMPLES:
        mapped=(f-START)*multiplier;set_frame(dest,mapped);rows.append({'source_frame':f,'destination_frame':mapped,'errors':compare(before[str(f)],geometry())})
    constraints_after=sum(len(ob.constraints) for ob in dest.objects)
    camera_and_render(dest,(24.5-START)*multiplier,name+'-destination-half.png')
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT/(name+'-destination.blend')))
    record={'case':name,'fps':fps,'fps_base':actual_base,'source_start_frame':START*multiplier,'source_end_frame':END*multiplier,'mapping':'destination_frame = source_frame - declared source origin; both use identical rate/base','intended_duration_seconds_via_blender_helper':intended_seconds,'encoded':encoded,'duration_error_seconds':encoded['maximum_seconds']-intended_seconds,'source_constraint_vs_raw_location_gap':constraint_gap,'destination_constraint_count':constraints_after,'comparisons':rows,'maximum_integer_error':max_error(rows,True),'maximum_all_sample_error':max_error(rows),'maximum_nonpulse_error':max_error(rows,omit_pulse=True),'export_settings':kwargs}
    dump(name+'-comparison.json',record);reports[name]=record

run_case('integer-rate',1,1)
run_case('fractional-rate',1,1.001)
run_case('dense-timebase',4,1)
a=reports['integer-rate'];b=reports['fractional-rate'];c=reports['dense-timebase']
check('installed Blender is 4.4.3',bpy.app.version_string=='4.4.3',bpy.app.version_string)
check('source constraint affects evaluated location',a['source_constraint_vs_raw_location_gap']>1,a['source_constraint_vs_raw_location_gap'])
check('baseline integer sample geometry survives',a['maximum_integer_error']<1e-4,a['maximum_integer_error'])
check('baseline subframe pulse loss is exposed',a['maximum_all_sample_error']>.5,a['maximum_all_sample_error'])
check('dense timebase reduces observed nonpulse subframe mismatch',a['maximum_nonpulse_error']>.001 and c['maximum_nonpulse_error']<a['maximum_nonpulse_error']/1000,{'baseline':a['maximum_nonpulse_error'],'dense':c['maximum_nonpulse_error']})
check('dense timebase preserves all declared quarter samples',c['maximum_all_sample_error']<1e-4,c['maximum_all_sample_error'])
check('integer-rate encoded seconds match helper',abs(a['duration_error_seconds'])<1e-5,a['duration_error_seconds'])
check('fractional matched roundtrip passes integer geometry',b['maximum_integer_error']<1e-4,b['maximum_integer_error'])
check('fractional encoded-seconds discrepancy is detected',abs(b['duration_error_seconds'])>.003,b['duration_error_seconds'])
check('dense timebase keeps intended seconds',abs(c['duration_error_seconds'])<1e-5,c['duration_error_seconds'])
check('constraints become baked representation',a['destination_constraint_count']==0,a['destination_constraint_count'])
check('each export contains one merged animation',all(r['encoded']['animation_count']==1 for r in reports.values()),{k:r['encoded']['animation_count'] for k,r in reports.items()})
source_paths=[Path(bpy.utils.system_resource('SCRIPTS'))/'modules/bpy/utils/__init__.py',Path(bpy.utils.system_resource('SCRIPTS'))/'addons_core/io_scene_gltf2/__init__.py',Path(bpy.utils.system_resource('SCRIPTS'))/'addons_core/io_scene_gltf2/blender/exp/animation/keyframes.py',Path(bpy.utils.system_resource('SCRIPTS'))/'addons_core/io_scene_gltf2/blender/exp/animation/sampled/object/sampler.py',Path(bpy.utils.system_resource('SCRIPTS'))/'addons_core/io_scene_gltf2/blender/imp/animation_node.py']
receipt={'scope':'disposable background Blender4.4.3 to GLB to Blender4.4.3 only','started_utc':started,'finished_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'blender_version':bpy.app.version_string,'build_hash':bpy.app.build_hash.decode(),'binary':bpy.app.binary_path,'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'source_files':[{'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in source_paths],'checks':checks,'passed':sum(x['passed'] for x in checks),'total':len(checks),'success':all(x['passed'] for x in checks),'limits':['Not an actual Roblox R6 rig or production action.','No Studio or Eclipse operation.','Sampled geometry does not prove continuous artistic quality.','Observed timing discrepancy applies to this installed exporter route and fixture.','Constraint evaluation is baked; editable constraint semantics are not retained.']}
dump('results.json',receipt)
print(json.dumps({'result_file':str(OUT/'results.json'),'passed':receipt['passed'],'total':receipt['total'],'success':receipt['success']}))
if not receipt['success']:raise RuntimeError('Fixture expectations failed; inspect results without changing accepted evidence')
