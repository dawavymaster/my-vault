from pathlib import Path
from datetime import datetime,timezone
import subprocess,hashlib,json
import numpy as np
V=Path('C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain');L=V/'01 Cutscenes/Studio Mastery/Visual Evidence and Character Studies'
ff='C:/Users/hayks/AppData/Local/Programs/Python/Python312/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe'
p=L/'Media/Forge-ghosty-2025594406410346696.mp4'
times=[3,3.05,3.1,3.15,3.2,3.25,3.3,3.35,3.4,3.45,3.5,3.55]
rows=[]
for t in times:
 raw=subprocess.run([ff,'-v','error','-ss',str(t),'-i',str(p),'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True,check=True).stdout
 a=np.frombuffer(raw,dtype=np.uint8).reshape(540,960,3)
 crop=a[40:500,:,:]
 rows.append(dict(target_seconds=t,decoded_rgb_sha256=hashlib.sha256(raw).hexdigest(),fraction_all_rgb_at_least_245_full=float(np.mean(np.all(a>=245,axis=2))),fraction_all_rgb_at_least_245_center_crop=float(np.mean(np.all(crop>=245,axis=2))),mean_encoded_rgb=float(a.mean())))
result=dict(measured_utc=datetime.now(timezone.utc).isoformat(),source=str(p),source_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),decoder='FFmpeg7.1 rgb24 no resizing',frame_dimensions=[960,540],crop_xyxy=[0,40,960,500],threshold='all three encoded eight-bit RGB channels at least245',purpose='Descriptive bright-area coverage in a delivered video; no luminance, HDR, alpha, overdraw, GPU cost, flash-frequency compliance or visual quality measurement.',sampling='Nominal extraction targets, not actual PTS. Duplicate decoded content is reported, never claimed as unique motion evidence.',samples=rows,unique_decoded_rgb_hashes=len({r['decoded_rgb_sha256'] for r in rows}),tests_executed=0)
(L/'session004-bright-area.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps({'unique_decoded_hashes':result['unique_decoded_rgb_hashes'],'coverage':[{'t':r['target_seconds'],'crop_percent':round(r['fraction_all_rgb_at_least_245_center_crop']*100,2)} for r in rows]},indent=2))
