"""Numeric capture-phase sweep. These are not exported atlases or engine tests."""
from pathlib import Path
import datetime,json
import numpy as np
import phase_lab as P

ROOT=Path(__file__).resolve().parent
rows=[]
for count in [8,16,32,64]:
    step=1.2/count;offsets=np.linspace(0,step,1001,endpoint=False)
    times=offsets[:,None]+np.arange(count)[None,:]*step
    peaks=P.accent(times).max(axis=1)
    rows.append({'cells':count,'gridStepSeconds':step,'offsetsEvaluated':len(offsets),'offsetDomain':'[0,gridStepSeconds)','fixedOriginCapturedPeak':float(P.accent(np.arange(count)*step).max()),'worstOffsetCapturedPeak':float(peaks.min()),'bestOffsetCapturedPeak':float(peaks.max()),'evaluatedOffsetsAtLeastPoint8':int((peaks>=.8).sum()),'note':'Fraction of enumerated source-grid offsets, not a measured detection probability.'})
tests=[{'name':'fixed16 agrees with original export metric','passed':abs(rows[1]['fixedOriginCapturedPeak']-.5689263134456501)<1e-12},
       {'name':'doubling16 to32 still misses selected point8 threshold at fixed origin','passed':rows[2]['fixedOriginCapturedPeak']<.8},
       {'name':'64 fixed-origin captures chosen high threshold','passed':rows[3]['fixedOriginCapturedPeak']>=.8}]
r={'checkedUtc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source':'Exact same analytic accent envelope as exported comparison; no geometry, color, alpha or seed edit','rows':rows,'threshold':.8,'thresholdMeaning':'Chosen diagnostic scalar envelope level, not human salience or Roblox brightness','tests':tests,'runtime':'UNTESTED','imagesCreated':0}
(ROOT/'sampling-sensitivity.json').write_text(json.dumps(r,indent=2),encoding='utf-8');print(json.dumps(r,indent=2));assert all(x['passed'] for x in tests)
