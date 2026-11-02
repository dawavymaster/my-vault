from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records'
def load(p):return json.loads(p.read_text(encoding='utf-8'))
def save(p,v):p.write_text(json.dumps(v,indent=2,ensure_ascii=False),encoding='utf-8')
start=datetime.fromisoformat('2026-10-25T10:29:35+00:00');end=datetime.now(timezone.utc)
manifest=load(L/'manifest.json');audit=load(R/'session003-independent-audit.json');source=load(R/'session003-sources.json');review=load(R/'session003-evidence-review.json')
manifest['session003']['offline_contact_math_cases']=8
manifest['session003']['offline_camera_projection_cases']=4
source['summary']=manifest['session003']
source['session_end_utc']=end.isoformat();source['active_minutes_own_session']=(end-start).total_seconds()/60
source['time_accounting']='Own continuous research/writing/verification elapsed time only; no idle sleep and no parallel-agent sum. Root campaign accounting remains parent-owned.'
for finding in review['findings']:
 if finding['file'].startswith('34 '):finding['assessment']='Eight offline rigid-point cases and four pinhole-camera projection cases actually executed. Explicitly excludes full rig, sole plane, collision, rendered footage, Roblox viewport output, Blender, Studio and runtime validation.'
save(L/'manifest.json',manifest);save(R/'session003-sources.json',source);save(R/'session003-evidence-review.json',review)
receipt=dict(session='003',owner_lane='Cinematics and R6 Combat',start_utc=start.isoformat(),end_utc=end.isoformat(),active_minutes=(end-start).total_seconds()/60,parallel_time_added=False,idle_sleep_seconds=0,outputs=manifest['session003'],lane_totals={k:manifest[k] for k in ['studies','markdown_count','original_study_words']},audit=audit,records={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [L/'manifest.json',L/'source-ledger.json',R/'session003-sources.json',R/'session003-media-receipt.json',R/'session003-video-samples.json',R/'session003-contact-math.json',R/'session003-evidence-review.json',R/'session003-independent-audit.json']},limits=['No continuous video or audio review','No live-game changes or installed-tool operation','Offline mathematical checks are not R6/Roblox/Blender implementation validation','Unavailable trailer/PDF candidates were not counted as reviewed sources'])
save(R/'session003-receipt.json',receipt)
print(json.dumps({k:receipt[k] for k in ['start_utc','end_utc','active_minutes','outputs','lane_totals']},indent=2))
