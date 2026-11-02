"""Original offline summaries of declared frame intervals and sampled contacts.

No engine connection or capture collector. Reports cannot prove animation quality,
GPU causation, capture authenticity, or behavior between supplied samples.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import math
from pathlib import Path
import statistics
import sys
from camera_space_witness import Pose, local_point, world_point

MAX_BYTES=8*1024*1024
MAX_SAMPLES=20000
CONTEXT=('device','viewport','graphics_quality','scenario','camera','workload','capture_method','interval_basis','interval_assignment','warmup_policy')
BASES=('presented-frame-spacing','render-callback-spacing','synthetic-frame-spacing')

def number(value,name,low=None,high=None):
    try:valid=type(value) in (int,float) and math.isfinite(value)
    except (TypeError,OverflowError):valid=False
    if not valid or (low is not None and value<low) or (high is not None and value>high):
        raise ValueError(name+': finite number within the declared bounds required')
    return float(value)

def label(value,name):
    if not isinstance(value,str) or not value.strip() or len(value)>512:raise ValueError(name+': nonempty bounded string required')
    return value

def rows(value):
    if not isinstance(value,list) or not 2<=len(value)<=MAX_SAMPLES:raise ValueError('samples: 2..20000 rows required')
    if not all(isinstance(row,dict) for row in value):raise ValueError('each sample must be an object')
    return value

def version(document):
    if type(document.get('schema_version')) is not int or document['schema_version']!=1:raise ValueError('schema_version must be integer 1')

def nearest_rank(values,p):
    # Internal helper called only with a validated nonempty finite sequence.
    ordered=sorted(values)
    return ordered[max(0,math.ceil(p*len(ordered))-1)]

def frame_summary(document):
    if not isinstance(document,dict) or document.get('kind')!='frame_intervals':raise ValueError('frame_intervals document required')
    version(document)
    if document.get('evidence_state') not in ('synthetic','unverified-import'):raise ValueError('unsupported evidence state; this tool cannot authenticate engine captures')
    context=document.get('context')
    if not isinstance(context,dict):raise ValueError('context required')
    for name in CONTEXT:label(context.get(name),name)
    if context['interval_basis'] not in BASES:raise ValueError('unsupported interval basis; CPU/GPU work is not frame spacing')
    if context['interval_assignment'] not in ('ending-at-sample','starting-at-sample'):raise ValueError('declare interval-to-sample assignment')
    if context['interval_basis']=='synthetic-frame-spacing' and document['evidence_state']!='synthetic':raise ValueError('synthetic spacing requires synthetic evidence state')
    label(document.get('capture_id'),'capture_id')
    budget=number(document.get('budget_ms'),'budget_ms',.01,10000)
    values=[];phases={};previous=None
    for row in rows(document.get('samples')):
        sequence=row.get('sequence')
        if type(sequence) is not int or sequence<0:raise ValueError('nonnegative integer sequence required')
        if previous is not None and sequence!=previous+1:raise ValueError('sequence gap or reorder; never silently repair capture')
        previous=sequence
        value=number(row.get('duration_ms'),'duration_ms',.000001,10000)
        phase=label(row.get('phase'),'phase')
        values.append(value);phases.setdefault(phase,[]).append(value)
    duration=sum(values)
    over=[v for v in values if v>budget]
    rate=1000*len(values)/duration
    return {'scope':'declared intervals; no GPU attribution or quality verdict','capture_id':document['capture_id'],'evidence_state':document['evidence_state'],'samples':len(values),'duration_ms':duration,'interval_rate_hz':rate,'throughput_fps':None if context['interval_basis']=='render-callback-spacing' else rate,'rate_qualification':'callback cadence is not displayed FPS' if context['interval_basis']=='render-callback-spacing' else 'declared or synthetic frame spacing, not independently verified','mean_instantaneous_rate_hz_for_bias_demonstration_only':statistics.mean(1000/v for v in values),'median_ms':statistics.median(values),'p95_ms':nearest_rank(values,.95),'p99_ms':nearest_rank(values,.99),'maximum_ms':max(values),'quantile_method':'nearest rank, ceil(p*n), no interpolation','budget_ms':budget,'intervals_above_budget':len(over),'time_in_above_budget_intervals_ms':sum(over),'excess_above_budget_ms':sum(v-budget for v in over),'phase_maximum_ms':{k:max(v) for k,v in phases.items()},'context':{k:context[k] for k in CONTEXT},'limits':['Sparse tails can be invisible even in p99.','Small captures do not establish a stable percentile distribution.','An interval is not a GPU execution measurement.','Labels and provenance are supplied, not independently verified.']}

def compare_frames(baseline,candidate):
    a=frame_summary(baseline);b=frame_summary(candidate)
    differences=[k for k in CONTEXT if a['context'][k]!=b['context'][k]]
    if a['budget_ms']!=b['budget_ms']:differences.append('budget_ms')
    if a['evidence_state']!=b['evidence_state']:differences.append('evidence_state')
    if differences:raise ValueError('incomparable declared conditions: '+', '.join(differences))
    return {'scope':'comparison of matching declarations, not authenticated experiments','baseline':a,'candidate':b,'delta_candidate_minus_baseline':{k:b[k]-a[k] for k in ('interval_rate_hz','median_ms','p95_ms','p99_ms','maximum_ms')},'quality_verdict':'not evaluated','statistical_significance':'not evaluated','coverage_note':'Durations and sample counts are reported; different windows require explicit experimental justification.'}

def contact_summary(document):
    if not isinstance(document,dict) or document.get('kind')!='support_contact':raise ValueError('support_contact document required')
    version(document)
    if document.get('evidence_state') not in ('synthetic','unverified-import'):raise ValueError('unsupported evidence state')
    if document.get('units')!='studs' or document.get('surface_frame')!='rigid-local-y-up':raise ValueError('explicit studs and rigid-local-y-up contract required')
    for name in ('capture_id','subject_identity','proxy_identity','surface_identity','support_interval_description'):label(document.get(name),name)
    generation=document.get('subject_generation')
    if type(generation) is not int or generation<0:raise ValueError('nonnegative integer subject generation required')
    height=number(document.get('expected_local_height'),'expected_local_height',-1e6,1e6)
    local=[];times=[]
    for row in rows(document.get('samples')):
        time=number(row.get('time_s'),'time_s',0,1e9)
        if times and time-times[-1]<1e-6:raise ValueError('sample times must increase by at least one microsecond')
        if row.get('surface_identity')!=document['surface_identity']:raise ValueError('support surface identity changed; split the interval')
        if row.get('proxy_identity')!=document['proxy_identity']:raise ValueError('contact proxy identity changed; split the interval')
        if row.get('subject_identity')!=document['subject_identity']:raise ValueError('subject identity changed; split the interval')
        if type(row.get('subject_generation')) is not int or row['subject_generation']!=generation:raise ValueError('subject generation changed; split the interval')
        surface=row.get('surface')
        if not isinstance(surface,dict):raise ValueError('surface pose required')
        pose=Pose(surface.get('position'),surface.get('orientation'))
        point=local_point(pose,row.get('world_point'))
        local.append(point);times.append(time)
    origin=local[0];gaps=[b-a for a,b in zip(times,times[1:])]
    steps=[math.hypot(b[0]-a[0],b[2]-a[2]) for a,b in zip(local,local[1:])]
    return {'scope':'declared support interval and point proxy in moving rigid surface coordinates','capture_id':document['capture_id'],'subject_identity':document['subject_identity'],'subject_generation':generation,'proxy_identity':document['proxy_identity'],'surface_identity':document['surface_identity'],'support_interval_description':document['support_interval_description'],'units':'studs','surface_frame':'rigid-local-y-up','expected_local_height':height,'evidence_state':document['evidence_state'],'samples':len(local),'duration_s':times[-1]-times[0],'max_sample_gap_s':max(gaps),'endpoint_tangential_displacement_studs':math.hypot(local[-1][0]-origin[0],local[-1][2]-origin[2]),'maximum_tangential_excursion_studs':max(math.hypot(p[0]-origin[0],p[2]-origin[2]) for p in local),'sampled_tangential_path_studs':sum(steps),'peak_sampled_tangential_speed_studs_s':max(step/gap for step,gap in zip(steps,gaps)),'maximum_absolute_height_error_studs':max(abs(p[1]-height) for p in local),'quality_verdict':'not evaluated','limits':['No ankle, sole or contact inferred from R6 geometry.','Does not infer support, slips, pivots or intended takeoff.','Unknown motion between samples can exceed every reported measure.','Only a rigid local Y-up plane is modeled; not arbitrary deformation or terrain collision.']}

def unique_object(pairs):
    result={}
    for k,v in pairs:
        if k in result:raise ValueError('duplicate JSON key: '+k)
        result[k]=v
    return result

def reject_constant(value):raise ValueError('nonfinite JSON constant: '+value)

def load_document_with_receipt(path):
    resolved=Path(path).resolve()
    with resolved.open('rb') as stream:data=stream.read(MAX_BYTES+1)
    if len(data)>MAX_BYTES:raise ValueError('input exceeds 8 MiB bound')
    document=json.loads(data.decode('utf-8'),object_pairs_hook=unique_object,parse_constant=reject_constant)
    return document,{'path':str(resolved),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),'meaning':'identity of bytes parsed, not authenticity of the declared capture'}

def load_document(path):return load_document_with_receipt(path)[0]

def frame_fixture(values):
    context={k:'fixed synthetic '+k for k in CONTEXT};context.update(interval_basis='synthetic-frame-spacing',interval_assignment='ending-at-sample')
    return {'schema_version':1,'kind':'frame_intervals','capture_id':'synthetic-frame-example','evidence_state':'synthetic','budget_ms':16.667,'context':context,'samples':[{'sequence':i,'duration_ms':v,'phase':'contact' if i==len(values)-1 else 'other'} for i,v in enumerate(values)]}

def contact_fixture(sliding=False):
    identity=((1,0,0),(0,1,0),(0,0,1));quarter=((0,0,1),(0,1,0),(-1,0,0))
    document={'schema_version':1,'kind':'support_contact','capture_id':'synthetic-contact-example','evidence_state':'synthetic','units':'studs','surface_frame':'rigid-local-y-up','subject_identity':'synthetic-actor','subject_generation':1,'proxy_identity':'left-leg-bottom-center-proxy','surface_identity':'moving-platform-fixture','support_interval_description':'declared three-sample hold, not inferred','expected_local_height':0,'samples':[]}
    for i,pose in enumerate((Pose(),Pose((2,0,1),quarter),Pose((4,0,2)))):
        p=(2 if sliding and i==1 else 1,0,1)
        document['samples'].append({'time_s':i*.5,'subject_identity':document['subject_identity'],'subject_generation':document['subject_generation'],'proxy_identity':document['proxy_identity'],'surface_identity':document['surface_identity'],'surface':{'position':pose.position,'orientation':pose.orientation},'world_point':world_point(pose,p)})
    return document

def witness():
    steady=frame_fixture([10]*100);rare=frame_fixture([10]*99+[100])
    return {'scope':'synthetic fixtures only','steady_frames':frame_summary(steady),'one_rare_hitch':frame_summary(rare),'stationary_on_moving_surface':contact_summary(contact_fixture()),'interior_slide_with_matching_endpoints':contact_summary(contact_fixture(True))}

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--input');parser.add_argument('--compare');args=parser.parse_args()
    if args.compare and not args.input:parser.error('--compare requires --input baseline')
    receipts=[]
    if args.input:
        document,receipt=load_document_with_receipt(args.input);receipts.append(receipt)
        if args.compare:
            candidate,receipt=load_document_with_receipt(args.compare);receipts.append(receipt);result=compare_frames(document,candidate)
        else:result=contact_summary(document) if isinstance(document,dict) and document.get('kind')=='support_contact' else frame_summary(document)
    else:result=witness()
    result['execution_receipt']={'python':sys.version,'interpreter':sys.executable,'input_files':receipts,'implementation_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'rigid_math_sha256':hashlib.sha256(Path(__file__).with_name('camera_space_witness.py').read_bytes()).hexdigest(),'engine_connected':False}
    print(json.dumps(result,indent=2,allow_nan=False))

if __name__=='__main__':main()
