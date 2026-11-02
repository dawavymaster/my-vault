"""Write an honest owned-lane receipt; no shared campaign time is incremented."""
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

sources=json.loads((R/'session006-sources.json').read_text(encoding='utf-8-sig'))
write(R/'session006-sources.json',sources)
for name in ['delivery_contact_witness.py','test_delivery_contact_witness.py','capture_delivery_evidence.py','finalize_batch.py']:
    ast.parse((ROOT/'Tools'/name).read_text(encoding='utf-8'),filename=name)
record=json.loads((R/'session006-diagnostic.json').read_text(encoding='utf-8'))
if not record['success'] or record['test_count']!=28:raise RuntimeError('Unexpected new test result')
for key,path in [('script_sha256',ROOT/'Tools'/'delivery_contact_witness.py'),('test_script_sha256',ROOT/'Tools'/'test_delivery_contact_witness.py'),('test_output_sha256',R/'session006-test-output.txt'),('witness_sha256',R/'session006-witness.json')]:
    if record[key]!=sha(path):raise RuntimeError('Evidence hash changed: '+key)

studies=[next(ROOT.glob(f'EP{n} *.md')) for n in range(42,49)]
started=dt.datetime.fromisoformat('2026-10-25T12:01:33+00:00')
finished=dt.datetime.now(dt.timezone.utc)
receipt={'schema_version':2,'session':'006','parent_session_start_utc':'2026-10-25T11:59:18Z','observed_helper_start_utc':started.isoformat(),'finished_utc':finished.isoformat(),'elapsed_active_minutes':round((finished-started).total_seconds()/60,3),'idle_seconds':0,'status':'research-and-diagnostic-complete; local manifest audit follows','scope':'Owned Engineering and Performance lane only','delta':{'original_studies':len(studies),'original_study_body_words':sum(words(p.read_text(encoding='utf-8')) for p in studies),'new_markdown_guides':1,'new_offline_test_methods':28,'seeded_contact_cases_within_one_test':500,'primary_source_review_receipts':len(sources['sources']),'new_media_bytes':0},'paths':[p.name for p in studies],'evidence':{'diagnostic':'Records/session006-diagnostic.json','diagnostic_sha256':sha(R/'session006-diagnostic.json'),'new_models':['cosmetic stream receiver','abstract cost admission','ideal translating-sphere contact','candidate selection completeness','impulse vector relationships','time-debt accounting'],'test_groups':record['groups'],'negative_controls':record['negative_controls'],'prior_tests':'128 prior Python test methods retained with verified code/log/witness hashes; not rerun in session006 finalization.','previous_blender_evidence':'Saved session004/005 artifacts preserved and rehashed; no Blender execution in session006.'},'source_review_modes':['Named official API description and member metadata sections read from fetched source bodies.','Security validation/rate-limit and ownership sections read.','Parallel Luau model, messaging, safety, raycast example and best-practice sections read; embedded video not watched.'],'parallel_time_accounting':'Parent owns campaign elapsed accounting; this helper interval must not be added to simultaneous root/helper time.','limits':['No live Studio/Blender/game changes, installations, accounts or new external media.','No Roblox packet serialization, WorldRoot, Actor, physics solver, GPU/device benchmark or visual-motion acceptance performed.','Synthetic mathematical/contact/filter examples do not establish engine correctness or a performance improvement.','Current approved locomotion, rigid R6, nonmesh VFX, UI and scoped combat exceptions retained.']}
write(R/'session006-receipt.json',receipt)
print(json.dumps(receipt,indent=2))
