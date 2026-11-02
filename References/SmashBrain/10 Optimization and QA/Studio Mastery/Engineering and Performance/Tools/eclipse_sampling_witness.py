"""Execute reviewed companion functions only in disposable background Blender.

No addon registration, transport/server, credentials, Studio or interactive scene.
Upstream code is AST-selected; module top-level statements are never executed.
"""
import ast,bpy,datetime,hashlib,json,math,sys,time,types
from mathutils import Matrix,Vector
from pathlib import Path
BASE=Path(__file__).resolve().parent
SOURCE=BASE/'BridgeEvidence'/'session005-source'
OUT=BASE/'BridgeEvidence'/'session005-v2'
if OUT.exists():raise RuntimeError('Use a fresh versioned folder; existing receipts are preserved')
OUT.mkdir(parents=True)
started=datetime.datetime.now(datetime.timezone.utc).isoformat()
package=types.ModuleType('smash_isolated_bridge');package.__path__=[];sys.modules[package.__name__]=package
source_receipts=[]
def load(name,names=None,extra=None):
    path=SOURCE/(name+'.py');data=path.read_bytes();tree=ast.parse(data,filename=str(path))
    selected=[node for node in tree.body if isinstance(node,(ast.FunctionDef,ast.AsyncFunctionDef)) and (names is None or node.name in names)]
    module=types.ModuleType(package.__name__+'.'+name);module.__package__=package.__name__
    module.__dict__.update({'bpy':bpy,'math':math,'time':time,'json':json,'hashlib':hashlib,'Matrix':Matrix,'Vector':Vector,**(extra or {})})
    sys.modules[module.__name__]=module;setattr(package,name,module)
    exec(compile(ast.Module(body=selected,type_ignores=[]),str(path),'exec'),module.__dict__)
    source_receipts.append({'file':name+'.py','sha256':hashlib.sha256(data).hexdigest(),'executed_function_definitions':[n.name for n in selected],'top_level_executed':False})
    return module
transforms=load('transforms',extra={'AXES':Matrix(((1,0,0,0),(0,0,1,0),(0,-1,0,0),(0,0,0,1)))})
authored=load('authored',extra={'normalized':transforms.normalized})
interpolation=load('interpolation',extra={'authored':authored})
engine=load('engine',{'curves','digest','queue_bake','step_bake'}, {'transforms':transforms,'authored':authored,'interpolation':interpolation})
checks=[];cases={}
def check(name,passed,details=None):checks.append({'name':name,'passed':bool(passed),'details':details})
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True);scene=bpy.context.scene;scene.render.fps=30;scene.render.fps_base=1
    scene.frame_start=11;scene.frame_end=71
    data=bpy.data.cameras.new('OutputCamera');cam=bpy.data.objects.new('OutputCamera',data);scene.collection.objects.link(cam)
    pair={'rig':'fixture-camera','object':cam.name,'kind':'camera','units':1,'tracks':[]}
    engine.__dict__.update({'session':'synthetic-offline-session','manifest':{'fps':30},'pairs':[pair],'job':None,'take':None,'revision':0,'last_digest':None})
    return scene,cam,pair
def keys(obj,values):
    for frame,x in values:obj.location.x=x;obj.keyframe_insert('location',index=0,frame=frame)
    for curve in authored.action_curves(obj.animation_data.action,obj.animation_data.action_slot):
        for k in curve.keyframe_points:k.interpolation='LINEAR'
def bake(scene):
    scene.frame_set(77,subframe=.25);before=scene.frame_current+scene.frame_subframe
    engine.queue_bake(True);initial={key:engine.job[key] for key in ['positions','samples','fps','source_fps']};ticks=[];restores=[]
    while engine.job is not None:
        if len(ticks)>10000:raise RuntimeError('Fixture exceeded bounded tick limit')
        now=time.perf_counter();engine.step_bake();ticks.append(time.perf_counter()-now);restores.append(abs(scene.frame_current+scene.frame_subframe-before)<1e-6)
    return engine.take,initial,ticks,restores

# Control: quarter-grid midpoint refinement sees a pulse at one eighth of a frame.
scene,cam,pair=reset();keys(cam,[(11,0),(24,0),(24.125,1),(24.25,0),(71,0)])
take,initial,ticks,restores=bake(scene)
sampled_peak=max(f['rigs'][0]['camera'][0] for f in take['frames'])
cases['midpoint-pulse']={'authored_frames':authored.frames(pair),'initial':initial,'output_frame_count':len(take['frames']),'sampled_peak_x':sampled_peak,'tick_seconds':ticks,'playhead_restored_each_tick':all(restores)}
check('refinement detects midpoint pulse',sampled_peak>.99,sampled_peak)
check('sampling restores playhead on every tick',all(restores),len(restores))

# Negative control: authored 1/16 event falls between sampled endpoints/midpoint.
scene,cam,pair=reset();keys(cam,[(11,0),(24,0),(24.0625,1),(24.125,0),(71,0)])
raw_frames=authored.frames(pair);take,initial,ticks,restores=bake(scene)
sampled_peak=max(f['rigs'][0]['camera'][0] for f in take['frames'])
curve_keys=[k['frame'] for c in take['curves'][pair['rig']] for k in c['keys']]
cases['off-grid-pulse']={'authored_frames':raw_frames,'initial':initial,'output_frame_count':len(take['frames']),'sampled_peak_x':sampled_peak,'raw_curve_key_frames':curve_keys,'tick_seconds':ticks,'playhead_restored_each_tick':all(restores),'destination_curve_consumption':'not tested'}
check('raw authored fractional pulse exists',24.0625 in raw_frames,raw_frames)
check('rounded take positions collapse narrow pulse',24.0625 not in initial['positions'] and 24.125 not in initial['positions'],initial['positions'])
check('sampled transforms miss off-grid pulse',sampled_peak<1e-6,sampled_peak)
check('curve payload still retains fractional pulse key',24.0625 in curve_keys,curve_keys)
(OUT/'off-grid-take.json').write_text(json.dumps(take,indent=2,allow_nan=False)+'\n',encoding='utf-8')

