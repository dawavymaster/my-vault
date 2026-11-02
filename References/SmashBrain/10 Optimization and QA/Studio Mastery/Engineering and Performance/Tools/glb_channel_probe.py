"""Bounded read-only inspection of this campaign's known GLB rotation channel.

This is not a general untrusted-file importer or a replacement glTF player.
"""
import datetime as dt,hashlib,json,math,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
FILE=ROOT/'Tools'/'BlenderEvidence'/'session004-v3'/'integer-rate.glb'
PROBE=ROOT/'Records'/'session004-rotation-probe.json'
OUTPUT=ROOT/'Records'/'session004-glb-channel-probe.json'
if OUTPUT.exists():raise RuntimeError('Receipt exists; use a separately versioned probe')
raw=FILE.read_bytes()
assert len(raw)<1_000_000 and struct.unpack_from('<4sII',raw)==(b'glTF',2,len(raw))
offset=12;doc=None;binary=None
while offset<len(raw):
    length,kind=struct.unpack_from('<II',raw,offset);offset+=8
    if offset+length>len(raw):raise ValueError('Chunk exceeds file')
    chunk=raw[offset:offset+length];offset+=length
    if kind==0x4e4f534a:doc=json.loads(chunk)
    elif kind==0x004e4942:binary=chunk
def values(index,width):
    a=doc['accessors'][index];v=doc['bufferViews'][a['bufferView']]
    assert a['componentType']==5126 and a['type']=={1:'SCALAR',4:'VEC4'}[width]
    assert 'sparse' not in a and v.get('buffer',0)==0 and a['count']<1000
    first=v.get('byteOffset',0)+a.get('byteOffset',0);stride=v.get('byteStride',width*4)
    assert first+(a['count']-1)*stride+width*4<=len(binary)
    out=[struct.unpack_from('<'+'f'*width,binary,first+i*stride) for i in range(a['count'])]
    assert all(math.isfinite(x) for row in out for x in row)
    return out
channels=[a['samplers'][c['sampler']] for a in doc['animations'] for c in a['channels'] if doc['nodes'][c['target']['node']]['name']=='Shoulder' and c['target']['path']=='rotation']
assert len(channels)==1
sampler=channels[0];times=[r[0] for r in values(sampler['input'],1)];rotations=values(sampler['output'],4)
assert len(times)==len(rotations) and all(a<b for a,b in zip(times,times[1:]))
def normalize(v):
    norm=math.sqrt(sum(x*x for x in v));assert norm>1e-12
    return tuple(x/norm for x in v)
def distance(a,b):return min(math.dist(a,b),math.dist(a,[-x for x in b]))
def control(q0,q1,t,spherical):
    q0=normalize(q0);q1=normalize(q1);dot=sum(a*b for a,b in zip(q0,q1))
    if dot<0:q1=tuple(-x for x in q1);dot=-dot
    if not spherical or dot>.999999:return normalize([(1-t)*a+t*b for a,b in zip(q0,q1)])
    angle=math.acos(max(-1,min(1,dot)));s=math.sin(angle)
    return normalize([(math.sin((1-t)*angle)*a+math.sin(t*angle)*b)/s for a,b in zip(q0,q1)])
# Fixture rotates around local X only. Blender Z-up to glTF Y-up rotates about X,
# so this particular local axis remains X; this is not a general basis mapping.
indices=[min(range(len(times)),key=lambda i:abs(times[i]-t)) for t in (13/30,14/30)]
i,j=indices;q0=rotations[i];q1=rotations[j]
expected0=(math.sin(-.3/2),0,0,math.cos(-.3/2));expected1=(math.sin(1.1/2),0,0,math.cos(1.1/2))
prior=json.loads(PROBE.read_text());rows=[]
for row in prior['rows']:
    t=row['source_frame']-24;slerp=control(q0,q1,t,True);nlerp=control(q0,q1,t,False)
    source_angle=row['source_angle_radians'];destination_angle=row['destination_angle_radians']
    source=(math.sin(source_angle/2),0,0,math.cos(source_angle/2));destination=(math.sin(destination_angle/2),0,0,math.cos(destination_angle/2))
    rows.append({'source_frame':row['source_frame'],'decoded_slerp_vs_observed_source':distance(slerp,source),'decoded_nlerp_vs_observed_destination':distance(nlerp,destination),'decoded_slerp_vs_observed_destination':distance(slerp,destination)})
checks=[{'name':'actual channel is LINEAR with declared bracketing times','passed':sampler.get('interpolation')=='LINEAR' and abs(times[i]-13/30)<1e-7 and abs(times[j]-14/30)<1e-7}, {'name':'actual encoded endpoints match known single-axis source','passed':distance(q0,expected0)<1e-6 and distance(q1,expected1)<1e-6}, {'name':'decoded spherical controls match observed source quarter samples','passed':all(r['decoded_slerp_vs_observed_source']<1e-6 for r in rows)}, {'name':'decoded normalized component controls match observed destination','passed':all(r['decoded_nlerp_vs_observed_destination']<1e-6 for r in rows)}]
result={'scope':'read-only binary-channel evidence for known fixture; Python stdlib, no engine execution','observed_utc':dt.datetime.now(dt.timezone.utc).isoformat(),'input_glb_sha256':hashlib.sha256(raw).hexdigest(),'input_probe_sha256':hashlib.sha256(PROBE.read_bytes()).hexdigest(),'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'node':'Shoulder','interpolation':sampler.get('interpolation'),'times_seconds':[times[i],times[j]],'endpoints_xyzw':[q0,q1],'rows':rows,'checks':checks,'passed':sum(c['passed'] for c in checks),'total':len(checks),'success':all(c['passed'] for c in checks),'limits':['Only this single-axis fixture; no general Euler equivalence.','Interpolation spec allows approximations; this is measured fidelity evidence, not a universal conformance verdict.','Control uses declared interval fractions; quantized times are separately checked.']}
OUTPUT.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))
if not result['success']:raise RuntimeError('Channel probe assertion failed')
