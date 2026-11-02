from pathlib import Path
from datetime import datetime,timezone
import json,hashlib

R=Path(__file__).resolve().parent;D=R.parent
now=datetime.now(timezone.utc).isoformat()
manifest=json.loads((D/'manifest.json').read_text(encoding='utf-8'))
session=json.loads((R/'session004-audit.json').read_text(encoding='utf-8'))
validation=json.loads((D/'validation.json').read_text(encoding='utf-8'))
quality=json.loads((R/'quality-audit.json').read_text(encoding='utf-8'))
images=json.loads((R/'session004-image-integrity.json').read_text(encoding='utf-8'))
graph=json.loads((R/'session004-route-results.json').read_text(encoding='utf-8'))
ledger=json.loads((D/'source-ledger.json').read_text(encoding='utf-8'))
errors=[]
for entry in manifest['studies']+manifest['support_files']:
    actual=hashlib.sha256((D/entry['file']).read_bytes()).hexdigest()
    if actual!=entry['sha256']:errors.append('stale markdown hash: '+entry['file'])
for media in manifest['reference_media']:
    actual=hashlib.sha256((D/media['file']).read_bytes()).hexdigest()
    if actual!=media['sha256']:errors.append('stale reference hash: '+media['file'])
for sid in ('session001','session002','session003'):
    previous=json.loads((R/f'{sid}-audit.json').read_text(encoding='utf-8'))
    if previous!=next(s for s in manifest['sessions'] if s['session_id']==sid):errors.append('prior audit mismatch: '+sid)
if validation['errors']:errors.extend(validation['errors'])
if not images['all_pass']:errors.append('image integrity failure')
if graph['checks_passed']!=3:errors.append('graph check mismatch')
if quality['source_anchor_over_200']:errors.append('source capsule over budget')
if quality['exact_prose_duplicates']:errors.append('exact prose duplicates')
assert not errors,errors
session.update(session_end_utc=now,session_elapsed_minutes=round((datetime.fromisoformat(now)-datetime.fromisoformat(session['session_start_utc'])).total_seconds()/60,2),final_checks=f"{manifest['markdown_count']} Markdown hashes and all reference hashes agree; prior three session audits preserved; {validation['local_links_checked']} local links checked; image integrity and three synthetic topology checks passed. No runtime, player or Claude trial.")
(R/'session004-audit.json').write_text(json.dumps(session,indent=2,ensure_ascii=False),encoding='utf-8')
manifest.update(session_end_utc=now,updated_utc=now,session_elapsed_minutes=session['session_elapsed_minutes'])
manifest['sessions']=[s if s['session_id']!='session004' else session for s in manifest['sessions']]
manifest['child_active_minutes_across_sessions']=round(sum(s['session_elapsed_minutes'] for s in manifest['sessions']),2)
(D/'manifest.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False),encoding='utf-8')
receipt=dict(
 session_id='session004',completed_utc=now,actual_child_start_utc=session['session_start_utc'],actual_child_end_utc=now,child_active_minutes=session['session_elapsed_minutes'],time_note='Actual child active interval. Parent owns campaign accounting; overlapping helper intervals must not be added.',
 new_studies=8,new_study_words=session['added_study_words'],new_environment_lab_words=next(x['words'] for x in manifest['support_files'] if x['file']=='SESSION004_ENVIRONMENT_LAB.md'),written_exercises=6,written_exercises_status='Proposed and unattempted; no model or player score.',
 track_studies=manifest['study_count'],track_study_words=manifest['study_words'],track_markdown=manifest['markdown_count'],primary_source_entries_added=8,prior_vault_source_rereads=1,fresh_primary_anchors_after_focused_prior_search=7,source_novelty_limit=session['source_novelty_limit'],
 official_stills_reviewed_added=6,gif_frames_sampled_added=1,reference_bytes_added=session['new_reference_bytes_retained'],continuous_footage_viewed=0,audio_reviewed=0,live_game_changes=0,claude_evaluation_runs=0,local_synthetic_graph_cases_executed=3,synthetic_scope='Unweighted reachability and edge count only; no geometry, timing, collision, flight, player or model simulation.',
 local_links_checked=validation['local_links_checked'],link_metadata_hash_errors=errors,image_integrity_pass=images['all_pass'],exact_normalized_paragraph_duplicates=0,prior_markdown_compared=quality['prior_markdown_files_checked'],duplicate_check_limit=quality['method'],
 principal_findings=[
  'Finished map art must preserve movement, visibility and camera promises separately; successful import is not encounter acceptance.',
  'Moving routes need occupancy and observer-information contracts beyond stable-state connectivity.',
  'Landmark attraction, orientation and reachable access are different promises; screenshots do not prove navigation.',
  'Historical Split diagrams and Pearl revisions support design questions, not current balance or scale measurements.',
  'Fair Claude evaluation must grade delivered evidence and accept valid alternative methods; known good/bad/unknown examples calibrate graders.'
 ],
 limits=['Only six official stills and one GIF frame were visually reviewed in this session.','One Tsushima source was deliberately reread; no claim of eight globally new discoveries.','No audio, continuous footage, player study, Claude evaluation or runtime implementation was performed.','Original exercises and map scenarios are proposed; local graph checks validate only their invented topology.','No shared root files, owner rules, live game, accounts or installed software changed.'],
 artifact_hashes={p.relative_to(D).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in [D/'manifest.json',D/'validation.json',D/'source-ledger.json',R/'quality-audit.json',R/'session004-audit.json',R/'session004-image-integrity.json',R/'session004-route-results.json',R/'session004-differentiation.json']}
)
(R/'session004-receipt.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps({k:v for k,v in receipt.items() if k not in ('artifact_hashes','principal_findings','limits','duplicate_check_limit')},indent=2))
