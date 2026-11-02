# SPDX-License-Identifier: GPL-3.0-or-later
from pathlib import Path
from urllib.parse import unquote, urlsplit
import json,re,hashlib,datetime,collections,shutil
O=Path(__file__).parent
T=Path('C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/05 Models and Materials/Motion Atlas/Blender Python API Reference')
M=json.loads((T/'Records/manifest.json').read_text(encoding='utf-8'))
D=json.loads((T/'Records/rna-snapshot.json').read_text(encoding='utf-8'))
S=json.loads((T/'Records/source-acquisition.json').read_text(encoding='utf-8'))
shutil.copyfile(O/'blender-api-audit.py',T/'Recipe/blender-api-audit.py')
errors=[]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check(ok,issue):
    if not ok:errors.append(issue)
def words(s):return len(re.findall(r"\b\w+(?:['’-]\w+)*\b",s))
source_checked=0
for r in S['records']:
    f=T/r['local'];raw=f.read_bytes()
    check(len(raw)==r['bytes'],'source size '+r['path'])
    check(hashlib.sha256(raw).hexdigest()==r['sha256'],'source SHA256 '+r['path'])
    check(hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==r['repository_blob_sha1'],'source Git blob '+r['path'])
    source_checked+=1
license_checks=[]
for src,name in [('COPYING','COPYING'),('README.md.txt','README.md.txt'),('AUTHORS','AUTHORS'),('doc/license/GPL-license.txt','GPL-license.txt'),('doc/license/GPL3-license.txt','GPL3-license.txt')]:
    ok=(T/'Sources'/src).read_bytes()==(T/'Licenses'/name).read_bytes()
    check(ok,'license mismatch '+name);license_checks.append({'file':name,'byte_identical':ok,'sha256':sha(T/'Licenses'/name)})

note_files=sorted(T.rglob('*.md'))
check(not any('Sources' in f.relative_to(T).parts or 'Licenses' in f.relative_to(T).parts for f in note_files),'Raw Markdown source unexpectedly indexed')
type_hashes=[];descriptions=0;description_words=0;prop_count=0;function_count=0;param_count=0;field_count=0;enum_count=0
for r in M['type_notes_manifest']:
    f=T/r['path'];text=f.read_text(encoding='utf-8');t=D['types'][r['identifier']]
    check(sha(f)==r['output_sha256'],'output hash '+r['identifier'])
    check(hashlib.sha256(json.dumps(t,sort_keys=True,ensure_ascii=False).encode()).hexdigest()==r['source_record_sha256'],'record hash '+r['identifier'])
    check(bool(t['own_properties'] or t['own_functions']),'empty type '+r['identifier'])
    check(text.startswith('---\n'),'frontmatter '+r['identifier'])
    for required in ['imported-unreviewed','4.4.3','GPL-3.0-or-later','tested_implementation: false']:
        check(required in text,'missing status '+r['identifier']+' '+required)
    check(len(re.findall(r'^### property ',text,re.M))==len(t['own_properties']),'property heading count '+r['identifier'])
    check(len(re.findall(r'^### function ',text,re.M))==len(t['own_functions']),'function heading count '+r['identifier'])
    prop_count+=len(t['own_properties']);function_count+=len(t['own_functions'])
    for d in [t,*t['own_properties'],*t['own_functions'],*(p for fn in t['own_functions'] for p in fn['parameters'])]:
        desc=d.get('description')
        if desc:
            descriptions+=1;description_words+=words(desc)
            check(desc in text,'description not preserved '+r['identifier']+'.'+d.get('identifier','class'))
    for p in [*t['own_properties'],*(p for fn in t['own_functions'] for p in fn['parameters'])]:
        for key in ['type','subtype','unit','is_readonly','is_required','is_never_none','is_optional','is_output','is_enum_flag','is_animatable','is_array','array_length','array_dimensions','hard_min','hard_max','soft_min','soft_max','step','precision','default','default_flag','default_array']:
            if key in p:
                field_count+=1
                expected='`'+key+'`: `'+json.dumps(p[key],ensure_ascii=False).replace('`','\\`')+'`'
                check(expected in text,'missing metadata field '+r['identifier']+'.'+p['identifier']+'.'+key)
        for key in ['fixed_type','srna']:
            if isinstance(p.get(key),str):check('['+p[key]+'](' in text,'missing typed link '+r['identifier']+'.'+p['identifier']+'.'+key)
        for e in p.get('enum_items_static',[]):
            enum_count+=1
            esc=lambda s:str(s).replace('|','\\|').replace('\n','<br>')
            row='| `'+esc(e['identifier'])+'` | '+esc(e['name'])+' | '+esc(e['description'])+' | '+str(e['value'])+' |'
            check(row in text,'missing enum row '+r['identifier']+'.'+p['identifier']+'.'+e['identifier'])
    param_count+=sum(len(fn['parameters']) for fn in t['own_functions'])
    type_hashes.append(r['output_sha256'])
