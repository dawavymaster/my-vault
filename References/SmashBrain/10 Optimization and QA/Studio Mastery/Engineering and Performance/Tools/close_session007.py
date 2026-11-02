"""Finish owned research receipt without incrementing shared campaign time."""
from pathlib import Path
import ast
import datetime as dt
import hashlib
import json
import re
ROOT=Path(__file__).resolve().parent.parent
R=ROOT/'Records'
def write(path,data):path.write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def words(text):
    text=re.sub(r'\A---\s*\n.*?\n---\s*\n','',text,flags=re.S)
    text=re.sub(r'```.*?```','',text,flags=re.S)
    text=re.sub(r'\[([^\]]+)\]\([^)]*\)',r'\1',text)
    return len(re.findall(r"\b[\w]+(?:['’-][\w]+)*\b",text))
batch=json.loads((R/'session007-batch-sources.json').read_text(encoding='utf-8'))
batch.update(schema_version=1,session='007',accessed_utc='2026-10-25')
write(R/'session007-batch-sources.json',batch)
sources=json.loads((R/'session007-sources.json').read_text(encoding='utf-8-sig'))
known={s['url'] for s in sources['sources']}
for s in batch['sources']:
    if s['url'] not in known:sources['sources'].append(s);known.add(s['url'])
write(R/'session007-sources.json',sources)
for name in ['persistence_fault_witness.py','test_persistence_fault_witness.py','capture_persistence_evidence.py','finalize_batch.py','write_session007.py','integrate_session007.py','add_batch_source007.py']:
    ast.parse((ROOT/'Tools'/name).read_text(encoding='utf-8'),filename=name)
record=json.loads((R/'session007-diagnostic.json').read_text(encoding='utf-8'))
if not record['success'] or record['test_count']!=25:raise RuntimeError('Unexpected new test result')
for key,path in [('script_sha256',ROOT/'Tools'/'persistence_fault_witness.py'),('test_script_sha256',ROOT/'Tools'/'test_persistence_fault_witness.py'),('test_output_sha256',R/'session007-test-output.txt'),('witness_sha256',R/'session007-witness.json')]:
    if record[key]!=sha(path):raise RuntimeError('Evidence hash changed: '+key)
studies=[next(ROOT.glob(f'EP{n} *.md')) for n in range(49,57)]
started=dt.datetime.fromisoformat('2026-10-25T12:30:52+00:00')
finished=dt.datetime.now(dt.timezone.utc)
receipt={'schema_version':2,'session':'007','parent_session_start_utc':'2026-10-25T12:29:29Z','observed_helper_start_utc':started.isoformat(),'finished_utc':finished.isoformat(),'elapsed_active_minutes':round((finished-started).total_seconds()/60,3),'idle_seconds':0,'status':'research-and-diagnostic-complete; local manifest audit follows','scope':'Owned Engineering and Performance lane only','delta':{'original_studies':len(studies),'original_study_body_words':sum(words(p.read_text(encoding='utf-8')) for p in studies),'new_markdown_guides':1,'new_offline_test_methods':25,'order_preserving_schedule_cases_inside_two_methods':40,'primary_source_review_receipts':len(sources['sources']),'new_media_bytes':0},'paths':[p.name for p in studies],'evidence':{'diagnostic':'Records/session007-diagnostic.json','diagnostic_sha256':sha(R/'session007-diagnostic.json'),'new_models':['two-writer transform interleavings','ambiguous writes and verification','temporary queue visibility and acknowledgement','selective recovery with application mutation lineage'],'test_groups':record['groups'],'negative_controls':record.get('negative_controls',[]),'prior_tests':'156 prior Python test methods retained with verified code/log/witness hashes; not rerun in session007 finalization.','previous_blender_evidence':'Saved session004/005 artifacts preserved and rehashed; no Blender execution in session007.','source_inspection':'Five official batch-processor files reviewed at commit 135f57923b9e82c1841d35ca24582121c3aa4ca5; no upstream CLI or validation executed.'},'source_review_modes':['Named complete official API member descriptions and focused persistence best-practice sections read from primary source bodies.','Pinned upstream resume/file I/O modules and selected validator/worker construction functions read; no installations or cloud calls.'],'parallel_time_accounting':'Parent owns campaign elapsed accounting; do not add this helper interval to simultaneous root/helper time.','limits':['No live Studio, Blender, game, services, accounts or credentials were accessed.','Fake compare-and-set, queue, cache and repair models are finite synthetic contracts, not Roblox emulator behavior.','No actual receipt, backend consistency, cross-key transaction, shutdown, backfill or performance benchmark was tested.','Application per-field lineage is an explicit extra assumption; not a Roblox API guarantee.','Current approved locomotion, rigid R6, nonmesh VFX, UI and scoped combat exceptions retained.']}
write(R/'session007-receipt.json',receipt)
print(json.dumps({'receipt':receipt['delta'],'elapsed_active_minutes':receipt['elapsed_active_minutes']},indent=2))

