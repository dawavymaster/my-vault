from pathlib import Path
from datetime import datetime,timezone
import json,hashlib

R=Path(__file__).resolve().parent;D=R.parent
now=datetime.now(timezone.utc).isoformat()
read=lambda p:json.loads(p.read_text(encoding='utf-8'))
manifest=read(D/'manifest.json');session=read(R/'session005-audit.json')
validation=read(D/'validation.json');quality=read(R/'quality-audit.json')
images=read(R/'session005-image-integrity.json');events=read(R/'session005-event-results.json')
visual=read(R/'session005-visual-checks.json');tasks=read(R/'session005-review-tasks.json')
media_queue=read(R/'session005-discovered-media.json');ledger=read(D/'source-ledger.json')
errors=[]
for entry in manifest['studies']+manifest['support_files']:
    if hashlib.sha256((D/entry['file']).read_bytes()).hexdigest()!=entry['sha256']:errors.append('stale markdown hash: '+entry['file'])
for media in manifest['reference_media']:
    if hashlib.sha256((D/media['file']).read_bytes()).hexdigest()!=media['sha256']:errors.append('stale reference hash: '+media['file'])
for task in tasks['tasks']:
    for item in task['inputs']:
        if hashlib.sha256((D/item['path']).read_bytes()).hexdigest()!=item['sha256']:errors.append('stale task input: '+item['path'])
for sid in ('session001','session002','session003','session004'):
    if read(R/f'{sid}-audit.json')!=next(s for s in manifest['sessions'] if s['session_id']==sid):errors.append('prior audit mismatch: '+sid)
errors.extend(validation['errors'])
if not images['all_pass']:errors.append('image integrity')
if events['checks_passed']!=4 or not events['known_bad_comparator']['loses_valid_action']:errors.append('event fixture')
if not visual['passes'] or visual['calculated_sum']!=262:errors.append('visual arithmetic')
if quality['source_anchor_over_200']:errors.append('source capsules exceed budget')
if quality['exact_prose_duplicates']:errors.append('exact prose duplicates')
primary=[x for x in ledger['read_sources'] if x['source_kind']=='primary']
community=[x for x in ledger['read_sources'] if x['source_kind']=='community-anecdote']
assert len(primary)==48 and len(community)==2
assert not errors,errors
session.update(session_end_utc=now,session_elapsed_minutes=round((datetime.fromisoformat(now)-datetime.fromisoformat(session['session_start_utc'])).total_seconds()/60,2),final_checks=f"{manifest['markdown_count']} Markdown hashes, all reference hashes and 13 task-input hashes agree; four prior session audits preserved; {validation['local_links_checked']} local links pass. Four synthetic event cases and one official-still arithmetic check passed; no game or model trial.")
(R/'session005-audit.json').write_text(json.dumps(session,indent=2,ensure_ascii=False),encoding='utf-8')
manifest.update(session_end_utc=now,updated_utc=now,session_elapsed_minutes=session['session_elapsed_minutes'])
manifest['sessions']=[s if s['session_id']!='session005' else session for s in manifest['sessions']]
manifest['child_active_minutes_across_sessions']=round(sum(s['session_elapsed_minutes'] for s in manifest['sessions']),2)
(D/'manifest.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False),encoding='utf-8')
receipt=dict(
 session_id='session005',completed_utc=now,actual_child_start_utc=session['session_start_utc'],actual_child_end_utc=now,child_active_minutes=session['session_elapsed_minutes'],time_note='Actual child interval; parent owns campaign duration and must not add overlapping helper time.',
 new_studies=8,new_study_words=session['added_study_words'],new_feedback_lab_words=next(x['words'] for x in manifest['support_files'] if x['file']=='SESSION005_FEEDBACK_LAB.md'),proposed_review_tasks=len(tasks['tasks']),hashed_task_inputs=sum(len(t['inputs']) for t in tasks['tasks']),task_status='Proposed, unattempted and unscored; no Claude or player trial.',
 track_studies=manifest['study_count'],track_study_words=manifest['study_words'],track_markdown=manifest['markdown_count'],new_primary_source_entries=10,new_community_reports=1,track_primary_sources=len(primary),track_community_sources=len(community),source_novelty_limit=session['source_novelty_limit'],community_corroboration='Staff release note confirms historical tooltip scrolling; the report-specific configuration and suggested fix remain untested.',
 official_ui_stills_inspected=3,rendered_presentation_stills_inspected=2,primary_pdfs_downloaded=1,reference_bytes_added=session['new_reference_bytes_retained'],new_media_links_discovered=len(media_queue['items']),new_media_links_viewed=0,continuous_footage_viewed=0,audio_reviewed=0,live_game_changes=0,claude_evaluation_runs=0,
 local_synthetic_event_cases_executed=4,known_bad_comparator_exposed=True,official_still_arithmetic_checks=1,
 local_links_checked=validation['local_links_checked'],link_metadata_hash_errors=errors,image_integrity_pass=images['all_pass'],exact_normalized_paragraph_duplicates=0,prior_markdown_compared=quality['prior_markdown_files_checked'],duplicate_check_limit=quality['method'],
 principal_findings=[
  'A twitch or double impact can originate in duplicate presentation or track ownership, not necessarily an animation curve.',
  'Undo needs an explicit whole-action scope; incident acknowledgement must remain distinct from condition resolution.',
  'Puzzle audio must distinguish accepted action, changed state and completion while preserving thinking time.',
  'Tactile Foley families need object/action/surface meaning and stable variation, not a target file count.',
  'Reading alternatives and combined settings must preserve decision meaning, focus and restoration under current owner constraints.',
  'A primary staff record can corroborate a historical capability without proving an anecdotal report is resolved.'
 ],
 limits=['No sound was heard, no continuous footage viewed and no live behavior changed.','Five visual reviews are three official UI screenshots and two PDF page renders; the PDF container is not a sixth review.','Synthetic event checks validate only the stipulated toy identity contract; one arithmetic check validates only the pictured count sum.','Ten source entries are new to this track, not claimed globally novel across the vault.','Three studio-referred media links remain discovery-only; web retrieval failure is not a claim that logged-in browser access is unavailable.','Shared indexes, project rules and all prior session receipts remain untouched.'],
 artifact_hashes={p.relative_to(D).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in [D/'manifest.json',D/'validation.json',D/'source-ledger.json',R/'quality-audit.json',R/'session005-audit.json',R/'session005-image-integrity.json',R/'session005-event-results.json',R/'session005-visual-checks.json',R/'session005-review-tasks.json',R/'session005-differentiation.json',R/'session005-discovered-media.json']}
)
(R/'session005-receipt.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps({k:v for k,v in receipt.items() if k not in ('artifact_hashes','principal_findings','limits','duplicate_check_limit')},indent=2))
