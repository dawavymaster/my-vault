"""Execute the new offline model once and preserve its evidence."""
from pathlib import Path
import datetime as dt
import hashlib
import json
import re
import subprocess
import sys

TOOLS=Path(__file__).resolve().parent
RECORDS=TOOLS.parent/'Records'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,d):p.write_text(json.dumps(d,indent=2)+'\n',encoding='utf-8')
started=dt.datetime.now(dt.timezone.utc).isoformat()
run=subprocess.run([sys.executable,'-B','-m','unittest','test_delivery_contact_witness','-v'],cwd=TOOLS,capture_output=True,text=True)
output=run.stdout+run.stderr
(RECORDS/'session006-test-output.txt').write_text(output,encoding='utf-8')
count=re.search(r'Ran (\d+) tests?',output)
witness=subprocess.run([sys.executable,'-B',str(TOOLS/'delivery_contact_witness.py')],capture_output=True,text=True)
if witness.returncode:raise RuntimeError(witness.stderr)
data=json.loads(witness.stdout)
write(RECORDS/'session006-witness.json',data)
success=run.returncode==0 and count is not None and int(count[1])==28 and data['script_sha256']==sha(TOOLS/'delivery_contact_witness.py')
record={'schema_version':1,'started_utc':started,'finished_utc':dt.datetime.now(dt.timezone.utc).isoformat(),'scope':'executed original bounded offline protocol/algebra models; no Roblox engine, network traffic or performance benchmark','python':sys.version,'interpreter':sys.executable,'test_count':int(count[1]) if count else None,'exit_code':run.returncode,'success':success,'script_sha256':sha(TOOLS/'delivery_contact_witness.py'),'test_script_sha256':sha(TOOLS/'test_delivery_contact_witness.py'),'test_output_sha256':sha(RECORDS/'session006-test-output.txt'),'witness_sha256':sha(RECORDS/'session006-witness.json'),'groups':{'cosmetic_delivery':6,'cost_admission':4,'ideal_contact':8,'candidate_completeness':3,'impulse_relationships':3,'time_debt':4},'seeded_contact_cases':500,'seeded_contact_oracle':'Independent closest-approach distance; fixed seed20261025; counts as one test method, not 500 research tests.','negative_controls':['endpoint-only crossing misses','naive elapsed clamp erases debt','early candidate cap excludes the legal actor'],'limits':['No clock synchronization, production authorization, packet size, WorldRoot, Actor, physics solver, GPU or device timing tested.','Mass and coordinate domains are deliberately bounded synthetic inputs.']}
write(RECORDS/'session006-diagnostic.json',record)
print(json.dumps(record,indent=2))
sys.exit(0 if success else 1)