check(len(type_hashes)==len(set(type_hashes)),'duplicate type output')
check(prop_count==M['own_properties_documented'],'property total mismatch')
check(function_count==M['own_functions_documented'],'function total mismatch')

graph={};links=[];broken=[];external=set();note_hashes=[]
for f in note_files:
    text=f.read_text(encoding='utf-8');body=re.sub(r'^---\n.*?\n---\n','',text,flags=re.S)
    stripped=re.sub(r'```.*?```','',body,flags=re.S)
    graph[f.resolve()]=[]
    for raw in re.findall(r'!?\[[^\]]*\]\(([^\)]+)\)',stripped):
        target=raw.strip('<>')
        if urlsplit(target).scheme in ['http','https']:external.add(target);continue
        target=unquote(target.split('#',1)[0])
        if not target:continue
        resolved=(f.parent/target).resolve()
        # audit.json is the audit artifact written by this process below.
        exists=resolved.exists() or resolved==(T/'Records/audit.json').resolve()
        links.append({'from':f.relative_to(T).as_posix(),'target':target,'exists':exists})
        if not exists:broken.append(links[-1])
        if resolved.suffix=='.md':graph[f.resolve()].append(resolved)
    visible=re.sub(r'!?\[([^\]]*)\]\([^\)]+\)',r'\1',body)
    note_hashes.append({'path':f.relative_to(T).as_posix(),'sha256':sha(f),'bytes':f.stat().st_size,'visible_body_words':words(visible),'kind':'imported-api' if f.parent.name=='Types' else 'route-or-guide'})
todo=[(T/'INDEX.md').resolve()];seen=set()
while todo:
    f=todo.pop()
    if f in seen:continue
    seen.add(f);todo.extend(x for x in graph.get(f,[]) if x in graph)
unreachable=[str(f.relative_to(T)) for f in graph if f not in seen]
errors.extend('broken link '+str(x) for x in broken)
errors.extend('unreachable note '+x for x in unreachable)
shutil.copyfile(O/'blender-api-audit.py',T/'Recipe/blender-api-audit.py')
recipes=[{'path':f.relative_to(T).as_posix(),'sha256':sha(f)} for f in (T/'Recipe').glob('*.py')]
audit={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'passed':not errors,'errors':errors,
 'note_count':len(note_files),'type_note_count':len(type_hashes),'additional_route_guide_notes':len(note_files)-len(type_hashes),
 'source_files_hash_checked':source_checked,'licenses':license_checks,
 'properties_checked':prop_count,'functions_checked':function_count,'function_parameter_records_checked':param_count,
 'description_records_preserved':descriptions,'description_words_in_source_records':description_words,'raw_metadata_fields_presence_checked':field_count,'static_enum_rows_checked':enum_count,
 'local_link_checks':len(links),'broken_links':broken,'unreachable_notes':unreachable,'unique_type_outputs':len(set(type_hashes)),
 'external_urls_not_http_rechecked':len(external),'behavior_tests':False,'scene_tests':False,'import_export_tests':False,
 'representative_review_scope':'Selected conversion sections reviewed separately; imported-unreviewed evidence labels retained.',
 'raw_snapshot_sha256':sha(T/'Records/rna-snapshot.json'),'recipes':recipes,'notes':note_hashes}
for dest in [T/'Records/audit.json',O/'blender-api-audit.json']:dest.write_text(json.dumps(audit,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in audit.items() if k not in ['notes','recipes','licenses']},indent=2))
assert not errors,'Archive audit failed'
