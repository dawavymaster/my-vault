"""Bounded mutation audit of our OWN synthetic model; never upstream Trove."""
from pathlib import Path
import datetime as dt,hashlib,json,os,re,subprocess,sys
ROOT=Path(__file__).resolve().parent.parent
OUT=ROOT/'Records'/'session008-mutations'
OUT.mkdir(exist_ok=True)
source=(ROOT/'Tools'/'lifecycle_span_witness.py').read_text(encoding='utf-8')
test_source=(ROOT/'Tools'/'test_lifecycle_span_witness.py').read_text(encoding='utf-8')
mutants=[
('older-release-restores-baseline',"if len(self.layers)==old:return False\n        self._refresh();return True","if len(self.layers)==old:return False\n        self.visible=copy.deepcopy(self.base);return True",'Older cleanup overwrites a still-active newer camera layer.'),
('cleanup-aborts-on-first-error',"except Exception as error:self.errors.append({'label':label,'error_type':type(error).__name__,'message':str(error)})","except Exception as error:raise",'A throwing disposer prevents remaining cleanup and error aggregation.'),
('late-adoption-silently-dropped',"if not self.active:self._dispose(label,callback);return False","if not self.active:return False",'A resource arriving after scope closure is neither adopted nor disposed.'),
('destroy-erases-pending-callback',"def destroy(self):self.alive=False;self.connections={}","def destroy(self):self.alive=False;self.connections={};self.queue=[]",'Model contract mismatch: source destruction incorrectly behaves like explicit disconnection.'),
('inclusive-sum-called-wall-time',"'wall_union_ms':union_length([(s['start'],s['end']) for s in roots])","'wall_union_ms':sum(s['end']-s['start'] for s in byid.values())",'Nested and parallel work double-counted as elapsed observed coverage.')
]
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
start=dt.datetime.now(dt.timezone.utc);rows=[]
for name,old,new,meaning in mutants:
    if source.count(old)!=1:raise RuntimeError('Mutation anchor is not unique: '+name)
    folder=OUT/name;folder.mkdir(exist_ok=True)
    if not folder.resolve().is_relative_to(OUT.resolve()):raise RuntimeError('Output escaped owned directory')
    model=folder/'lifecycle_span_witness.py';test=folder/'test_lifecycle_span_witness.py';log=folder/'test-output.txt'
    model.write_text(source.replace(old,new),encoding='utf-8');test.write_text(test_source,encoding='utf-8')
    result=subprocess.run([sys.executable,'-B','-m','unittest','-v','test_lifecycle_span_witness'],cwd=folder,capture_output=True,text=True)
    output=result.stdout+result.stderr;log.write_text(output,encoding='utf-8')
    names=re.findall(r'^(?:FAIL|ERROR): (test_\w+)',output,re.M)
    reached_suite='Ran 25 tests' in output
    rejected=result.returncode!=0 and reached_suite and bool(names)
    rows.append({'name':name,'meaning':meaning,'exit_code':result.returncode,'reached_25_method_suite':reached_suite,'detected':rejected,'failing_test_methods':names,'model_path':model.relative_to(ROOT).as_posix(),'model_sha256':sha(model),'test_path':test.relative_to(ROOT).as_posix(),'test_sha256':sha(test),'log_path':log.relative_to(ROOT).as_posix(),'log_sha256':sha(log)})
finish=dt.datetime.now(dt.timezone.utc)
record={'schema_version':1,'started_utc':start.isoformat(),'finished_utc':finish.isoformat(),'scope':'Controlled negative variants of original Python witness only; no production or upstream code changed','base_model_sha256':sha(ROOT/'Tools'/'lifecycle_span_witness.py'),'base_test_sha256':sha(ROOT/'Tools'/'test_lifecycle_span_witness.py'),'mutants':rows,'mutation_checks':len(rows),'detected':sum(r['detected'] for r in rows),'success':all(r['detected'] for r in rows),'counting':'Five mutation checks reuse the same 25 method identities; they are not 125 new tests.','limits':['Deliberate selected defects only; not complete mutation coverage or an engine test.','The deferred-destruction variant tests source-contract fidelity, not a proposed production optimization.','Original model and test bytes are unchanged.']}
(ROOT/'Records'/'session008-mutation-audit.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in record.items() if k!='mutants'},indent=2))
if not record['success']:raise SystemExit(1)

