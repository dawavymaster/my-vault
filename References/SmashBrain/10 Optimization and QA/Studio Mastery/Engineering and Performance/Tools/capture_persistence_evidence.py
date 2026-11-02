"""Capture the changed bounded persistence model and its actual offline tests."""
from pathlib import Path
import datetime as dt
import hashlib
import json
import re
import subprocess
import sys
TOOLS=Path(__file__).resolve().parent
R=TOOLS.parent/'Records'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,data):p.write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
started=dt.datetime.now(dt.timezone.utc).isoformat()
run=subprocess.run([sys.executable,'-B','-m','unittest','test_persistence_fault_witness','-v'],cwd=TOOLS,capture_output=True,text=True)
output=run.stdout+run.stderr;(R/'session007-test-output.txt').write_text(output,encoding='utf-8')
match=re.search(r'Ran (\d+) tests?',output)
witness=subprocess.run([sys.executable,'-B',str(TOOLS/'persistence_fault_witness.py')],capture_output=True,text=True)
if witness.returncode:raise RuntimeError(witness.stderr)
data=json.loads(witness.stdout);write(R/'session007-witness.json',data)
record={'schema_version':1,'started_utc':started,'finished_utc':dt.datetime.now(dt.timezone.utc).isoformat(),'python':sys.version,'interpreter':sys.executable,'scope':'original bounded offline fake storage/queue/recovery models; no platform service or performance test','test_count':int(match[1]) if match else None,'exit_code':run.returncode,'script_sha256':sha(TOOLS/'persistence_fault_witness.py'),'test_script_sha256':sha(TOOLS/'test_persistence_fault_witness.py'),'test_output_sha256':sha(R/'session007-test-output.txt'),'witness_sha256':sha(R/'session007-witness.json'),'groups':{'concurrent_transform':7,'ambiguous_write':5,'temporary_queue':5,'selective_recovery':8},'interleaving_scope':{'writers':2,'phases':['read','transform','commit'],'schedules_per_scenario':20,'scenarios':2,'counting':'Two unit methods contain forty schedule cases; not forty extra tests.'},'negative_controls':['External callback notice escapes a discarded proposal.','Identical error responses hide different commit outcomes.','Acknowledging temporary work before processing loses the only queue copy.','Whole-snapshot overwrite loses legitimate later fields.','Same-value ABA history is not safe automatic repair evidence.'],'limits':['No DataStore, MemoryStore, purchase callback, real cache, shutdown, Open Cloud traffic or player data accessed.','Per-field recovery lineage is externally supplied synthetic application evidence, not a built-in Roblox guarantee.','The recovery apply function expects its internally generated trusted plan, not arbitrary untrusted documents.']}
record['success']=run.returncode==0 and record['test_count']==25 and data['script_sha256']==record['script_sha256']
write(R/'session007-diagnostic.json',record);print(json.dumps(record,indent=2));sys.exit(0 if record['success'] else 1)
