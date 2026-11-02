"""Fresh-process regeneration comparison; leaves original images unchanged."""
from pathlib import Path
import json,datetime,hashlib
import numpy as np
from PIL import Image
import pulse_lab as lab

root=Path(__file__).resolve().parent
checks=[]
for version,manifest,folder in [('v1','pulse-manifest.json','frames'),('v2','pulse-manifest-v2.json','frames-v2')]:
    spec=json.loads((root/manifest).read_text(encoding='utf-8'))
    for i,t in enumerate(spec['frameTimesSeconds']):
        path=root/folder/f'{i:03d}.png'
        before=hashlib.sha256(path.read_bytes()).hexdigest()
        loaded=np.array(Image.open(path).convert('RGBA'))
        fresh=lab.rgba(t,spec)
        checks.append({'version':version,'frame':i,'identicalDecodedRgba':bool(np.array_equal(loaded,fresh)),
                       'originalFileUnchanged':before==hashlib.sha256(path.read_bytes()).hexdigest()})
report={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'checks':checks,
        'passed':all(c['identicalDecodedRgba'] and c['originalFileUnchanged'] for c in checks),
        'scope':'Fresh Python process, same installed libraries and machine. Does not establish cross-platform bit identity.'}
(root/'repeatability-results.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
assert report['passed']
print(f"{len(checks)} of {len(checks)} decoded frame arrays match in a fresh process; files unchanged")