# Driver expression moves the evaluated camera but provides no authored key time.
scene,cam,pair=reset();driver=cam.driver_add('location',0);driver.driver.expression='sin(frame * 0.1)'
scene.frame_set(10);driver_value=cam.evaluated_get(bpy.context.evaluated_depsgraph_get()).matrix_world.translation.x
frames=authored.frames(pair);take,initial,ticks,restores=bake(scene)
cases['driver-only']={'authored_frames':frames,'evaluated_frame10_x':driver_value,'initial':initial,'output_frame_count':len(take['frames']),'scene_range':[scene.frame_start,scene.frame_end],'curves':take['curves']}
check('driver-only scene genuinely moves',abs(driver_value)>.8,driver_value)
check('driver-only export sampling has only frame zero',frames==[] and [f['frame'] for f in take['frames']]==[0],cases['driver-only'])

# Actual Blender NLA reverse/repeat settings, not a reimplementation of the mapping.
scene,cam,pair=reset();keys(cam,[(1,0),(4,1),(11,0)])
action=cam.animation_data.action;slot=cam.animation_data.action_slot
track=cam.animation_data.nla_tracks.new();strip=track.strips.new('RepeatReverse',100,action);strip.action_slot=slot
strip.action_frame_start=1;strip.action_frame_end=11;strip.scale=2;strip.repeat=2;strip.use_reverse=True
cam.animation_data.action=None;cam.animation_data.use_nla=True
nla_frames=authored.frames(pair);cases['nla-reverse-repeat']={'frames':nla_frames,'strip_start':strip.frame_start,'strip_end':strip.frame_end,'scale':strip.scale,'repeat':strip.repeat,'reverse':strip.use_reverse}
check('reversed repeated NLA authors mapped scene times',nla_frames==[100,114,120,134,140],cases['nla-reverse-repeat'])

# Cache signature is intentionally tested against evaluated camera changes.
scene,cam,pair=reset();keys(cam,[(11,0),(71,2)]);scene.frame_set(41)
before_digest=engine.digest();before=transforms.sample(pair,scene,bpy.context.evaluated_depsgraph_get())
cam.data.lens*=1.5;bpy.context.view_layer.update();after_digest=engine.digest();after=transforms.sample(pair,scene,bpy.context.evaluated_depsgraph_get())
cases['static-lens-digest']={'digest_before':before_digest,'digest_after':after_digest,'fov_before':before['fov'],'fov_after':after['fov']}
check('static lens change alters evaluated FOV',abs(before['fov']-after['fov'])>1,cases['static-lens-digest'])
check('digest does not include static lens setting',before_digest==after_digest)
before_digest=engine.digest();scene.render.resolution_x+=10;after_digest=engine.digest()
check('digest positive control sees output width change',before_digest!=after_digest)

# Lifecycle failure controls: superseded jobs and exceptions must not leave playheads moved.
scene,cam,pair=reset();keys(cam,[(11,0),(71,2)]);scene.frame_set(77,subframe=.25)
engine.queue_bake(True);engine.session='new-synthetic-session';engine.step_bake()
check('superseded session discards pending job',engine.job is None and engine.take is None)
check('superseded session leaves playhead unchanged',abs(scene.frame_current+scene.frame_subframe-77.25)<1e-6)
scene,cam,pair=reset();keys(cam,[(11,0),(71,2)]);scene.frame_set(77,subframe=.25);engine.queue_bake(True)
original_sample=transforms.sample
def injected_failure(*args):raise RuntimeError('synthetic sample failure')
transforms.sample=injected_failure
try:
    engine.step_bake();raised=False
except RuntimeError as error:raised=str(error)=='synthetic sample failure'
finally:transforms.sample=original_sample
check('sampling exception is propagated and clears job',raised and engine.job is None)
check('sampling exception restores playhead',abs(scene.frame_current+scene.frame_subframe-77.25)<1e-6)

result={'scope':'AST-selected author functions executed in isolated background Blender; no package registration, transport, credentials or destination Eclipse','started_utc':started,'finished_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'version':bpy.app.version_string,'build_hash':bpy.app.build_hash.decode(),'source_ref':'v1.5.16','resolved_commit':'7a55be9f5cd29d6279c1fd65e05ae5777ee18c41','sources':source_receipts,'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'clocks':{name:vars(time.get_clock_info(name)) for name in ['monotonic','perf_counter']},'tick_measurement':'perf_counter; upstream scheduling still uses its original monotonic clock','cases':cases,'checks':checks,'passed':sum(c['passed'] for c in checks),'total':len(checks),'success':all(c['passed'] for c in checks),'limits':['Source-function witness only, not installed plugin or end-to-end transport.','Custom take includes curve metadata; missing sampled pulse does not prove destination loses it.','Static digest omission does not prove every live update or manual export is stale.','Tiny fixture tick times do not establish production speed or frame-budget guarantees.','No actual character, animation quality or performance approval.']}
(OUT/'results.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n',encoding='utf-8')
print(json.dumps({'passed':result['passed'],'total':result['total'],'success':result['success'],'cases':{k:v for k,v in cases.items() if k not in ['midpoint-pulse','off-grid-pulse']}},indent=2))
if not result['success']:raise RuntimeError('Witness expectation failed; retain evidence')
