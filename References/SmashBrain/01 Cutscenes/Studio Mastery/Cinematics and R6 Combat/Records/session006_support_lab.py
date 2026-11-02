from pathlib import Path
from datetime import datetime,timezone
from PIL import Image,ImageDraw
import math,json,hashlib
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records'
# A 2D sagittal rigid-box proxy, not a Roblox rig or imported animation.
# x is forward, z is up. Hip at top center; leg box 2 high,1 deep.
def rotate(p,a):
 c=math.cos(a);s=math.sin(a);return(p[0]*c-p[1]*s,p[0]*s+p[1]*c)
corners=[(-.5,0),(.5,0),(.5,-2),(-.5,-2)]
rows=[]
for degrees in [0,15,30,45,60]:
 a=math.radians(degrees);pts=[rotate(p,a) for p in corners];sole=rotate((0,-2),a)
 naive=[(x-sole[0],z-sole[1]) for x,z in pts]
 # Lock a chosen lowest corner at(0,0), not the sole center.
 low=min(pts,key=lambda p:(p[1],p[0]));edge=[(x-low[0],z-low[1]) for x,z in pts]
 rows.append(dict(degrees=degrees,sole_center_lock=dict(corners=naive,minimum_height=min(p[1] for p in naive),hip=(-sole[0],-sole[1])),lowest_corner_lock=dict(corners=edge,minimum_height=min(p[1] for p in edge),hip=(-low[0],-low[1])),interpretation='At nonzero rotation, locking sole-center to ground leaves a corner below ground. Corner clearance prevents penetration but is an edge contact, not a flat sole.'))
assert all(abs(r['lowest_corner_lock']['minimum_height'])<1e-12 for r in rows)
assert all(r['sole_center_lock']['minimum_height']<0 for r in rows[1:])
im=Image.new('RGB',(1500,760),(20,24,31));d=ImageDraw.Draw(im)
for rowidx,key in enumerate(['sole_center_lock','lowest_corner_lock']):
 for col,r in enumerate(rows):
  ox=col*300+150;oy=rowidx*370+290;scale=70
  def pixel(p):return(ox+p[0]*scale,oy-p[1]*scale)
  d.line((col*300+10,oy,col*300+290,oy),fill=(170,175,180),width=2)
  d.polygon([pixel(p) for p in r[key]['corners']],fill=(55,140,176),outline=(215,245,255),width=3)
  d.ellipse((ox-5,oy-5,ox+5,oy+5),fill=(255,180,60))
  d.text((col*300+14,rowidx*370+12),f"{r['degrees']} degrees / {key}",fill='white')
  d.text((col*300+14,rowidx*370+32),f"minimum z {r[key]['minimum_height']:.4f}",fill='white')
  d.text((col*300+14,rowidx*370+325),'Orange = chosen ground contact',fill=(255,180,60))
f=L/'Media/session006-rigid-leg-support-proxy.png';im.save(f)
result=dict(executed_utc=datetime.now(timezone.utc).isoformat(),type='Isolated mathematical rigid-box contact experiment',dimensions=dict(height=2,depth=1,units='arbitrary study units; not read from live rig'),angles_degrees=[r['degrees'] for r in rows],rows=rows,assertions=['All five corner-lock cases have zero minimum height within numerical tolerance','All four nonzero sole-center-lock cases penetrate the ground'],results='passed',limits=['2D static proxy only','No humanoid or Motor6D rig','No animation interpolation or exported video','No mass/balance/gravity simulation','No Studio, Eclipse or Forge execution','An edge-contact solution is not proof of a believable planted foot'],image=dict(path=str(f.relative_to(L)).replace('\\','/'),bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest()))
(R/'session006-support-lab.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(json.dumps(result,indent=2))
