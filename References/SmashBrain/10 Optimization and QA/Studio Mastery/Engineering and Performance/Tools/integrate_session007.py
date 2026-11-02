"""Integrate session007 in this owned lane; preserve historical audit snapshots."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parent.parent
R=ROOT/'Records'
path=ROOT/'Tools'/'finalize_batch.py'
text=path.read_text(encoding='utf-8')
if 'persistence_fault_tests' not in text:
    text=text.replace('Forty-eight original production studies','Fifty-five original production studies')
    text=text.replace('Four original Python diagnostics were executed','Five original Python diagnostics were executed')
    text=text.replace('No interactive Blender document was changed. Three generated','Session 007 adds finite persistence conflict, acknowledgement, queue and selective-recovery models without service access. No interactive Blender document was changed. Three generated')
    old=" 'Parallel query proposals retain a serial correctness and profiling boundary.'\n]"
    new=""" 'Parallel query proposals retain a serial correctness and profiling boundary.',
 'Retryable transforms separate proposed values from irreversible external side effects.',
 'Unknown write outcomes require fresh operation evidence, not fallback profiles.',
 'Temporary queue visibility and acknowledgement cannot substitute for durable completion.',
 'Purchase acknowledgement follows idempotent entitlement evidence and actual retry semantics.',
 'Selective recovery rejects ABA history and missing field-lineage proof.',
 'Bounded shutdown saving preserves request ownership and unresolved outcomes.',
 'Backfill checkpoints, current-value guards and live-budget protection are separate concerns.'
]"""
    if old not in text:raise RuntimeError('study description anchor missing')
    text=text.replace(old,new)
    anchor="index+=f'- [[{PREFIX}/FUTURE GAPS|Future evidence gaps]]"
    text=text.replace(anchor,"index+=f'- [[{PREFIX}/Tools/Persistence fault witness guide|Persistence fault witness guide]] — twenty-five executed offline methods, finite interleavings and crash-boundary counterexamples.\\n'\n"+anchor)
    anchor="index+='\\n## Existing work to reuse\\n\\n'"
    text=text.replace(anchor,"index+='- Session 007: [source review receipt](Records/session007-sources.json), [execution receipt](Records/session007-receipt.json), [local audit](Records/session007-audit.json), [diagnostic record](Records/session007-diagnostic.json), [fault witness](Records/session007-witness.json).\\n'\n"+anchor)
    text=text.replace("ledger+=f'Related:","ledger+='Session 007 adds focused official persistence/queue/purchase/budget source reading and an original finite fault model. Twenty-five test methods include two methods enumerating twenty two-writer schedules each. No real storage service, receipt, queue, cache, shutdown or operational backfill was executed. Field-mutation lineage is a declared synthetic application assumption, not a Roblox API guarantee.\\n\\n'\nledger+=f'Related:")
    text=text.replace("RECORDS/'session006-audit.json'}","RECORDS/'session006-audit.json',RECORDS/'session007-audit.json'}")
    text=text.replace("write_json(RECORDS/'session006-audit.json',session006_audit)","if not (RECORDS/'session006-audit.json').exists():write_json(RECORDS/'session006-audit.json',session006_audit)")
    inserted='''persistence=json.loads((RECORDS/'session007-diagnostic.json').read_text(encoding='utf-8'))
persistence_checks=[persistence['script_sha256']==sha(ROOT/'Tools'/'persistence_fault_witness.py'),persistence['test_script_sha256']==sha(ROOT/'Tools'/'test_persistence_fault_witness.py'),persistence['test_output_sha256']==sha(RECORDS/'session007-test-output.txt'),persistence['witness_sha256']==sha(RECORDS/'session007-witness.json')]
persistence_record={**persistence,'provenance_hash_checks':len(persistence_checks),'provenance_hash_mismatches':sum(not v for v in persistence_checks)}
persistence_record['success']=persistence['success'] and persistence['test_count']==25 and all(persistence_checks)
session007_audit={'schema_version':1,'session':'007','audit_utc':dt.datetime.now(dt.timezone.utc).isoformat(),'metadata_errors':errors,'markdown_files':len(files),'local_links_checked':links,'unreachable_markdown':unreachable,'exact_duplicate_studies':duplicates,'persistence_fault_tests':persistence_record,'success':not(errors or unreachable or duplicates) and persistence_record['success'],'scope':'Owned-lane navigation and hashes of executed original offline persistence models; no platform service or performance test.'}
write_json(RECORDS/'session007-audit.json',session007_audit)
receipt007_path=RECORDS/'session007-receipt.json'
receipt007=json.loads(receipt007_path.read_text(encoding='utf-8'))
if receipt007.get('status')=='research-and-diagnostic-complete; local manifest audit follows' and session007_audit['success']:
    finished007=dt.datetime.now(dt.timezone.utc)
    receipt007['status']='complete'
    receipt007['finished_utc']=finished007.isoformat()
    receipt007['elapsed_active_minutes']=round((finished007-dt.datetime.fromisoformat(receipt007['observed_helper_start_utc'])).total_seconds()/60,3)
    receipt007['local_audit']='Records/session007-audit.json'
    write_json(receipt007_path,receipt007)
'''
    text=text.replace('artifacts=[]\n',inserted+'artifacts=[]\n')
    text=text.replace("('006',range(42,49))]","('006',range(42,49)),('007',range(49,56))]")
    text=text.replace("'Manifest and validation exclude their own hashes","'Session007 uses fake persistence/queue/recovery models; no real service, transaction, shutdown or backfill.','Manifest and validation exclude their own hashes")
    text=text.replace("validation['delivery_contact_tests']=delivery_record","validation['delivery_contact_tests']=delivery_record\nvalidation['persistence_fault_tests']=persistence_record")
    text=text.replace("validation['success']=validation['success'] and session_audit['success'] and session004_audit['success'] and session005_audit['success'] and session006_audit['success']", "validation['success']=validation['success'] and session_audit['success'] and session004_audit['success'] and session005_audit['success'] and session006_audit['success'] and session007_audit['success']")
    path.write_text(text,encoding='utf-8')

# Keep the one-time authoring source in agreement with the reviewed recovery text.
writer=ROOT/'Tools'/'write_session007.py';source=writer.read_text(encoding='utf-8')
paragraph='That journal must itself have a completeness contract. Every writer that can mutate the field must advance its lineage under the same relevant consistency boundary. An older server that changes a value without advancing the revision invalidates the proof. Reset counters, missing events or a convenient default revision of zero cannot establish an unchanged history. If the existing system never recorded this evidence, the repair tool cannot manufacture it retrospectively from equal values.'
anchor='Unavailable evidence is a conflict for review, not a reason to guess.'
if paragraph not in source:writer.write_text(source.replace(anchor,anchor+'\n\n'+paragraph),encoding='utf-8')
for p in [ROOT/'Tools'/'Persistence fault witness guide.md',writer]:
    source=p.read_text(encoding='utf-8')
    old='A local fingerprint does not substitute for an atomic production write boundary.'
    new=old+' The apply helper consumes its internally generated trusted plan; it is not a validator for arbitrary untrusted recovery documents. Its strict JSON fixture format is a limited local subset, not a Roblox serializer.'
    if 'not a validator for arbitrary untrusted recovery documents' not in source:p.write_text(source.replace(old,new),encoding='utf-8')
print('Updated owned navigation builder and source agreement; no tests rerun.')
