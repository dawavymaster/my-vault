from pathlib import Path
from datetime import datetime,timezone
from PIL import Image,ImageDraw
import math,json,hashlib,csv
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records'
corners=[(-.5,0),(.5,0),(.5,-2),(-.5,-2)]
rows=[]
for i in range(61):
    degrees=-15+i*.5;a=math.radians(degrees);c=math.cos(a);s=math.sin(a)
    points=[(x*c-z*s,x*s+z*c) for x,z in corners];low=min(enumerate(points),key=lambda item:(item[1][1],item[1][0]))
    sole=(2*s,-2*c)
    rows.append(dict(angle_degrees=degrees,selected_corner=low[0],hip_x=-low[1][0],hip_z=-low[1][1],sole_horizontal_anchor_x=-sole[0],clearance_height=-min(p[1] for p in points)))
jumps=[dict(from_degrees=a['angle_degrees'],to_degrees=b['angle_degrees'],distance=abs(b['hip_x']-a['hip_x']),from_corner=a['selected_corner'],to_corner=b['selected_corner']) for a,b in zip(rows,rows[1:])]
maximum=max(jumps,key=lambda j:j['distance']);continuous_comparison=max(abs(b['sole_horizontal_anchor_x']-a['sole_horizontal_anchor_x']) for a,b in zip(rows,rows[1:]))
assert maximum['distance']>.9 and maximum['from_corner']!=maximum['to_corner']
assert continuous_comparison<.02
im=Image.new('RGB',(1400,820),(20,24,31));d=ImageDraw.Draw(im)
def xy(a,x):return(120+(a+15)/30*1160,370-x*380)
for value in [-.6,-.4,-.2,0,.2,.4,.6]:
    y=xy(0,value)[1];d.line((120,y,1280,y),fill=(70,75,85));d.text((40,y-7),f'{value:+.1f}',fill='white')
for value in [-15,-10,-5,0,5,10,15]:
    x=xy(value,0)[0];d.line((x,110,x,630),fill=(45,49,57));d.text((x-9,650),str(value),fill='white')
d.line([xy(r['angle_degrees'],r['hip_x']) for r in rows],fill=(255,170,70),width=5)
d.line([xy(r['angle_degrees'],r['sole_horizontal_anchor_x']) for r in rows],fill=(85,210,240),width=4)
d.text((120,30),'RIGID BOX CONTACT SWITCH — STATIC ANGLE SWEEP, NOT AN ANIMATION TEST',fill='white')
d.text((120,58),'Orange: lock whichever corner is lowest to one world point',fill=(255,170,70))
d.text((120,78),'Cyan: preserve horizontal sole-center anchor; vertical clearance handled separately',fill=(85,210,240))
d.text((120,690),'Angle (degrees); vertical plot coordinate is hip x in arbitrary study units',fill='white')
d.text((120,720),f"Largest adjacent corner-lock jump: {maximum['distance']:.6f} between {maximum['from_degrees']} and {maximum['to_degrees']} degrees",fill='white')
d.text((120,748),'Cyan avoids this selector jump, but permits edge-contact migration; it is not a planted-foot solution.',fill='white')
f=L/'Media/session006-contact-switch-proxy.png';im.save(f)
out=dict(executed_utc=datetime.now(timezone.utc).isoformat(),kind='Analytic static angle sweep of two alternative contact assumptions',samples=61,range_degrees=[-15,15],step_degrees=.5,rows=rows,maximum_adjacent_horizontal_jump=maximum,comparison_maximum_adjacent_horizontal_change=continuous_comparison,assertions_passed=True,conclusion='Changing the selected lowest corner while forcing it to one fixed world point can create a discontinuous hip translation. A horizontally anchored sole center avoids that particular selector discontinuity but allows contact migration. Neither establishes dynamic balance or a finished R6 animation.',limits=['No time axis or measured velocity','No live rig dimensions or Motor6D conventions','No mass or balance simulation','No implementation diagnosis of existing game'],image=dict(path=str(f.relative_to(L)).replace('\\','/'),bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest()))
(R/'session006-contact-switch-lab.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps({k:out[k] for k in ['samples','maximum_adjacent_horizontal_jump','comparison_maximum_adjacent_horizontal_change','assertions_passed']},indent=2))
