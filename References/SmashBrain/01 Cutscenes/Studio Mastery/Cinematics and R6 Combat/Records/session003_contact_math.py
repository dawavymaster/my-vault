"""Offline rigid-point transform check. No Blender/Roblox execution or rig solving."""
from pathlib import Path
from datetime import datetime,timezone
import math,json
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat')
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def norm(a):return math.sqrt(sum(x*x for x in a))
def yaw(p,angle):
 c=math.cos(angle);s=math.sin(angle);x,y,z=p
 return (c*x+s*z,y,-s*x+c*z)
local=(.7,-3,.4);root=(0,3,0);anchor=add(root,local)
cases=[]
for deg in [0,15,30,45,60,90,135,180]:
 rotated=yaw(local,math.radians(deg))
 naive=add(root,rotated);corrected_root=sub(anchor,rotated);corrected=add(corrected_root,rotated)
 cases.append(dict(yaw_degrees=deg,naive_drift=norm(sub(naive,anchor)),corrected_root=corrected_root,corrected_anchor_error=norm(sub(corrected,anchor))))
assert all(c['corrected_anchor_error']<1e-12 for c in cases)
assert cases[3]['naive_drift']>.6
result=dict(executed_utc=datetime.now(timezone.utc).isoformat(),scope='Pure Python rigid-point algebra only; not an R6 rig, contact solver, animation, or Studio/Blender test',units='arbitrary scene units',local_point=local,initial_root=root,world_anchor=anchor,formula='p_world = translation + R * p_local; anchored translation = anchor - R * p_local',cases=cases,max_corrected_error=max(c['corrected_anchor_error'] for c in cases),passed=True,limits=['One point only; no sole plane or collision constraint','No Motor6D or animation priority behavior','No moving support or two-foot constraint','No rendering, interpolation, or playback'])
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def unit(a):return tuple(v/norm(a) for v in a)
projection=[];vfov=math.radians(50);height=720;width=1280;focal=height/(2*math.tan(vfov/2))
for deg in [0,30,60,90]:
 a=math.radians(deg);camera=(10*math.sin(a),2,10*math.cos(a));forward=unit(sub((0,0,0),camera));right=unit(cross(forward,(0,1,0)));up=cross(right,forward);relative=sub(anchor,camera);depth=dot(relative,forward)
 x=width/2+focal*dot(relative,right)/depth;y=height/2-focal*dot(relative,up)/depth
 projection.append(dict(camera_orbit_degrees=deg,stationary_world_anchor=anchor,projected_pixel=(x,y),depth=depth))
assert all(c['depth']>0 for c in projection)
assert abs(projection[-1]['projected_pixel'][0]-projection[0]['projected_pixel'][0])>50
result['camera_projection_check']=dict(scope='Original pinhole camera algebra; not Roblox viewport output or rendered evidence',vertical_fov_degrees=50,image_size=[width,height],cases=projection,horizontal_pixel_change=projection[-1]['projected_pixel'][0]-projection[0]['projected_pixel'][0],world_anchor_displacement=0,passed=True)
(L/'Records/session003-contact-math.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2))
