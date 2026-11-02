from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records'
def load(p):return json.loads(p.read_text(encoding='utf-8'))
def save(p,o):p.write_text(json.dumps(o,indent=2,ensure_ascii=False),encoding='utf-8')
manifest=load(L/'manifest.json');source=load(R/'session004-sources.json');review=load(R/'session004-evidence-review.json');audit=load(R/'session004-independent-audit.json')
for entry in manifest['entries']:
 if entry['path'].startswith('42 '):entry['evidence']='Primary participant interview body read; figures and finished sequence not inspected. Original proposed production experiment; no implementation test.'
for entry in source['new_studies']:
 if entry['path'].startswith('42 '):entry['evidence']='Primary participant interview body read; figures and finished sequence not inspected. Original proposed production experiment; no implementation test.'
if not any(c['study']==42 for c in review['claims']):review['claims'].append(dict(study=42,check='Participant interview identifies animation-led source/target transitions and an actual studio blur comparison.',limit='Article body only; no figure/finished-sequence review, renderer feature claim or SMASH implementation.',next='Compare body-only and layered transition exports using approved rigid R6; verify return-state cleanup.'))
lead=load(R/'session004-future-source-lead.json');source['future_leads']=[lead]
source['additional_discovery_limits']='Jin Kum creator-linked storyboard reel was metadata-checked only and is not included in downloaded/visually reviewed source counts.'
start=datetime.fromisoformat('2026-10-25T10:59:27+00:00');end=datetime.now(timezone.utc);minutes=(end-start).total_seconds()/60
source.update(session_end_utc=end.isoformat(),active_minutes_own_session=minutes,time_accounting='Own continuous research, writing and verification interval; no idle sleep, no unrelated tasks, no parallel-agent time summed. Root owns campaign accounting.')
save(L/'manifest.json',manifest);save(R/'session004-sources.json',source);save(R/'session004-evidence-review.json',review)
paths=[L/'manifest.json',L/'source-ledger.json',R/'session004-sources.json',R/'session004-media-receipt.json',R/'session004-video-samples.json',R/'session004-evidence-review.json',R/'session004-independent-audit.json',R/'session004-future-source-lead.json']
receipt=dict(session='004',owner_lane='Cinematics and R6 Combat',start_utc=start.isoformat(),end_utc=end.isoformat(),active_minutes=minutes,idle_sleep_seconds=0,parallel_time_added=False,outputs=manifest['session004'],lane_totals={k:manifest[k] for k in ['studies','markdown_count','original_study_words']},audit=audit,record_hashes={str(p.relative_to(L)).replace('\\','/'):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},limits=['No continuous playback or audio review','Requested source timestamps are not independently recorded decoder PTS','Distinct decoded JPEG pixel hashes do not prove distinct animation poses','No R6, Studio, Eclipse, Forge or gameplay implementation test','Candidate character sketches do not change roster or rules','Jin Kum future lead is metadata only'],status='complete')
save(R/'session004-receipt.json',receipt)
print(json.dumps({k:receipt[k] for k in ['start_utc','end_utc','active_minutes','outputs','lane_totals']},indent=2))
