"""Expose the uncaptured head stop/fade between two stored atlas cells."""
from pathlib import Path
import datetime,json,math
import numpy as np
from PIL import Image,ImageDraw,ImageFont
import moving_lab as M
R=Path(__file__).resolve().parent;s=json.loads((R/'spec-long.json').read_text());times=[.675,.7,.72,.74,.75]
sheet=Image.new('RGB',(1200,544),(6,10,18));draw=ImageDraw.Draw(sheet);font=ImageFont.truetype('C:/Windows/Fonts/consola.ttf',13);rows=[]
for row,mode in enumerate(['analytic','held export']):
 for col,t in enumerate(times):
  i=int(math.floor((t+1e-12)/.075));source=t if mode=='analytic' else i*.075
  a=M.rgba(source,s) if mode=='analytic' else np.array(Image.open(R/'long'/f'{i:03d}.png'))
  sheet.paste(M.preview(a),(col*240,row*272));draw.text((col*240+3,row*272+245),f'{mode} t={t:.3f}',font=font,fill=(225,235,245))
  st=M.state(source,s);rows.append({'mode':mode,'displaySeconds':t,'sourceSeconds':source,'headAlpha':st['headAlpha'],'tip':st['tip']})
sheet.save(R/'stop-clock-comparison.png')
checks=[{'name':'source head is off by0.74','passed':M.state(.74,s)['headAlpha']==0.}, {'name':'0.74 held export still has its0.675 head','passed':M.state(.675,s)['headAlpha']>0}, {'name':'next0.75 stored cell has no head','passed':M.state(.75,s)['headAlpha']==0}]
report={'checkedUtc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'rows':rows,'tests':checks,'passed':sum(x['passed'] for x in checks),'total':len(checks),'scope':'Offline equal-dwell hard-hold diagnostic, not Roblox playback. Targeted snapshots are original render evaluations, not extra source videos.'}
(R/'stop-clock-probe.json').write_text(json.dumps(report,indent=2),encoding='utf-8');print(json.dumps(report,indent=2));assert report['passed']==report['total']
