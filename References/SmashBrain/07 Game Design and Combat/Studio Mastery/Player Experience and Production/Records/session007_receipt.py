from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
R=Path(__file__).resolve().parent;D=R.parent
read=lambda p:json.loads(p.read_text(encoding='utf-8'))
hashfile=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
m=read(D/'manifest.json');s=read(R/'session007-audit.json');v=read(D/'validation.json');q=read(R/'quality-audit.json')
tasks=read(R/'session007-review-tasks.json');images=read(R/'session007-image-integrity.json');diff=read(R/'session007-differentiation.json');fixture=read(R/'session007-synthetic-spatial-checks.json');ledger=read(D/'source-ledger.json')
errors=[]
for e in m['studies']+m['support_files']:
 if hashfile(D/e['file'])!=e['sha256']:errors.append('stale markdown: '+e['file'])
for item in m['reference_media']:
 if hashfile(D/item['file'])!=item['sha256']:errors.append('stale media: '+item['file'])
for task in tasks['tasks']:
 for item in task['inputs']:
  if hashfile(D/item['path'])!=item['sha256']:errors.append('stale task input: '+item['path'])
for sid in ('session001','session002','session003','session004','session005','session006'):
 if read(R/f'{sid}-audit.json')!=next(row for row in m['sessions'] if row['session_id']==sid):errors.append('historical audit mismatch: '+sid)
for task in read(R/'session006-review-tasks.json')['tasks']:
 for item in task['inputs']:
  if item['path'][:2].isdigit() and hashfile(D/item['path'])!=item['sha256']:errors.append('changed previous study: '+item['path'])
if q['source_anchor_over_200']:errors.append('source capsule budget')
if q['exact_prose_duplicates']:errors.append('exact paragraph duplication')
if not images['all_pass']:errors.append('image integrity')
if not fixture['all_pass']:errors.append('synthetic fixture')
errors.extend(v['errors'])
primary=[x for x in ledger['read_sources'] if x['source_kind']=='primary'];community=[x for x in ledger['read_sources'] if x['source_kind']=='community-anecdote']
assert len(primary)==63 and len(community)==3
assert m['study_count']==62 and m['markdown_count']==72
assert len(tasks['tasks'])==8 and len(images['images'])==5 and len(fixture['cases'])==4
assert s['added_study_words']==m['study_words']-40009
assert not errors,errors
now=datetime.now(timezone.utc).isoformat();minutes=round((datetime.fromisoformat(now)-datetime.fromisoformat(s['session_start_utc'])).total_seconds()/60,2)
s.update(session_end_utc=now,session_elapsed_minutes=minutes,final_checks=f"{m['markdown_count']} Markdown and all reference hashes agree; 13 new task input hashes agree; six historical audits and prior study inputs preserved; {v['local_links_checked']} local links pass; five new stills decode; four local synthetic counting cases pass. No model/player/runtime trial.")
(R/'session007-audit.json').write_text(json.dumps(s,indent=2,ensure_ascii=False),encoding='utf-8')
m.update(session_end_utc=now,updated_utc=now,session_elapsed_minutes=minutes)
m['sessions']=[s if row['session_id']=='session007' else row for row in m['sessions']]
m['child_active_minutes_across_sessions']=round(sum(row['session_elapsed_minutes'] for row in m['sessions']),2)
(D/'manifest.json').write_text(json.dumps(m,indent=2,ensure_ascii=False),encoding='utf-8')
receipt=dict(session_id='session007',actual_child_start_utc=s['session_start_utc'],actual_child_end_utc=now,child_active_minutes=minutes,time_note='Observed child start12:31:21UTC; parent rootstart12:29:29 is not child work. No sleeps or idle gaps included. Parent must not add parallel helper duration.',new_studies=8,new_study_ids=list(range(55,63)),new_study_words=s['added_study_words'],new_lab_words=next(x['words'] for x in m['support_files'] if x['file']=='SESSION007_ENVIRONMENT_EVIDENCE_LAB.md'),new_markdown_files=9,track_studies=m['study_count'],track_study_words=m['study_words'],track_markdown=m['markdown_count'],new_primary_entries=6,new_article_pages=6,new_presentations_text_read=1,source_count_note='Guerrilla landing page plus its linked deck form one source entry; five other studio/developer articles give six primary entries total.',track_primary_entries=len(primary),track_community_entries=len(community),new_community_reports=0,targeted_prior_files=diff['targeted_prior_files'],exact_source_url_hits=diff['exact_source_url_hits'],novelty_limit=diff['novelty_limit'],new_stills_inspected=5,new_still_bytes_retained=s['new_reference_bytes_retained'],presentation_download_bytes=661093284,presentation_container_retained=False,presentation_video_reviewed=False,proposed_review_tasks=8,hashed_task_inputs=sum(len(x['inputs']) for x in tasks['tasks']),task_status='Unattempted and unscored.',local_synthetic_cases_passed=4,fixture_limit=fixture['scope'],claude_evaluation_runs=0,player_trials=0,continuous_footage_viewed=0,audio_reviewed=0,live_game_changes=0,local_links_checked=v['local_links_checked'],link_metadata_hash_errors=errors,image_integrity_pass=images['all_pass'],exact_normalized_paragraph_duplicates=0,prior_markdown_compared=q['prior_markdown_files_checked'],prior_session_audits_preserved=6,principal_findings=[
'Multi-front pressure needs an information and regrouping review, not only an open route on a top-down image.',
'Regional identity differs from a single landmark; verify reverse approaches and reduced color information.',
'Threat-check ordering and target detection are separate failure categories; a contrast treatment cannot reveal a location outside the camera.',
'Ability footprints and map openings need joint, location-specific state and cleanup review.',
'Route changes can break knowledge dependencies even when clue assets remain unchanged.',
'Dense movement traces do not establish current revision/state coverage; opportunity and repeated observations matter.',
'An exploratory session may produce a scoped pass and a new owned question without certifying the whole feature.',
'Long exploration can be useful planning or compulsory clearing; review knowledge changes and intended genre agency.'
],limits=['Five official static images inspected; no motion, audio, collision, player behavior or rendering implementation tested.','Guerrilla source text and selected speaker notes read; embedded videos not viewed and large container discarded.','Eight proposed model tasks do not demonstrate Claude competence, usage savings or studio-level mastery.','Four executed local fixtures use invented records only and do not test Roblox telemetry.','No whole-vault novelty claim, no current Counter-Strike rendering guarantee and no scientific adoption of the planning essay theories.','Owned research folder only; no shared root files, live game, accounts, installations or E-RIDE changes.'])
artifact_paths=[D/'manifest.json',D/'validation.json',D/'source-ledger.json',R/'quality-audit.json',R/'session007-audit.json',R/'session007-image-integrity.json',R/'session007-review-tasks.json',R/'session007-differentiation.json',R/'session007-evidence-claims.json',R/'session007-synthetic-spatial-checks.json',R/'session007-guerrilla-download.json']
receipt['artifact_hashes']={p.relative_to(D).as_posix():hashfile(p) for p in artifact_paths}
(R/'session007-receipt.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps({k:v for k,v in receipt.items() if k not in ('artifact_hashes','principal_findings','limits','novelty_limit','fixture_limit')},indent=2))
