"""Integrate only the owned engineering lane's session006 records and navigation."""
from pathlib import Path
import datetime as dt
import json
import re

ROOT=Path(__file__).resolve().parent.parent
R=ROOT/'Records'
def write(path,data):path.write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')

sources=json.loads((R/'session006-sources.json').read_text(encoding='utf-8'))
extra=json.loads((R/'session006-parallel-source.json').read_text(encoding='utf-8'))
if not any(s['url']==extra['url'] for s in sources['sources']):sources['sources'].append(extra)
write(R/'session006-sources.json',sources)

# Keep the authoring source and emitted guide in agreement.
for path in [ROOT/'Tools'/'write_session006.py',ROOT/'Tools'/'Delivery and contact witness guide.md']:
    text=path.read_text(encoding='utf-8').replace('Twenty-four distinct test cases','Twenty-five distinct test cases')
    text=text.replace('Seven contact cases exercise','Eight contact cases exercise')
    text=text.replace('coordinate translation and invalid geometry. Three impulse','coordinate translation, invalid geometry and a fixed-seed 500-case closest-approach oracle. The seeded cases count as one test method. Three impulse')
    path.write_text(text,encoding='utf-8')

path=ROOT/'Tools'/'finalize_batch.py'
text=path.read_text(encoding='utf-8')
if 'delivery_contact_tests' not in text:
    text=text.replace('import sys\n','import sys\nfrom types import SimpleNamespace\n')
    text=text.replace('Forty-one original production studies','Forty-eight original production studies')
    text=text.replace('Three original Python diagnostics were executed','Four original Python diagnostics were executed')
    text=text.replace('No interactive Blender document was changed. Three generated', 'Session 006 adds bounded offline delivery, admission, contact, impulse and time-debt models; no engine or device performance was measured. No interactive Blender document was changed. Three generated')
    old=" 'Actual scalar curve metadata preserves tested crossing handles, clipping and retiming.'\n]"
    new=""" 'Actual scalar curve metadata preserves tested crossing handles, clipping and retiming.',
 'Expired, reordered and next-generation cosmetic messages cannot silently revive an effect.',
 'Server-owned abstract cost admission with separate validation and fairness contracts.',
 'Initial occupancy, endpoint-only misses and relative-motion contact counterexamples.',
 'Candidate part caps, target completeness and mutable filter ownership.',
 'Mass-scaled linear response, off-center angular momentum and ownership evidence.',
 'Bounded callback work retains or explicitly discards elapsed-time debt.',
 'Parallel query proposals retain a serial correctness and profiling boundary.'
]"""
    if old not in text:raise RuntimeError('description anchor missing')
    text=text.replace(old,new)
    anchor="index+=f'- [[{PREFIX}/FUTURE GAPS|Future evidence gaps]]"
    text=text.replace(anchor,"index+=f'- [[{PREFIX}/Tools/Delivery and contact witness guide|Delivery and contact witness guide]] — twenty-five executed offline model cases, including one fixed-seed 500-case independent contact oracle.\\n'\n"+anchor)
    anchor="index+='\\n## Existing work to reuse\\n\\n'"
    text=text.replace(anchor,"index+='- Session 006: [source review receipt](Records/session006-sources.json), [execution receipt](Records/session006-receipt.json), [local audit](Records/session006-audit.json), [diagnostic record](Records/session006-diagnostic.json), [synthetic witness](Records/session006-witness.json).\\n'\n"+anchor)
    anchor="ledger+=f'Related:"
    text=text.replace(anchor,"ledger+='Session 006 adds fresh official API/security/parallel-source reading and five original bounded Python models. Twenty-five test methods include a single independent closest-approach oracle over 500 seeded cases. No real packets, WorldRoot queries, Actors, physics solver or device timings were exercised.\\n\\n'\n"+anchor)

    begin=text.index('from test_authority_trace_audit import fixture\n')
    end=text.index("files=list(ROOT.rglob('*.md'));",begin)
    original=text[begin:end]
    reuse='''if '--reuse-passed-tests' in sys.argv:
    previous=json.loads((RECORDS/'validation.json').read_text(encoding='utf-8'))
    previous_manifest=json.loads((RECORDS/'manifest.json').read_text(encoding='utf-8'))
    previous_hashes={a['path']:a['sha256'] for a in previous_manifest['artifacts']}
    if not previous['success']:raise RuntimeError('Prior evidence did not pass')
    # Reuse only when both original implementation and tests still match recorded bytes.
    for name in ['authority_trace_audit.py','test_authority_trace_audit.py','camera_space_witness.py','test_camera_space_witness.py','presentation_evidence.py','test_presentation_evidence.py']:
        if sha(ROOT/'Tools'/name)!=previous_hashes['Tools/'+name]:raise RuntimeError('Prior test input changed: '+name)
    for field,log,witness in [('tests','test-output.txt',None),('camera_tests','session002-test-output.txt','session002-witness.json'),('presentation_tests','session003-test-output.txt','session003-witness.json')]:
        if sha(RECORDS/log)!=previous[field]['log_sha256']:raise RuntimeError('Prior log changed: '+log)
        if witness and sha(RECORDS/witness)!=previous[field]['witness_sha256']:raise RuntimeError('Prior witness changed: '+witness)
    started=previous['tests']['started_utc'];test_count=previous['tests']['count'];run=SimpleNamespace(returncode=previous['tests']['exit_code'])
    camera_started=previous['camera_tests']['started_utc'];camera_count=previous['camera_tests']['count'];camera_run=SimpleNamespace(returncode=previous['camera_tests']['exit_code'])
    presentation_started=previous['presentation_tests']['started_utc'];presentation_count=previous['presentation_tests']['count'];presentation_run=SimpleNamespace(returncode=previous['presentation_tests']['exit_code'])
else:
'''
    text=text[:begin]+reuse+''.join('    '+line if line.strip() else line for line in original.splitlines(keepends=True))+text[end:]
    text=text.replace("RECORDS/'session005-audit.json'}","RECORDS/'session005-audit.json',RECORDS/'session006-audit.json'}")
    text=text.replace("write_json(RECORDS/'session005-audit.json',session005_audit)","if not (RECORDS/'session005-audit.json').exists():write_json(RECORDS/'session005-audit.json',session005_audit)")
    anchor='artifacts=[]\n'
    inserted='''delivery=json.loads((RECORDS/'session006-diagnostic.json').read_text(encoding='utf-8'))
delivery_checks=[delivery['script_sha256']==sha(ROOT/'Tools'/'delivery_contact_witness.py'),delivery['test_script_sha256']==sha(ROOT/'Tools'/'test_delivery_contact_witness.py'),delivery['test_output_sha256']==sha(RECORDS/'session006-test-output.txt'),delivery['witness_sha256']==sha(RECORDS/'session006-witness.json')]
delivery_record={**delivery,'provenance_hash_checks':len(delivery_checks),'provenance_hash_mismatches':sum(not v for v in delivery_checks)}
delivery_record['success']=delivery['success'] and delivery['test_count']==25 and all(delivery_checks)
session006_audit={'schema_version':1,'session':'006','audit_utc':dt.datetime.now(dt.timezone.utc).isoformat(),'metadata_errors':errors,'markdown_files':len(files),'local_links_checked':links,'unreachable_markdown':unreachable,'exact_duplicate_studies':duplicates,'delivery_contact_tests':delivery_record,'success':not(errors or unreachable or duplicates) and delivery_record['success'],'scope':'Owned-lane navigation and hashes of executed original offline models; no engine operations or performance measurement.'}
write_json(RECORDS/'session006-audit.json',session006_audit)
'''
    if anchor not in text:raise RuntimeError('artifact anchor missing')
    text=text.replace(anchor,inserted+anchor)
    text=text.replace("('005',range(35,42))]","('005',range(35,42)),('006',range(42,49))]")
    text=text.replace("'Manifest and validation exclude their own hashes", "'Session006 is original bounded offline protocol/algebra evidence, not engine or device benchmarking.','Manifest and validation exclude their own hashes")
    text=text.replace("validation['companion_source_evidence']=bridge_record","validation['companion_source_evidence']=bridge_record\nvalidation['delivery_contact_tests']=delivery_record\nvalidation['prior_test_reuse']='Hash-verified existing passed Python evidence reused' if '--reuse-passed-tests' in sys.argv else 'Prior Python tests rerun'")
    text=text.replace("and session005_audit['success']","and session005_audit['success'] and session006_audit['success']")
    path.write_text(text,encoding='utf-8')

gaps=ROOT/'FUTURE GAPS.md'
text=gaps.read_text(encoding='utf-8')
if '36. **Parallel proposal pilot:**' not in text:
    text=text.replace('Every future performance claim','36. **Parallel proposal pilot:** profile one independent expensive stage, then compare bounded proposals and serial commit under interruption and simultaneous targets. No Actor or parallel speedup was measured.\n\nEvery future performance claim')
    gaps.write_text(text,encoding='utf-8')

# Provisional accurate receipt; finish time is replaced at the actual end of work.
write(R/'session006-receipt.json',{'schema_version':1,'session':'006','parent_session_start_utc':'2026-10-25T11:59:18Z','observed_helper_start_utc':'2026-10-25T12:01:33Z','status':'integration-in-progress','scope':'Owned Engineering and Performance lane only','new_studies':['EP'+str(n) for n in range(42,49)],'parallel_time_accounting':'Parent owns campaign elapsed accounting; helper interval is not additional campaign time.','limits':['No live Studio/Blender/game mutation, installations, accounts, packet traffic, device benchmark or new media.']})
print('Integrated source and navigation builder; historical audits preserved.')
