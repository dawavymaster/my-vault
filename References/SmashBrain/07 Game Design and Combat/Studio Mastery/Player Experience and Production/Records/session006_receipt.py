from pathlib import Path
from datetime import datetime,timezone
import json,hashlib

R=Path(__file__).resolve().parent;D=R.parent
read=lambda p:json.loads(p.read_text(encoding='utf-8'))
hashfile=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
manifest=read(D/'manifest.json');session=read(R/'session006-audit.json')
validation=read(D/'validation.json');quality=read(R/'quality-audit.json')
images=read(R/'session006-image-integrity.json');tasks=read(R/'session006-review-tasks.json')
ledger=read(D/'source-ledger.json');diff=read(R/'session006-differentiation.json')
errors=[]
for e in manifest['studies']+manifest['support_files']:
 if hashfile(D/e['file'])!=e['sha256']:errors.append('stale markdown hash: '+e['file'])
for item in manifest['reference_media']:
 if hashfile(D/item['file'])!=item['sha256']:errors.append('stale media hash: '+item['file'])
for task in tasks['tasks']:
 for item in task['inputs']:
  if hashfile(D/item['path'])!=item['sha256']:errors.append('stale task input: '+item['path'])
for sid in ('session001','session002','session003','session004','session005'):
 if read(R/f'{sid}-audit.json')!=next(s for s in manifest['sessions'] if s['session_id']==sid):errors.append('changed historical audit: '+sid)
# Existing prior study packets remain valid; their support/source files can legitimately evolve.
old_tasks=read(R/'session005-review-tasks.json')
for task in old_tasks['tasks']:
 for item in task['inputs']:
  if item['path'][:2].isdigit() and hashfile(D/item['path'])!=item['sha256']:errors.append('changed prior study input: '+item['path'])
if quality['source_anchor_over_200']:errors.append('source capsules exceed budget')
if quality['exact_prose_duplicates']:errors.append('exact normalized prose duplicates')
if not images['all_pass']:errors.append('new image integrity')
errors.extend(validation['errors'])
primary=[s for s in ledger['read_sources'] if s['source_kind']=='primary']
community=[s for s in ledger['read_sources'] if s['source_kind']=='community-anecdote']
assert len(primary)==57 and len(community)==3
assert len(tasks['tasks'])==8
assert not errors,errors
now=datetime.now(timezone.utc).isoformat()
session.update(session_end_utc=now,session_elapsed_minutes=round((datetime.fromisoformat(now)-datetime.fromisoformat(session['session_start_utc'])).total_seconds()/60,2),final_checks=f"{manifest['markdown_count']} Markdown hashes and all reference hashes agree; 17 new task-input hashes agree; five prior session audits and previous study packet hashes preserved; {validation['local_links_checked']} local links pass. Two new stills decode. No model/player/runtime trial.")
(R/'session006-audit.json').write_text(json.dumps(session,indent=2,ensure_ascii=False),encoding='utf-8')
manifest.update(session_end_utc=now,updated_utc=now,session_elapsed_minutes=session['session_elapsed_minutes'])
manifest['sessions']=[session if s['session_id']=='session006' else s for s in manifest['sessions']]
manifest['child_active_minutes_across_sessions']=round(sum(s['session_elapsed_minutes'] for s in manifest['sessions']),2)
(D/'manifest.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False),encoding='utf-8')
receipt=dict(session_id='session006',completed_utc=now,actual_child_start_utc=session['session_start_utc'],actual_child_end_utc=now,child_active_minutes=session['session_elapsed_minutes'],time_note='Observed child start after context recovery; unrecorded earlier work excluded. Parent must not add concurrent helper duration.',new_studies=8,new_study_words=session['added_study_words'],new_lab_words=next(s['words'] for s in manifest['support_files'] if s['file']=='SESSION006_GENRE_LAB.md'),proposed_review_tasks=8,hashed_task_inputs=sum(len(t['inputs']) for t in tasks['tasks']),task_status='Unattempted and unscored; no model or player trial.',new_empty_review_form=True,track_studies=manifest['study_count'],track_study_words=manifest['study_words'],track_markdown=manifest['markdown_count'],new_primary_source_entries=9,new_community_reports=1,new_distinct_source_pages=9,source_count_note='S51 staff testimony and C03 participant report are evidence classes from the same AMA page. Staff identity presented in AMA, not independently audited.',track_primary_entries=len(primary),track_community_entries=len(community),source_novelty_limit=diff['novelty_limit'],targeted_prior_files=diff['targeted_prior_files'],exact_source_url_hits=diff['exact_source_url_hits'],new_stills_inspected=2,reference_bytes_added=session['new_reference_bytes_retained'],continuous_footage_viewed=0,audio_reviewed=0,live_game_changes=0,claude_evaluation_runs=0,player_trials=0,local_links_checked=validation['local_links_checked'],link_metadata_hash_errors=errors,image_integrity_pass=images['all_pass'],exact_normalized_paragraph_duplicates=0,prior_markdown_compared=quality['prior_markdown_files_checked'],duplicate_check_limit=quality['method'],principal_findings=[
'A perspective correction suitable for single-player play can contradict a competitive defender; compare all views before changing mechanics.',
'Fair individual attacks can create conflicting simultaneous response requirements; review composition separately from performance.',
'Shared resources need disagreement, unavailable communication and departure cases; an anecdote is not a mandate for host control or voting.',
'Challenge variants require configuration and continuation receipts before assigning causes or claiming replay value.',
'Optional mastery loops should isolate planning and control barriers without forcing practice after losses.',
'Release convergence depends on completion obligations and dependencies, not visible asset counts.',
'Rule changes can invalidate experienced players’ inferences even when controls remain familiar.',
'Session closure requires truthful outcome and persistence communication with voluntary continuation.'
],limits=['Two official historical stills reviewed; no motion, audio, client interaction or measured game performance.','Eight genre review tasks and the empty review form are practical guidance, not demonstrated Claude competence.','No player learning, enjoyment, retention or causal success finding.','Exact URL novelty check covers four earlier owned collections, not the whole vault or URL variants.','No shared root files, live game, accounts, installations or E-RIDE changes.'],artifact_hashes={p.relative_to(D).as_posix():hashfile(p) for p in [D/'manifest.json',D/'validation.json',D/'source-ledger.json',R/'quality-audit.json',R/'session006-audit.json',R/'session006-image-integrity.json',R/'session006-review-tasks.json',R/'session006-differentiation.json',R/'session006-evidence-claims.json',R/'session006_packet_template.json']})
(R/'session006-receipt.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps({k:v for k,v in receipt.items() if k not in ('artifact_hashes','principal_findings','limits','duplicate_check_limit')},indent=2))
