"""Integrate only this lane's session008 original studies and saved evidence."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parent.parent
p=ROOT/'Tools'/'finalize_batch.py'
t=p.read_text(encoding='utf-8')
if 'lifecycle_span_tests' not in t:
    t=t.replace('Fifty-six original production studies','Sixty-four original production studies').replace('Five original Python diagnostics were executed','Six original Python diagnostics were executed')
    t=t.replace('No interactive Blender document was changed. Three generated','Session 008 adds camera ownership, cleanup, pending-event and profiler interval witnesses; no engine or audio playback was run. No interactive Blender document was changed. Three generated')
    anchor=" 'Validation command names do not define whether callback setup executes externally.'\n]"
    replace=""" 'Validation command names do not define whether callback setup executes externally.',
 'Camera handoffs retain generation identity through interruption and external replacement.',
 'Render-step dependencies need explicit order and bounded work.',
 'Deferred queued callbacks require intent guards as well as resource disposal.',
 'Cleanup attempts continue after failures without falsely claiming reclamation.',
 'Nested and parallel profiler spans are not additive elapsed frame costs.',
 'Cinematic diagnostics declare clock domains and synchronization uncertainty.',
 'Seek and resume reconstruct ongoing cues without replaying skipped transients.',
 'Cleanup library contracts require pinned source and non-vacuous test evidence.'
]"""
    if anchor not in t:raise RuntimeError('description anchor missing')
    t=t.replace(anchor,replace)
    anchor="index+=f'- [[{PREFIX}/FUTURE GAPS|Future evidence gaps]]"
    t=t.replace(anchor,"index+=f'- [[{PREFIX}/Tools/Lifecycle and span witness guide|Lifecycle and span witness guide]] — twenty-five executed offline methods including one bounded 630-run camera history oracle.\\n'\n"+anchor)
    anchor="index+='\\n## Existing work to reuse\\n\\n'"
    t=t.replace(anchor,"index+='- Session 008: [source review receipt](Records/session008-sources.json), [library inspection](Records/session008-library-sources.json), [execution receipt](Records/session008-receipt.json), [local audit](Records/session008-audit.json), [diagnostic record](Records/session008-diagnostic.json), [synthetic witness](Records/session008-witness.json).\\n'\n"+anchor)
    t=t.replace("ledger+=f'Related:","ledger+='Session 008 adds primary lifecycle/scheduling/profiling/clock/audio source sections and pinned Trove implementation/test inspection. Twenty-five offline test methods exercise declared ownership and interval contracts; one method contains 630 bounded camera schedules. No real camera, audio, event scheduler, profiler capture or upstream library was executed.\\n\\n'\nledger+=f'Related:")
    t=t.replace("RECORDS/'session007-audit.json'}","RECORDS/'session007-audit.json',RECORDS/'session008-audit.json'}")
    t=t.replace("write_json(RECORDS/'session007-audit.json',session007_audit)","if not (RECORDS/'session007-audit.json').exists():write_json(RECORDS/'session007-audit.json',session007_audit)")
    added="""lifecycle=json.loads((RECORDS/'session008-diagnostic.json').read_text(encoding='utf-8'))
lifecycle_checks=[lifecycle['script_sha256']==sha(ROOT/'Tools'/'lifecycle_span_witness.py'),lifecycle['test_script_sha256']==sha(ROOT/'Tools'/'test_lifecycle_span_witness.py'),lifecycle['test_output_sha256']==sha(RECORDS/'session008-test-output.txt'),lifecycle['witness_sha256']==sha(RECORDS/'session008-witness.json')]
lifecycle_record={**lifecycle,'provenance_hash_checks':len(lifecycle_checks),'provenance_hash_mismatches':sum(not v for v in lifecycle_checks)}
lifecycle_record['success']=lifecycle['success'] and lifecycle['test_count']==25 and all(lifecycle_checks)
session008_audit={'schema_version':1,'session':'008','audit_utc':dt.datetime.now(dt.timezone.utc).isoformat(),'metadata_errors':errors,'markdown_files':len(files),'local_links_checked':links,'unreachable_markdown':unreachable,'exact_duplicate_studies':duplicates,'lifecycle_span_tests':lifecycle_record,'success':not(errors or unreachable or duplicates) and lifecycle_record['success'],'scope':'Owned-lane navigation and provenance of executed original offline lifecycle/span witnesses; no engine, media or performance capture.'}
write_json(RECORDS/'session008-audit.json',session008_audit)
receipt008_path=RECORDS/'session008-receipt.json'
receipt008=json.loads(receipt008_path.read_text(encoding='utf-8'))
if receipt008.get('status')=='research-and-diagnostic-complete; local manifest audit follows' and session008_audit['success']:
    finished008=dt.datetime.now(dt.timezone.utc)
    receipt008['status']='complete'
    receipt008['finished_utc']=finished008.isoformat()
    receipt008['elapsed_active_minutes']=round((finished008-dt.datetime.fromisoformat(receipt008['observed_helper_start_utc'])).total_seconds()/60,3)
    receipt008['local_audit']='Records/session008-audit.json'
    write_json(receipt008_path,receipt008)
