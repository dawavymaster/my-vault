"""Read only saved disposable fixture scenes in a separate background Blender process."""
import bpy,datetime,hashlib,json,math,sys
from mathutils import Quaternion
from pathlib import Path
HERE=Path(__file__).resolve().parent
DATA=HERE/'BlenderEvidence'/'session004-v3'
OUT=HERE.parent/'Records'/'session004-rotation-probe.json'
if OUT.exists():raise RuntimeError('Do not overwrite a prior probe receipt')
start=datetime.datetime.now(datetime.timezone.utc).isoformat()
def sample(path,origin):
    bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False,use_scripts=False)
    s=bpy.context.scene;rows={}
    for f in [24,24.25,24.5,24.75,25]:
        t=f-origin;s.frame_set(math.floor(t),subframe=t-math.floor(t))
        ob=bpy.data.objects['Shoulder'];q=ob.matrix_basis.to_quaternion().normalized()
        rows[str(f)]={'quaternion_wxyz':list(q),'rotation_mode':ob.rotation_mode,'local_x_angle':q.to_euler('XYZ').x}
    return rows
source=sample(DATA/'integer-rate-source.blend',0)
destination=sample(DATA/'integer-rate-destination.blend',11)
def distance(a,b):return min(math.dist(a,b),math.dist(a,[-x for x in b]))
q0=Quaternion(source['24']['quaternion_wxyz']);q1=Quaternion(source['25']['quaternion_wxyz'])
rows=[]
for f in [24.25,24.5,24.75]:
    t=f-24;q1signed=q1.copy()
    if q0.dot(q1signed)<0:q1signed.negate()
    nlerp=Quaternion(tuple((1-t)*a+t*b for a,b in zip(q0,q1signed))).normalized()
    slerp=q0.slerp(q1signed,t)
    src=source[str(f)]['quaternion_wxyz'];dst=destination[str(f)]['quaternion_wxyz']
    rows.append({'source_frame':f,'destination_frame':f-11,'source_angle_radians':source[str(f)]['local_x_angle'],'destination_angle_radians':destination[str(f)]['local_x_angle'],'source_to_slerp_component_error':distance(src,slerp),'destination_to_nlerp_component_error':distance(dst,nlerp),'source_to_destination_component_error':distance(src,dst)})
checks=[{'name':'source quarter samples match same-axis slerp control','passed':all(r['source_to_slerp_component_error']<1e-6 for r in rows)}, {'name':'destination samples match normalized component interpolation','passed':all(r['destination_to_nlerp_component_error']<1e-6 for r in rows)}, {'name':'midpoint agreement conceals quarter disagreement','passed':rows[1]['source_to_destination_component_error']<1e-6 and rows[0]['source_to_destination_component_error']>.001 and rows[2]['source_to_destination_component_error']>.001}]
result={'scope':'saved synthetic Blender4.4.3 scenes only; single-axis local shoulder rotation','started_utc':start,'finished_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'blender_version':bpy.app.version_string,'build_hash':bpy.app.build_hash.decode(),'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'inputs':[{'file':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in [DATA/'integer-rate-source.blend',DATA/'integer-rate-destination.blend']],'source_rotation_mode':source['24']['rotation_mode'],'destination_rotation_mode':destination['24']['rotation_mode'],'rows':rows,'checks':checks,'passed':sum(c['passed'] for c in checks),'total':len(checks),'success':all(c['passed'] for c in checks),'limits':['No arbitrary multi-axis rotation equivalence claim.','No modification or save of input scenes.','No Studio or Eclipse operation.','Component metric is sign-aware quaternion distance, not degrees or spatial distance.']}
OUT.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))
if not result['success']:raise RuntimeError('Probe assertion failed')
