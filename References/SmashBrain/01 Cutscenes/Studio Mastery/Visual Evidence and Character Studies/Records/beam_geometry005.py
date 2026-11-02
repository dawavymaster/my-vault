"""Original geometry experiment, not a Forge/Roblox execution or exported effect."""
from pathlib import Path
from datetime import datetime, timezone
import math, json
R=Path('C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Visual Evidence and Character Studies')
out=R/'Records';out.mkdir(exist_ok=True)
k=4/3*math.tan(math.pi/8)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def mul(a,s):return tuple(x*s for x in a)
def norm(a):return math.sqrt(sum(x*x for x in a))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def cubic(c,t):
    s=1-t
    return tuple(s*s*s*c[0][i]+3*s*s*t*c[1][i]+3*s*t*t*c[2][i]+t*t*t*c[3][i] for i in range(3))
def quarter(radius,angle,wrong=False):
    a=angle;b=angle+math.pi/2
    p0=(radius*math.cos(a),radius*math.sin(a),0)
    p3=(radius*math.cos(b),radius*math.sin(b),0)
    t0=(-math.sin(a),math.cos(a),0)
    t1=(-math.sin(b),math.cos(b),0)
    return [p0,add(p0,mul(t0,k*radius)),add(p3,mul(t1,k*radius if wrong else -k*radius)),p3]
rad=8.;cs=[quarter(rad,j*math.pi/2) for j in range(4)]
points=[cubic(c,i/10000) for c in cs for i in range(10001)]
max_radial=max(abs(norm(p)-rad) for p in points)
joint=max(norm(sub(cs[j][3],cs[(j+1)%4][0])) for j in range(4))
tangent=max(norm(sub(mul(sub(cs[j][3],cs[j][2]),3),mul(sub(cs[(j+1)%4][1],cs[(j+1)%4][0]),3))) for j in range(4))
wrong=quarter(rad,0,True)
wrong_mid=norm(sub(cubic(wrong,.5),cubic(cs[0],.5)))
def rotated(p):
    # Fixed orthonormal rotation followed by translation: an independent space test.
    a=.61;b=-.43;x,y,z=p
    x,z=math.cos(a)*x+math.sin(a)*z,-math.sin(a)*x+math.cos(a)*z
    x,y=math.cos(b)*x-math.sin(b)*y,math.sin(b)*x+math.cos(b)*y
    return add((x,y,z),(7,-3,11))
transformed_max=max(abs(norm(sub(rotated(p),(7,-3,11)))-rad) for p in points)
def polyline_error(n):
    c=cs[0];worst=0
    for j in range(n):
        a=cubic(c,j/n);b=cubic(c,(j+1)/n)
        for i in range(101):
            p=add(mul(a,1-i/100),mul(b,i/100))
            worst=max(worst,abs(norm(p)-rad))
    return worst
poly={n:polyline_error(n) for n in [2,4,8,16]}
checks=[
    ('closed_endpoints',joint<1e-12),
    ('matching_endpoint_derivatives',tangent<1e-12),
    ('quarter_midpoint_on_circle',abs(norm(cubic(cs[0],.5))-rad)<1e-12),
    ('dense_sample_radial_error_below_0_03_percent',max_radial/rad<.0003),
    ('wrong_end_axis_is_visible_counterexample',wrong_mid>rad*.3),
    ('rigid_transform_preserves_radial_error',abs(transformed_max-max_radial)<1e-12),
    ('uniform_parameter_chord_refinement_reduces_error',poly[2]>poly[4]>poly[8]>poly[16]),
    ('centerline_planarity',max(abs(p[2]) for p in points)<1e-12)
]
result=dict(executed_utc=datetime.now(timezone.utc).isoformat(),scope='Original double-precision cubic centerline and uniform-parameter polyline calculation; not Roblox rendering, Forge runtime, collision, performance, segment tessellation equivalence or visual acceptance.',radius=rad,tangent_scale=k,curve_size=k*rad,per_quarter_control_points=cs,grid_samples_per_quarter=10001,max_sampled_radial_error=max_radial,max_sampled_radial_error_fraction=max_radial/rad,joint_gap=joint,derivative_mismatch=tangent,wrong_second_axis_midpoint_displacement=wrong_mid,uniform_parameter_polyline_radial_error=poly,checks=[dict(name=n,passed=bool(v)) for n,v in checks],passed=sum(v for _,v in checks),total=len(checks))
(out/'beam-geometry005.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
assert all(v for _,v in checks)
print(json.dumps({k:result[k] for k in ['passed','total','curve_size','max_sampled_radial_error','wrong_second_axis_midpoint_displacement','uniform_parameter_polyline_radial_error']}))
