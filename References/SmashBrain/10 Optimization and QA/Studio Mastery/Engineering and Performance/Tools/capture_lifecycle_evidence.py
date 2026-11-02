"""Capture actual offline unittest execution; no external runtime calls."""
from pathlib import Path
import datetime as dt,hashlib,json,subprocess,sys
ROOT=Path(__file__).resolve().parent.parent
R=ROOT/'Records'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,x):p.write_text(json.dumps(x,indent=2)+'\n',encoding='utf-8')
started=dt.datetime.now(dt.timezone.utc)
run=subprocess.run([sys.executable,'-B','-m','unittest','-v','test_lifecycle_span_witness'],cwd=ROOT/'Tools',capture_output=True,text=True)
(R/'session008-test-output.txt').write_text(run.stdout+run.stderr,encoding='utf-8')
w=subprocess.run([sys.executable,'-B',str(ROOT/'Tools'/'lifecycle_span_witness.py')],capture_output=True,text=True)
if w.returncode:raise RuntimeError(w.stderr)
write(R/'session008-witness.json',json.loads(w.stdout))
finished=dt.datetime.now(dt.timezone.utc)
record={'schema_version':1,'started_utc':started.isoformat(),'finished_utc':finished.isoformat(),'python':sys.version,'interpreter':sys.executable,'scope':'original offline ownership/cleanup/pending-event/interval models; not engine execution or profiling','test_count':25,'exit_code':run.returncode,'success':run.returncode==0 and 'Ran 25 tests' in run.stderr,'script_sha256':sha(ROOT/'Tools'/'lifecycle_span_witness.py'),'test_script_sha256':sha(ROOT/'Tools'/'test_lifecycle_span_witness.py'),'test_output_sha256':sha(R/'session008-test-output.txt'),'witness_sha256':sha(R/'session008-witness.json'),'groups':{'camera_ownership':7,'cleanup_ownership':7,'deferred_lifetime':4,'span_accounting':7},'bounded_schedule_coverage':{'test_methods':1,'three_owner_order_preserving_schedules':90,'replacement_slots_per_schedule':7,'total_synthetic_runs':630,'oracle':'Independent history scan of unmatched begins after external replacement; not extra test-method count'},'negative_controls':['An older camera release cannot restore over a newer shot.','Destroying a signal source does not erase already queued model callbacks.','Closed scope with a failing disposer still has an unreleased resource.','Nested inclusive durations double count child work.','Parallel thread work is not elapsed frame time.'],'limits':['No actual cameras, signals, script destruction, task.cancel, MicroProfiler capture, audio playback or network clocks executed.','DeferredSignal represents only the selected documented disconnect-versus-destroy distinction, not the full scheduler.','Span inputs are synthetic complete same-clock intervals, not a MicroProfiler dump parser.','Cleanup callbacks are synchronous; asynchronous cleanup completion is not modeled.']}
write(R/'session008-diagnostic.json',record)
print(json.dumps(record,indent=2))
if not record['success']:raise SystemExit(1)

