"""Original projection diagram and measurements of one official reference atlas.
No Roblox renderer, effect playback, GPU benchmark or asset import.
"""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,json,hashlib,numpy as np
from datetime import datetime,timezone
L=Path('C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Visual Evidence and Character Studies')
O=L/'Media/Session007';O.mkdir(exist_ok=True)
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',19);small=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',15)
im=Image.new('RGB',(1380,880),(18,23,31));d=ImageDraw.Draw(im)
d.text((28,18),'ORIGINAL GEOMETRIC DIAGRAM: projected ground ring versus camera-facing image',font=font,fill='white')
d.text((28,48),'Orthographic camera; constant scale; world Y is up. Not a Roblox render or volumetric-effect test.',font=small,fill='#b5c5db')
rows=[]
for i,elev in enumerate([10,35,75]):
 theta=math.radians(elev);cx=230+i*460;cy=260;r=160
 points=[(r*math.cos(t*2*math.pi/256),r*math.sin(t*2*math.pi/256)*math.sin(theta)) for t in range(256)]
 d.text((cx-100,75),f'Camera elevation {elev} degrees',font=font,fill='white')
 for yy in [260,610]:
  d.line((cx-190,yy,cx+190,yy),fill='#3a4555',width=1);d.line((cx,yy-180,cx,yy+180),fill='#3a4555',width=1)
 d.line([(cx+x,cy-y) for x,y in points]+[(cx+points[0][0],cy-points[0][1])],fill='#64ddf4',width=4)
 d.ellipse((cx-r,610-r,cx+r,610+r),outline='#ffb74c',width=4)
 shoelace=abs(sum(points[j][0]*points[(j+1)%256][1]-points[(j+1)%256][0]*points[j][1] for j in range(256)))/2
 rows.append({'elevation_degrees':elev,'projected_ground_axis_ratio':math.sin(theta),'polygon_area_ratio_to_pi_r2':shoelace/(math.pi*r*r),'billboard_axis_ratio':1,'samples':256})
 d.text((cx-140,422),f'Ground ring axis ratio: {math.sin(theta):.4f}',font=small,fill='#64ddf4')
 d.text((cx-140,800),'Camera-facing ring axis ratio: 1.0000',font=small,fill='#ffb74c')
d.text((28,845),'A circular image can preserve its screen silhouette while failing the intended ground-plane relationship.',font=small,fill='#b5c5db')
im.save(O/'projection-comparison.png')
src=Image.open(O/'roblox-docs-explosion-atlas.png');a=np.array(src.convert('RGBA'));h,w=a.shape[:2];assert w%8==0 and h%8==0
tw,th=w//8,h//8;tiles=[]
for i in range(64):
 q=a[(i//8)*th:(i//8+1)*th,(i%8)*tw:(i%8+1)*tw];alpha=q[:,:,3].astype(float)/255
 mask=alpha>10/255;ys,xs=np.where(mask)
 rgb=q[:,:,:3].astype(float)/255;lum=rgb@np.array([.2126,.7152,.0722]);weights=lum*alpha;total=weights.sum()
 tiles.append({'row_major_cell':i,'alpha_over_10_pixels':int(mask.sum()),'alpha_over_10_bbox':None if not len(xs) else [int(xs.min()),int(ys.min()),int(xs.max())+1,int(ys.max())+1],'alpha_over_10_touches_cell_edge':bool(mask[0].any() or mask[-1].any() or mask[:,0].any() or mask[:,-1].any()),'display_rgb_luminance_alpha_sum':float(total),'luminance_alpha_centroid':None if total==0 else [float((weights*np.arange(tw)[None,:]).sum()/total),float((weights*np.arange(th)[:,None]).sum()/total)]})
sheet=Image.new('RGB',(1024,600),(24,28,36));dd=ImageDraw.Draw(sheet)
for j,i in enumerate([0,3,7,10,18,30,45,63]):
 tile=src.crop(((i%8)*tw,(i//8)*th,(i%8+1)*tw,(i//8+1)*th)).convert('RGBA').resize((256,256),Image.Resampling.NEAREST)
 x=j%4*256;y=j//4*300;sheet.paste(tile,(x,y+35),tile);dd.text((x+8,y+7),f'Row-major cell {i}',font=font,fill='white')
sheet.save(O/'atlas-selected-cells.png')
result={'executed_utc':datetime.now(timezone.utc).isoformat(),'projection':rows,'atlas':{'source_mode':src.mode,'size':[w,h],'cell_size':[tw,th],'cells_measured':64,'cells_with_alpha_edge_contact':sum(x['alpha_over_10_touches_cell_edge'] for x in tiles),'peak_weighted_display_luminance_cell':max(tiles,key=lambda x:x['display_rgb_luminance_alpha_sum'])['row_major_cell'],'tiles':tiles},'limits':['Original mathematical projection, not engine render.','One official documentation still inspected; crops do not count as new source images.','Row-major cell order used for inspection; no actual particle playback.','Display RGB weighted luminance is not physical light energy.','Alpha threshold10 is a diagnostic choice, not a universal gutter specification.']}
(L/'Records/particle-lab007.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps({'projection':rows,'atlas_mode':src.mode,'atlas_size':[w,h],'edge_cells':result['atlas']['cells_with_alpha_edge_contact'],'peak_cell':result['atlas']['peak_weighted_display_luminance_cell']}))
