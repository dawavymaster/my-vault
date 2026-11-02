"""Original offline projection exercise, not a Roblox or Eclipse implementation.

Coordinates are already camera-relative, with POSITIVE Z forward. Roblox's
camera-local forward is negative Z; an adapter must convert and be tested.
Point inclusion is not visibility: there is no scene geometry or raycast here.
"""
import math,json
from pathlib import Path
from datetime import datetime,timezone

def project(point,vertical_fov,aspect):
 if not 0<vertical_fov<180 or aspect<=0:raise ValueError('invalid camera parameters')
 x,y,z=point
 if z<=0:return {'in_frame':False,'uv':None,'occlusion':'unverified'}
 half_height=z*math.tan(math.radians(vertical_fov)/2)
 u=.5+x/(2*half_height*aspect);v=.5-y/(2*half_height)
 return {'in_frame':0<=u<=1 and 0<=v<=1,'uv':[u,v],'occlusion':'unverified'}

def coverage(points,fov,aspect):
 values=[project(p,fov,aspect) for p in points]
 return {'all_sampled_points_in_frame':all(v['in_frame'] for v in values),'points':values,'whole_mesh_visible':None}

if __name__=='__main__':
 checks=[]
 def check(name,condition):
  assert condition,name
  checks.append({'name':name,'passed':True})
 center=project((0,0,10),60,16/9)
 check('center maps to viewport center',center['uv']==[.5,.5])
 wide=project((6,0,10),60,16/9);narrow=project((6,0,10),60,9/16)
 check('side actor fits wide aspect',wide['in_frame'])
 check('same actor is cropped in portrait',not narrow['in_frame'])
 check('negative depth is rejected',not project((0,0,-1),60,16/9)['in_frame'])
 check('point above vertical field is rejected',not project((0,6,10),60,16/9)['in_frame'])
 check('in-frame never certifies visibility',center['occlusion']=='unverified')
 body=coverage([(0,0,10),(11,0,10)],60,16/9)
 check('center can fit while an extent is cropped',center['in_frame'] and not body['all_sampled_points_in_frame'])
 check('point samples never certify whole mesh',body['whole_mesh_visible'] is None)
 reject=False
 try:project((0,0,10),60,0)
 except ValueError:reject=True
 check('invalid aspect rejected',reject)
 receipt={'utc':datetime.now(timezone.utc).isoformat(),'type':'offline synthetic mathematical exercise','passed':len(checks),'total':len(checks),'checks':checks,'examples':{'wide_side_actor':wide,'portrait_side_actor':narrow,'sampled_extent':body},'limits':['No Roblox, Eclipse or Blender execution','Positive-Z forward convention requires an explicitly tested adapter','No occlusion, camera collision, temporal continuity, character bounds or latency simulation','No performance optimization result','These are point-projection checks, not a production acceptance system']}
 p=Path('C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Records/framing-lab021.json');p.write_text(json.dumps(receipt,indent=2),encoding='utf-8')
 print(json.dumps({'passed':len(checks),'total':len(checks),'wide_uv':wide['uv'],'portrait_uv':narrow['uv']}))
