"""Read-only saved-scene audit. No source functions executed, scene saved, or render requested."""
from pathlib import Path
import bpy,json,math,hashlib,datetime
from mathutils import Vector
O=Path(__file__).parent;D=O/'session07-intent'
source=json.loads((D/'experiment.json').read_text());rev=json.loads((D/'revision.json').read_text())
names=[n+'_'+p for n in ['near','far','reach','off'] for p in ['upper','lower']]
integer=list(range(1,97));subframes=[f+q for f in range(1,96) for q in [.25,.5,.75]]
checks=[];results=[]
def check(name,condition,evidence):checks.append({'name':name,'passed':bool(condition),'evidence':evidence})
def settime(f):bpy.context.scene.frame_set(math.floor(f),subframe=f-math.floor(f));bpy.context.view_layer.update()
def ends(n):
    m=bpy.data.objects[n].matrix_world
    return [m@Vector((0,0,-.5)),m@Vector((0,0,.5))]
def endpoints():return {n:ends(n) for n in names}

for label in ['A','B','C','A2']:
    p=D/(label+'.blend');before=hashlib.sha256(p.read_bytes()).hexdigest();bpy.ops.wm.open_mainfile(filepath=str(p))
    records=rev['states'] if label=='A2' else source['states'][label]
    prop=bpy.data.objects['receiving surface'];plane=min((prop.matrix_world@Vector(v)).x for v in prop.bound_box)
    metrics={phase:{'maxLengthError':0.,'maxJoinGap':0.,'maxJointMarkerGap':0.,'maxRootGap':0.,'maxEndTargetGap':0.,'maxFootCenterDrift':0.,'maxSoleHeightError':0.,'minimumHandPlaneGap':100.,'maxIntegerReferenceError':0.,'contactHeldMaxAbsGap':0.,'worstJoin':None} for phase in ['integer','subframe']}
    for phase,times in [('integer',integer),('subframe',subframes)]:
        m=metrics[phase]
        for f in times:
            settime(f);es=endpoints();hip=bpy.data.objects['pelvis'].matrix_world.translation
            torso=bpy.data.objects['torso'];shoulder=torso.matrix_world.translation+torso.rotation_quaternion.to_matrix()@Vector((0,0,.21))
            for n,pair in es.items():m['maxLengthError']=max(m['maxLengthError'],abs((pair[1]-pair[0]).length-(.59 if n.startswith(('near','far')) else .48)))
            for chain in ['near','far','reach','off']:
                upper,lower=es[chain+'_upper'],es[chain+'_lower'];joint=bpy.data.objects[chain+' joint'].matrix_world.translation
                join=(upper[1]-lower[0]).length
                if join>m['maxJoinGap']:m['maxJoinGap']=join;m['worstJoin']={'frame':f,'chain':chain,'gap':join}
                m['maxJointMarkerGap']=max(m['maxJointMarkerGap'],(upper[1]-joint).length,(lower[0]-joint).length)
                root=hip+Vector((0,-.18 if chain=='near' else .18,0)) if chain in ['near','far'] else shoulder+Vector((0,-.24 if chain=='reach' else .24,0))
                target=bpy.data.objects[chain+' foot'].matrix_world.translation+Vector((0,0,.04)) if chain in ['near','far'] else bpy.data.objects[chain+' hand'].matrix_world.translation
                m['maxRootGap']=max(m['maxRootGap'],(upper[0]-root).length);m['maxEndTargetGap']=max(m['maxEndTargetGap'],(lower[1]-target).length)
            for foot in ['near','far']:
                o=bpy.data.objects[foot+' foot'];m['maxFootCenterDrift']=max(m['maxFootCenterDrift'],(o.matrix_world.translation-Vector(records[0]['footCenters'][foot])).length)
                minz=min((o.matrix_world@Vector(v)).z for v in o.bound_box);m['maxSoleHeightError']=max(m['maxSoleHeightError'],abs(minz))
            hand=bpy.data.objects['reach hand'];gap=plane-hand.matrix_world.translation.x-.09
            m['minimumHandPlaneGap']=min(m['minimumHandPlaneGap'],gap)
            interval=(64,70) if label in ['A','A2'] else ((22,38) if label=='B' else None)
            if interval and interval[0]<=f<=interval[1]:m['contactHeldMaxAbsGap']=max(m['contactHeldMaxAbsGap'],abs(gap))
            if phase=='integer':
                for n,pair in es.items():
                    ref=records[f-1]['segments'][n]
                    m['maxIntegerReferenceError']=max(m['maxIntegerReferenceError'],(pair[0]-Vector(ref['head'])).length,(pair[1]-Vector(ref['tail'])).length)
    check(label+' integer saved endpoints agree with authored records within1e-5',metrics['integer']['maxIntegerReferenceError']<1e-5,metrics['integer']['maxIntegerReferenceError'])
    check(label+' fixed rod lengths remain within1e-5 across all probes',max(m['maxLengthError'] for m in metrics.values())<1e-5,{k:m['maxLengthError'] for k,m in metrics.items()})
    check(label+' planted foot centers and flat soles stay within1e-5',all(m['maxFootCenterDrift']<1e-5 and m['maxSoleHeightError']<1e-5 for m in metrics.values()),{k:{x:m[x] for x in ['maxFootCenterDrift','maxSoleHeightError']} for k,m in metrics.items()})
    check(label+' hand does not cross front-plane proxy',min(m['minimumHandPlaneGap'] for m in metrics.values())>=-1e-6,{k:m['minimumHandPlaneGap'] for k,m in metrics.items()})
    check(label+' prescribed contact or abort-gap behavior preserved',all(m['minimumHandPlaneGap']>.1 for m in metrics.values()) if label=='C' else all(m['contactHeldMaxAbsGap']<1e-6 for m in metrics.values()),{k:{x:m[x] for x in ['minimumHandPlaneGap','contactHeldMaxAbsGap']} for k,m in metrics.items()})
    check(label+' subframe rod endpoints share joint within1e-5',metrics['subframe']['maxJoinGap']<1e-5,metrics['subframe']['worstJoin'])
    check(label+' source file hash unchanged by review',before==hashlib.sha256(p.read_bytes()).hexdigest(),before)
    results.append({'label':label,'integerProbeTimes':96,'subframeProbeTimes':285,'metrics':metrics})

# A deliberately incorrect translation is applied only to the in-memory audit scene.
settime(42);lower=bpy.data.objects['reach_lower'];lower.animation_data_clear();lower.location.x+=.02;bpy.context.view_layer.update()
gap=(ends('reach_upper')[1]-ends('reach_lower')[0]).length
check('In-memory20millisceneunit join defect is detected',gap>.019,{'gap':gap,'saved':False})
out={'reviewedAtUTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'blender':bpy.app.version_string,'method':'Fresh background process loads four saved scenes; independently derives cylinder ends, foot soles, root/hand witnesses and prop plane. No author pose functions executed.','schedules':{'integer':integer,'subframe':subframes},'results':results,'checks':checks,'passed':sum(c['passed'] for c in checks),'total':len(checks),'limits':['The1e-5 bound tests geometric agreement in unmapped scene units, not a production acceptance standard.','Front-plane hand gap is a spherical proxy assumption, not full mesh collision.','Fixed foot geometry is not physical support, balance or natural performance.','Quarter-frame probes are finite coverage, not a continuous-time proof.','No continuous visual playback, runtime export or model execution.']}
(O/'session07-intent-independent.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print('INDEPENDENT_SUMMARY',json.dumps({'passed':out['passed'],'total':out['total'],'results':results}))
