"""Write owned session008 receipt from actual saved evidence."""
from pathlib import Path
import ast,datetime as dt,hashlib,json,re
ROOT=Path(__file__).resolve().parent.parent
R=ROOT/'Records'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,v):p.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def words(text):
    text=re.sub(r'\A---\s*\n.*?\n---\s*\n','',text,flags=re.S)
    text=re.sub(r'```.*?```','',text,flags=re.S)
    text=re.sub(r'\[([^\]]+)\]\([^)]*\)',r'\1',text)
    return len(re.findall(r"\b[\w]+(?:['’-][\w]+)*\b",text))
studies=[next(ROOT.glob(f'EP{n} *.md')) for n in range(57,65)]
tags={57:'camera',58:'scheduler',59:'events',60:'cleanup',61:'profiling',62:'timing',63:'audio'}
for p in studies:
    n=int(p.name[2:4]);text=p.read_text(encoding='utf-8')
    if n in tags:text=text.replace('tags: [smashbrain, engineering, lifecycle, session008]',f'tags: [smashbrain, engineering, {tags[n]}, session008]');p.write_text(text,encoding='utf-8')
for name in ['lifecycle_span_witness.py','test_lifecycle_span_witness.py','capture_lifecycle_evidence.py','write_session008.py','integrate_session008.py','add_profiler_source008.py','audit_lifecycle_mutations.py','integrate_mutations008.py','finalize_batch.py']:
    ast.parse((ROOT/'Tools'/name).read_text(encoding='utf-8'),filename=name)
record=json.loads((R/'session008-diagnostic.json').read_text(encoding='utf-8'))
if not record['success'] or record['test_count']!=25:raise RuntimeError('Unexpected diagnostic result')
for key,path in [('script_sha256',ROOT/'Tools'/'lifecycle_span_witness.py'),('test_script_sha256',ROOT/'Tools'/'test_lifecycle_span_witness.py'),('test_output_sha256',R/'session008-test-output.txt'),('witness_sha256',R/'session008-witness.json')]:
    if record[key]!=sha(path):raise RuntimeError('Evidence hash changed: '+key)
sources=json.loads((R/'session008-sources.json').read_text(encoding='utf-8'))
started=dt.datetime.fromisoformat('2026-10-25T13:01:11+00:00');finished=dt.datetime.now(dt.timezone.utc)
receipt={'schema_version':2,'session':'008','parent_session_start_utc':'2026-10-25T12:59:29Z','observed_helper_start_utc':started.isoformat(),'finished_utc':finished.isoformat(),'elapsed_active_minutes':round((finished-started).total_seconds()/60,3),'idle_seconds':0,'status':'research-and-diagnostic-complete; local manifest audit follows','scope':'Owned Engineering and Performance lane only','delta':{'original_studies':len(studies),'original_study_body_words':sum(words(p.read_text(encoding='utf-8')) for p in studies),'new_markdown_guides':1,'new_offline_test_methods':25,'bounded_camera_runs_inside_one_test':630,'primary_source_review_receipts':len(sources['sources']),'new_media_bytes':0},'paths':[p.name for p in studies],'evidence':{'diagnostic':'Records/session008-diagnostic.json','diagnostic_sha256':sha(R/'session008-diagnostic.json'),'test_groups':record['groups'],'bounded_schedule_coverage':record['bounded_schedule_coverage'],'negative_controls':record['negative_controls'],'prior_tests':'181 prior Python test methods retained with verified source/log/witness hashes; not rerun in session008 finalization.','previous_blender_evidence':'Saved session004/005 artifacts preserved and rehashed; no Blender execution in session008.','source_inspection':'Official Roblox source sections, Epic Timing Insights text and pinned RbxUtil Trove module/tests; upstream applications and tests not executed.'},'source_review_modes':['Complete named API/source sections and focused existing study headings/excerpts read.','Pinned Trove code paths and complete test file read for invocation/ordering contracts.','Epic official Timing Insights page text opened; images not viewed; unavailable Riot article not used as evidence.'],'parallel_time_accounting':'Parent owns campaign elapsed accounting; do not add this interval to simultaneous root/helper time.','limits':['No live Studio, Blender, services, game, installs, accounts or purchases.','All new executions use original Python camera/scope/signal/interval fixtures, not Roblox engine objects.','630 bounded runs belong to one test method and do not prove every scheduling history.','No real profiler capture, media playback, network clock measurement, visual-quality acceptance or speedup claim.','Cleanup witness supports synchronous callbacks; actual async completion needs separate evidence.','Current approved movement, rigid R6, nonmesh VFX, UI and scoped control constraints retained.']}
mutations=json.loads((R/'session008-mutation-audit.json').read_text(encoding='utf-8'))
if not mutations['success'] or mutations['detected']!=5:raise RuntimeError('Unresolved mutation audit')
receipt['delta']['controlled_mutation_checks']=5
receipt['evidence']['mutation_audit']='Records/session008-mutation-audit.json'
receipt['evidence']['mutation_audit_sha256']=sha(R/'session008-mutation-audit.json')
receipt['evidence']['mutation_counting']='Five intentionally altered model copies detected by the same 25 methods; not 125 extra tests.'
write(R/'session008-receipt.json',receipt)
print(json.dumps({'delta':receipt['delta'],'elapsed_active_minutes':receipt['elapsed_active_minutes']},indent=2))

