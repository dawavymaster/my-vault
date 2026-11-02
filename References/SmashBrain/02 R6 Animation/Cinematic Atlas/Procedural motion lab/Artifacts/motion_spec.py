"""Original, pure numeric energy-arc study; no Roblox or Blender dependency."""
import hashlib
import json
import math

SPEC = {
    'schema': 'smash-offline-motion-study-0.1',
    'scope': 'cosmetic offline study; no combat or control mutation',
    'seed': 7341,
    'durationSeconds': 1.25,
    'coordinates': 'Blender study units, Z up; no Roblox conversion claimed',
    'source': [-2.0, 0.0, 1.15],
    'target': [2.0, 0.0, 1.15],
    'ribbonIds': ['arc-primary', 'arc-satellite-a', 'arc-satellite-b'],
    'sampleCount': 49,
    'windowLengthNormalized': 0.34,
    'maximumHalfWidth': 0.115,
    'variants': ['linear', 'ease-in-out', 'snap-release'],
    'frameTimesSeconds': [i / 12 for i in range(16)],
    'seedMeaning': 'stable authored geometry variation, not runtime particle determinism',
}

def clamp(x):
    return max(0.0, min(1.0, x))

def smooth(x):
    x = clamp(x)
    return x*x*(3-2*x)

def stable01(seed, identity, channel):
    data = f'{seed}|{identity}|{channel}'.encode('utf-8')
    return int.from_bytes(hashlib.sha256(data).digest()[:8], 'big') / (2**64 - 1)

def progress(time_seconds, variant, spec=SPEC):
    q = clamp(time_seconds / spec['durationSeconds'])
    if variant == 'linear':
        return q
    if variant == 'ease-in-out':
        return smooth(q)
    if variant == 'snap-release':
        if q <= 0.3:
            return 0.1*smooth(q/0.3)
        if q <= 0.65:
            return 0.1+0.85*smooth((q-0.3)/0.35)
        return 0.95+0.05*smooth((q-0.65)/0.35)
    raise ValueError('unsupported timing variant')

def envelope(time_seconds, spec=SPEC):
    if time_seconds <= 0 or time_seconds >= spec['durationSeconds']:
        return 0.0
    return math.sin(math.pi*time_seconds/spec['durationSeconds'])**0.65

def centerline(u, identity, spec=SPEC):
    # Explicit endpoints avoid sin(pi) residue. Names define variation, not order.
    if u <= 0:
        return tuple(spec['source'])
    if u >= 1:
        return tuple(spec['target'])
    phase = 2*math.pi*stable01(spec['seed'], identity, 'phase')
    variation = (stable01(spec['seed'], identity, 'amplitude')-.5)*.28
    s = math.sin(math.pi*u)
    return (4*u-2, .12*math.sin(2*math.pi*u)+variation*math.sin(3*math.pi*u+phase)*s,
            1.15+1.55*s+variation*.45*math.sin(5*math.pi*u+phase)*s)

def state(time_seconds, variant, identity, spec=SPEC):
    p = progress(time_seconds, variant, spec)
    e = envelope(time_seconds, spec)
    start = max(0.0, p-spec['windowLengthNormalized'])
    points = []
    vertices = []
    widths = []
    for i in range(spec['sampleCount']):
        v = i/(spec['sampleCount']-1)
        u = start+(p-start)*v
        pos = centerline(u, identity, spec)
        # Width axis is deliberately fixed in XZ. It is a view-limited study.
        width = spec['maximumHalfWidth']*e*(math.sin(math.pi*v)**.7 if 0<v<1 else 0)
        if identity != 'arc-primary':
            width *= .42
        points.append(pos)
        widths.append(width)
        vertices.extend([(pos[0],pos[1],pos[2]-width),(pos[0],pos[1],pos[2]+width)])
    return {'timeSeconds': time_seconds, 'variant': variant, 'identity': identity,
            'progress': p, 'envelope': e, 'visible': e>0 and p>0,
            'startNormalized': start, 'endNormalized': p,
            'points': points, 'vertices': vertices, 'widths': widths}

def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',',':'), allow_nan=False).encode()).hexdigest()

def run_tests():
    tests = []
    def record(name, passed, details):
        tests.append({'name':name, 'passed':bool(passed), 'details':details})
    a = state(.5,'ease-in-out','arc-primary')
    record('same seed and inputs repeat numeric geometry', digest(a)==digest(state(.5,'ease-in-out','arc-primary')), {'sha256':digest(a)})
    reordered = dict(SPEC, ribbonIds=['unrelated-extra', *reversed(SPEC['ribbonIds'])])
    record('optional element insertion and order preserve named geometry', digest(a)==digest(state(.5,'ease-in-out','arc-primary',reordered)), {'identity':'arc-primary'})
    changed = dict(SPEC, seed=7342)
    record('changed seed changes internal geometry', a['points']!=state(.5,'ease-in-out','arc-primary',changed)['points'], {'seedPair':[7341,7342]})
    endpoints = all(centerline(0,i)==tuple(SPEC['source']) and centerline(1,i)==tuple(SPEC['target']) for i in SPEC['ribbonIds'])
    record('full path endpoints exact for all identities', endpoints, {'source':SPEC['source'],'target':SPEC['target']})
    max_delta = 0
    for variant in SPEC['variants']:
        for k in range(16):
            s24=state((k*2)/24,variant,'arc-primary')
            s60=state((k*5)/60,variant,'arc-primary')
            max_delta=max(max_delta,max(abs(x-y) for pa,pb in zip(s24['vertices'],s60['vertices']) for x,y in zip(pa,pb)))
    record('24 and 60 Hz samples agree at common absolute times', max_delta<1e-12, {'commonTimes':16,'variants':3,'maximumCoordinateDelta':max_delta,'notClaimed':'equal interpolation or rasterization between common times'})
    for variant in SPEC['variants']:
        values=[progress(i/240,variant) for i in range(301)]
        record(variant+' progression is bounded and monotonic', all(0<=v<=1 for v in values) and all(a<=b for a,b in zip(values,values[1:])), {'samples':len(values)})
        end=state(SPEC['durationSeconds'],variant,'arc-primary')
        before=state(-.1,variant,'arc-primary')
        after=state(2,variant,'arc-primary')
        record(variant+' has exact inactive start and clean ending', not before['visible'] and not end['visible'] and not after['visible'] and end['envelope']==0 and max(end['widths'])==0, {'endingProgress':end['progress'],'endingWidth':max(end['widths'])})
    finite=all(math.isfinite(c) for v in SPEC['variants'] for t in SPEC['frameTimesSeconds'] for p in state(t,v,'arc-primary')['vertices'] for c in p)
    record('render-sample geometry is finite', finite, {'variants':3,'timesPerVariant':16})
    try:
        progress(.5,'unsupported')
        invalid=False
    except ValueError:
        invalid=True
    record('unsupported timing variant rejects',invalid,{})
    return {'scope':'pure numeric construction tests only', 'tests':tests,'passed':sum(t['passed'] for t in tests),'total':len(tests)}

if __name__=='__main__':
    print(json.dumps(run_tests(),indent=2))
