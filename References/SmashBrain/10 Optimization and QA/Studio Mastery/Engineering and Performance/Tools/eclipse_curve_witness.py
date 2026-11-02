"""Isolated Blender scalar curve serialization checks; no addon or transport."""
import ast,bpy,datetime,hashlib,json,math,sys,types
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
SOURCE=ROOT/'Tools'/'BridgeEvidence'/'session005-source'
OUTPUT=ROOT/'Records'/'session005-curve-witness.json'
if OUTPUT.exists():raise RuntimeError('Preserve existing receipt')
started=datetime.datetime.now(datetime.timezone.utc).isoformat()
def functions(file,extra):
    p=SOURCE/file;tree=ast.parse(p.read_text(encoding='utf-8'));mod=types.ModuleType(file.removesuffix('.py'))
    mod.__dict__.update({'bpy':bpy,'math':math,**extra});selected=[n for n in tree.body if isinstance(n,ast.FunctionDef)]
    exec(compile(ast.Module(body=selected,type_ignores=[]),str(p),'exec'),mod.__dict__)
    return mod
authored=functions('authored.py',{})
interpolation=functions('interpolation.py',{'authored':authored})
bpy.ops.wm.read_factory_settings(use_empty=True)
data=bpy.data.cameras.new('CurveCamera');cam=bpy.data.objects.new('CurveCamera',data);bpy.context.collection.objects.link(cam)
for f,v in [(0,0),(10,1)]:cam.location.x=v;cam.keyframe_insert('location',index=0,frame=f)
curve=authored.action_curves(cam.animation_data.action,cam.animation_data.action_slot)[0]
a,b=curve.keyframe_points
for key in (a,b):key.interpolation='BEZIER';key.handle_left_type='FREE';key.handle_right_type='FREE'
a.handle_right=(9,5);b.handle_left=(1,-3);curve.update()

def bezier(points,t):
    u=1-t
    return tuple(u*u*u*points[0][i]+3*u*u*t*points[1][i]+3*u*t*t*points[2][i]+t*t*t*points[3][i] for i in range(2))
def evaluate_record(record,start,finish,ratio,x):
    points=[(start*ratio,record['start']),record['left'],record['right'],(finish*ratio,record['finish'])]
    lo,hi=0.,1.
    for _ in range(70):
        mid=(lo+hi)/2
        if bezier(points,mid)[0]<x:lo=mid
        else:hi=mid
    return bezier(points,(lo+hi)/2)[1]
cases=[];checks=[]
for name,start,finish,ratio in [('crossing-handles',0,10,1),('clipped-crossing',2,8,1),('retimed-clipped',2,8,2.5)]:
    record=interpolation.segment(curve,start,finish,ratio)
    samples=[]
    for fraction in [0,.1,.23,.4,.5,.61,.8,.93,1]:
        frame=start+(finish-start)*fraction;source=float(curve.evaluate(frame));destination=evaluate_record(record,start,finish,ratio,frame*ratio)
        samples.append({'source_frame':frame,'destination_frame':frame*ratio,'source_value':source,'reconstructed_value':destination,'absolute_error':abs(source-destination)})
    maximum=max(s['absolute_error'] for s in samples)
    cases.append({'name':name,'record':record,'samples':samples,'maximum_error':maximum})
    checks.append({'name':name+' preserves tested scalar values','passed':maximum<1e-4,'maximum_error':maximum})
curve.keyframe_points.insert(5,2);curve.update()
checks.append({'name':'segment spanning another authored key returns no single-segment representation','passed':interpolation.segment(curve,2,8,1) is None})
pair={'rig':'curve-fixture','object':cam.name,'kind':'camera','units':1,'tracks':[]}
base=interpolation.collect([pair],[0,5,10],[0,5,10],1)[pair['rig']]
checks.append({'name':'ordinary active action provides evaluated values and segments','passed':bool(base) and all('values' in r and 'segments' in r for r in base)})
modifier=curve.modifiers.new('CYCLES')
modified=interpolation.collect([pair],[0,5,10],[0,5,10],1)[pair['rig']]
checks.append({'name':'active curve modifier disables exact values and segments metadata','passed':bool(modified) and all('values' not in r and 'segments' not in r for r in modified)})
curve.modifiers.remove(modifier)
action=cam.animation_data.action;slot=cam.animation_data.action_slot
track=cam.animation_data.nla_tracks.new();strip=track.strips.new('CurveStrip',100,action);strip.action_slot=slot
cam.animation_data.action=None;cam.animation_data.use_nla=True
nla=interpolation.collect([pair],[100,105,110],[100,105,110],1)[pair['rig']]
checks.append({'name':'NLA records retain timing while omitting exact segment metadata','passed':bool(nla) and all(r['timing'] is not None and 'values' not in r and 'segments' not in r for r in nla)})
result={'scope':'Actual Blender FCurve evaluation versus original independent cubic reconstruction of selected companion scalar metadata; no Eclipse destination','started_utc':started,'finished_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'blender_version':bpy.app.version_string,'build_hash':bpy.app.build_hash.decode(),'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'sources':[{'file':name,'sha256':hashlib.sha256((SOURCE/name).read_bytes()).hexdigest()} for name in ['authored.py','interpolation.py']],'cases':cases,'checks':checks,'passed':sum(c['passed'] for c in checks),'total':len(checks),'success':all(c['passed'] for c in checks),'limits':['Scalar Bezier source-function fixture only.','No full pose, quaternion, arbitrary driver or destination consumer equivalence.','Curve metadata flags are not automatic approval of playback.','No source module registration or installed addon change.']}
OUTPUT.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n',encoding='utf-8')
print(json.dumps({'passed':result['passed'],'total':result['total'],'success':result['success'],'maximum_errors':[c['maximum_error'] for c in cases]},indent=2))
if not result['success']:raise RuntimeError('Curve witness expectation failed')