"""
    t=t.replace('artifacts=[]\n',added+'artifacts=[]\n')
    t=t.replace("('007',range(49,57))]","('007',range(49,57)),('008',range(57,65))]")
    t=t.replace("'Manifest and validation exclude their own hashes","'Session008 uses original synthetic camera/lifecycle/span models; no actual media or profiler capture.','Manifest and validation exclude their own hashes")
    t=t.replace("validation['persistence_fault_tests']=persistence_record","validation['persistence_fault_tests']=persistence_record\nvalidation['lifecycle_span_tests']=lifecycle_record")
    anchor="validation['success']=validation['success'] and session_audit['success'] and session004_audit['success'] and session005_audit['success'] and session006_audit['success'] and session007_audit['success']"
    t=t.replace(anchor,anchor+" and session008_audit['success']")
    p.write_text(t,encoding='utf-8')
paragraph="One camera test also enumerates ninety valid three-owner begin/release orderings at seven external-replacement positions. Its independent event-history oracle checks the expected visible owner after each step. The resulting 630 synthetic runs belong to one test method; they are bounded coverage, not hundreds of separate research tests or a proof of every engine schedule."
for p in [next(ROOT.glob('EP57 *.md')),ROOT/'Tools'/'write_session008.py']:
    t=p.read_text(encoding='utf-8')
    anchor='A production stack needs more than saved values.'
    if paragraph not in t:p.write_text(t.replace(anchor,paragraph+'\n\n'+anchor),encoding='utf-8')
p=ROOT/'Records'/'session008-sources.json';d=json.loads(p.read_text(encoding='utf-8'))
extra=json.loads((ROOT/'Records'/'session008-library-sources.json').read_text(encoding='utf-8'))
known={s['url'] for s in d['sources']}
for s in extra['sources']:
    if s['url'] not in known:d['sources'].append(s);known.add(s['url'])
p.write_text(json.dumps(d,indent=2)+'\n',encoding='utf-8')
gaps="""42. **Actual camera handoff:** inspect current director/default-controller ownership and reproduce overlapping sequences, respawn and late cleanup on a disposable destination. The new registry witness uses copied strings, not Camera instances.
43. **Deferred teardown:** capture queued event, activation invalidation, explicit disconnect, source destruction and resumed handler under the installed SignalBehavior. No setting was changed.
44. **Cleanup error and completion contract:** inspect the installed helper, trigger failure by resource kind and distinguish requested from completed release. Pinned Trove was read only; its upstream suite was not executed.
45. **Real profiler adapter:** preserve actual trace hierarchy, clock domains, asynchronous semantics and capture coverage before using exclusive-time calculations. The new span helper accepts invented complete intervals only.
46. **Cue seek and clock alignment:** collect actual visual/audio playback through pause, seek, speed change and late readiness. No audible timing or cross-client clock drift was measured.
"""
p=ROOT/'FUTURE GAPS.md';t=p.read_text(encoding='utf-8')
if '42. **Actual camera handoff:**' not in t:t=t.replace('Every future performance claim',gaps+'\nEvery future performance claim');p.write_text(t,encoding='utf-8')
print('Integrated session008 into owned navigation builder, source records and gaps.')

