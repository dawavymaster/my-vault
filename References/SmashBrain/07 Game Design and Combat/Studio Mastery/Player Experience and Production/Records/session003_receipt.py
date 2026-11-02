from pathlib import Path
from datetime import datetime,timezone
import json,hashlib

R=Path(__file__).resolve().parent
D=R.parent
now=datetime.now(timezone.utc).isoformat()
manifest=json.loads((D/'manifest.json').read_text(encoding='utf-8'))
session=json.loads((R/'session003-audit.json').read_text(encoding='utf-8'))
validation=json.loads((D/'validation.json').read_text(encoding='utf-8'))
quality=json.loads((R/'quality-audit.json').read_text(encoding='utf-8'))
image_check=json.loads((R/'session003-image-integrity.json').read_text(encoding='utf-8'))
calculations=json.loads((R/'session003-synthetic-calculations.json').read_text(encoding='utf-8'))
errors=[]
for entry in manifest['studies']+manifest['support_files']:
    actual=hashlib.sha256((D/entry['file']).read_bytes()).hexdigest()
    if actual!=entry['sha256']: errors.append('stale hash: '+entry['file'])
for sid in ('session001','session002'):
    expected=json.loads((R/f'{sid}-audit.json').read_text(encoding='utf-8'))
    if expected != next(x for x in manifest['sessions'] if x['session_id']==sid):
        errors.append('prior audit mismatch: '+sid)
assert not errors,errors
session['session_end_utc']=now
session['session_elapsed_minutes']=round((datetime.fromisoformat(now)-datetime.fromisoformat(session['session_start_utc'])).total_seconds()/60,2)
session['final_checks']='36 Markdown hashes agree with manifest; prior two session audits match their immutable receipts; link/metadata/image/arithmetic checks remain separately scoped.'
(R/'session003-audit.json').write_text(json.dumps(session,indent=2,ensure_ascii=False),encoding='utf-8')
manifest['session_end_utc']=now
manifest['updated_utc']=now
manifest['session_elapsed_minutes']=session['session_elapsed_minutes']
manifest['sessions']=[x if x['session_id']!='session003' else session for x in manifest['sessions']]
manifest['child_active_minutes_across_sessions']=round(sum(x['session_elapsed_minutes'] for x in manifest['sessions']),2)
(D/'manifest.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False),encoding='utf-8')
receipt=dict(
    session_id='session003',completed_utc=now,
    actual_child_start_utc=session['session_start_utc'],actual_child_end_utc=now,
    child_active_minutes=session['session_elapsed_minutes'],
    time_note='Do not add overlapping parent or helper intervals; parent owns campaign duration.',
    new_studies=8,new_study_words=session['added_study_words'],
    new_diagnostic_lab_words=next(x['words'] for x in manifest['support_files'] if x['file']=='SESSION003_DIAGNOSTIC_LAB.md'),
    track_studies=manifest['study_count'],track_study_words=manifest['study_words'],track_markdown=manifest['markdown_count'],
    primary_sources_added=9,community_reports_added=1,community_claim_status='Unverified; no report-specific game or telemetry inspected.',
    official_stills_reviewed_added=2,reference_bytes_added=session['new_reference_bytes_retained'],
    footage_viewed=0,audio_reviewed=0,live_game_changes=0,claude_evaluation_runs=0,
    local_synthetic_arithmetic_cases_executed=3,written_review_tasks_status='Unattempted, unscored; no competence claim.',
    local_links_checked=validation['local_links_checked'],link_and_metadata_errors=validation['errors'],
    manifest_hash_errors=errors,exact_normalized_paragraph_duplicates=len(quality['exact_prose_duplicates']),
    duplicate_check_limit=quality['method'],image_integrity_pass=image_check['all_pass'],
    principal_findings=[
        'A funnel is not a full action trace: documented skipped-step completion and entry-step attribution require explicit interpretation.',
        'Social mechanics need arrival, commitment and departure rights, not only an invitation button.',
        'Input burden is a sequence property; isolated button reach and remapping do not establish usable play.',
        'Efficiency needs equivalent acceptance evidence; shorter answers that skip playback do not establish equal quality.'
    ],
    limits=['No player study, runtime implementation, model evaluation, listening or continuous viewing performed.','Primary examples are precedents, not current Roblox guarantees.','Synthetic arithmetic checks validate the teaching fixtures only.','No shared root files or live-game settings modified.'],
    artifact_hashes={p.relative_to(D).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in [D/'manifest.json',D/'validation.json',D/'source-ledger.json',R/'quality-audit.json',R/'session003-audit.json',R/'session003-image-integrity.json',R/'session003-synthetic-calculations.json',R/'session003-differentiation.json']}
)
(R/'session003-receipt.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps({k:v for k,v in receipt.items() if k not in ('artifact_hashes','duplicate_check_limit','limits','principal_findings')},indent=2))
