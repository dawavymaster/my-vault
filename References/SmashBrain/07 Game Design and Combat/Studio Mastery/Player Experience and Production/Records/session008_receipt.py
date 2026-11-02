from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
R=Path(__file__).resolve().parent;D=R.parent
read=lambda p:json.loads(p.read_text(encoding='utf-8'))
write=lambda p,o:p.write_text(json.dumps(o,indent=2,ensure_ascii=False),encoding='utf-8')
hashfile=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
m=read(D/'manifest.json');s=read(R/'session008-audit.json');v=read(D/'validation.json');q=read(R/'quality-audit.json')
tasks=read(R/'session008-review-tasks.json');images=read(R/'session008-image-integrity.json');diff=read(R/'session008-differentiation.json');ledger=read(D/'source-ledger.json');base=read(R/'manifest-session007-snapshot.json')
errors=[]
for e in m['studies']+m['support_files']:
 if hashfile(D/e['file'])!=e['sha256']:errors.append('stale markdown: '+e['file'])
for item in m['reference_media']:
 if hashfile(D/item['file'])!=item['sha256']:errors.append('stale media: '+item['file'])
for task in tasks['tasks']:
 for item in task['inputs']:
  if hashfile(D/item['path'])!=item['sha256']:errors.append('stale task input: '+item['path'])
for sid in ('session001','session002','session003','session004','session005','session006','session007'):
 if read(R/f'{sid}-audit.json')!=next(row for row in m['sessions'] if row['session_id']==sid):errors.append('historical audit mismatch: '+sid)
for e in base['studies']:
 if hashfile(D/e['file'])!=e['sha256']:errors.append('changed prior study: '+e['file'])
for task in read(R/'session007-review-tasks.json')['tasks']:
 for item in task['inputs']:
  if item['path'][:2].isdigit() and hashfile(D/item['path'])!=item['sha256']:errors.append('changed previous task input: '+item['path'])
if q['source_anchor_over_200']:errors.append('source capsule budget')
if q['exact_prose_duplicates']:errors.append('exact paragraph duplication')
if not images['all_pass']:errors.append('image integrity')
errors.extend(v['errors'])
primary=[x for x in ledger['read_sources'] if x['source_kind']=='primary'];community=[x for x in ledger['read_sources'] if x['source_kind']=='community-anecdote']
assert len(primary)==70 and len(community)==3
assert m['study_count']==70 and m['markdown_count']==81
assert len(tasks['tasks'])==8 and len(images['images'])==3
assert s['added_study_words']==m['study_words']-base['study_words']
assert next(x for x in primary if x['id']=='S65')['prior_vault_reused_source']
assert not errors,errors
now=datetime.now(timezone.utc).isoformat();minutes=round((datetime.fromisoformat(now)-datetime.fromisoformat(s['session_start_utc'])).total_seconds()/60,2)
s.update(session_end_utc=now,session_elapsed_minutes=minutes,final_checks=f"{m['markdown_count']} Markdown and all reference hashes agree; eight new task input hashes agree; seven historical audits and all62priorstudies preserved; {v['local_links_checked']} local links pass; three new stills decode. No model/player/runtime/audio trial.")
write(R/'session008-audit.json',s)
m.update(session_end_utc=now,updated_utc=now,session_elapsed_minutes=minutes)
m['sessions']=[s if row['session_id']=='session008' else row for row in m['sessions']]
m['child_active_minutes_across_sessions']=round(sum(row['session_elapsed_minutes'] for row in m['sessions']),2)
write(D/'manifest.json',m)
receipt=dict(session_id='session008',actual_child_start_utc=s['session_start_utc'],actual_child_end_utc=now,child_active_minutes=minutes,time_note='Observed child start13:01:40UTC; rootstart12:59:29 is not child work. No sleeps or idle gaps included. Parent must not add parallel helper duration.',new_studies=8,new_study_ids=list(range(63,71)),new_study_words=s['added_study_words'],new_lab_words=next(x['words'] for x in m['support_files'] if x['file']=='SESSION008_FEEDBACK_TRUTH_LAB.md'),new_markdown_files=9,track_studies=m['study_count'],track_study_words=m['study_words'],track_markdown=m['markdown_count'],new_to_track_primary_entries=7,new_primary_urls_absent_from_targeted_prior_collections=6,known_prior_primary_anchors_reread=['S65'],new_article_pages=7,new_presentations_text_read=0,source_count_note='Seven entries newly added to this track; Santa Monica S65 is a known prior-vault source reread with one newly inspected image. No exhaustive global novelty claim.',track_primary_entries=len(primary),track_community_entries=len(community),new_community_reports=0,targeted_prior_files=diff['targeted_prior_files'],exact_source_url_hits=diff['exact_source_url_hits'],novelty_limit=diff['novelty_limit'],new_stills_inspected=3,new_still_bytes_retained=s['new_reference_bytes_retained'],proposed_review_tasks=8,hashed_task_inputs=sum(len(x['inputs']) for x in tasks['tasks']),task_status='Unattempted and unscored.',new_local_synthetic_tests=0,claude_evaluation_runs=0,player_trials=0,continuous_footage_viewed=0,audio_reviewed=0,live_game_changes=0,local_links_checked=v['local_links_checked'],link_metadata_hash_errors=errors,image_integrity_pass=images['all_pass'],exact_normalized_paragraph_duplicates=0,prior_markdown_compared=q['prior_markdown_files_checked'],prior_session_audits_preserved=7,prior_studies_preserved=62,principal_findings=[
'A haptic feature needs an event meaning and a supported alternative; platform precedent does not establish Roblox capability.',
'Alternative information channels need fact, audience, precision and lifecycle review; stale ownership differs from stale event truth.',
'Hints need knowledge-state and expiry rules so a delayed response does not overwrite a discovery already made.',
'Expressive exertion is not an authoritative damage, stamina or cooldown event; queued delivery needs state ownership.',
'Controller command modes must retain subject, action, target and commitment across context changes.',
'An invalid action should restore a usable next action without confusing an old request with the current attempt.',
'Spectator/replay presentation needs audience permissions and reconstruction rules instead of replaying all past effects.',
'Delegated policies need manual exceptions, unmet-goal explanation and a truthful stop contract; fewer inputs do not prove fun.'
],limits=['Three static UI references inspected; no controller operation, haptic experience, listening, continuous footage or game test.','Motive audio source is the short livestream announcement, not the livestream or an implementation analysis.','Eight proposed evaluation tasks do not demonstrate Claude competency or usage savings.','S65 is a documented reused primary source; other exact URL absence was checked only in99priorownedMarkdownfiles.','No live game, shared root, account, installation or E-RIDE changes.'])
artifact_paths=[D/'manifest.json',D/'validation.json',D/'source-ledger.json',R/'quality-audit.json',R/'session008-audit.json',R/'session008-image-integrity.json',R/'session008-review-tasks.json',R/'session008-differentiation.json',R/'session008-evidence-claims.json']
receipt['artifact_hashes']={p.relative_to(D).as_posix():hashfile(p) for p in artifact_paths}
write(R/'session008-receipt.json',receipt)
print(json.dumps({k:v for k,v in receipt.items() if k not in ('artifact_hashes','principal_findings','limits','novelty_limit')},indent=2))
