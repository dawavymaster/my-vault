from pathlib import Path
from urllib.parse import unquote
from datetime import datetime, timezone
import collections, hashlib, json, re, shutil, yaml

V=Path('C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain')
R=V/'05 Models and Materials/Capability Library/Blender Operators'
O=Path('C:/Users/hayks/OneDrive/Documents/ChatGPT/Roblox Studio/outputs/StudioPlaybook')
snapshot=json.loads((R/'Records/operator-snapshot.json').read_text(encoding='utf-8'))
excluded=json.loads((R/'Records/excluded-operators.json').read_text(encoding='utf-8'))
excluded_ids={x['callname'] for x in excluded}
ops={x['callname']:x for x in snapshot['operators'] if x['callname'] not in excluded_ids}
warnings=json.loads((R/'Records/warnings.json').read_text(encoding='utf-8'))
errors=[];metadata=[];edges=[];card_records=[]
for path in sorted(R.rglob('*.md')):
    text=path.read_text(encoding='utf-8')
    fm=re.match(r'---\s*\n(.*?)\n---',text,re.S)
    data=yaml.safe_load(fm.group(1)) if fm else None
    if not data or data.get('implementation') is not False or not data.get('title') or not data.get('date'):
        metadata.append(str(path.relative_to(R)))
    for target in re.findall(r'\[[^\]]*\]\(([^\n)]+)\)',text):
        if target.startswith(('https://','http://')):continue
        decoded=unquote(target.split('#',1)[0])
        if not decoded:continue
        resolved=(path.parent/decoded).resolve()
        if not resolved.exists() and resolved not in [(R/'Records/manifest.json').resolve(),(R/'Records/audit.json').resolve()]:errors.append({'path':path.relative_to(R).as_posix(),'target':target})
        edges.append((str(path),str(resolved)))
    if path.parent.parent.name=='Operators':
        call=data['title'];op=ops.get(call)
        if not op:errors.append({'path':str(path),'reason':'unexpected or excluded card'});continue
        if op['description'] not in text:errors.append({'path':str(path),'reason':'description not preserved'})
        actual_parameters=re.findall(r'^### `([^`]+)`',text,re.M)
        expected_parameters=[p['identifier'] for p in op['parameters']]
        if actual_parameters!=expected_parameters:errors.append({'path':str(path),'reason':'parameter order or set differs'})
        if data.get('tested_operator_call') is not False or data.get('tested_poll') is not False:errors.append({'path':str(path),'reason':'incorrect evidence flag'})
        card_records.append({'callname':call,'path':path.relative_to(R).as_posix(),'parameters':len(op['parameters']),'source_description_words':len(re.findall(r'\w+',op['description'])),'bytes':path.stat().st_size,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
if len(card_records)!=len(ops):errors.append({'reason':'eligible-card count mismatch','cards':len(card_records),'expected':len(ops)})
if len({x['callname'] for x in card_records})!=len(card_records):errors.append({'reason':'duplicate callnames'})

src=json.loads((R/'Records/source-provenance.json').read_text(encoding='utf-8'))
old=V/'05 Models and Materials/Motion Atlas/Blender Python API Reference'
license_copy_checks=[]
for name in ['GPL3-license.txt','GPL-license.txt','AUTHORS','COPYING','README.md.txt']:
    match=(R/'Licenses'/name).read_bytes()==(old/'Licenses'/name).read_bytes()
    license_copy_checks.append({'file':name,'byte_identical_to_prior_preserved_copy':match})
    if not match:errors.append({'path':'Licenses/'+name,'reason':'license copy mismatch'})
for row in src['source_records']:
    path=R/row['local']
    if hashlib.sha256(path.read_bytes()).hexdigest()!=row['sha256']:errors.append({'path':row['local'],'reason':'preserved source hash mismatch'})

# Compare representative metadata rendering against the stored extraction, not execution.
representative=['bpy.ops.action.bake_keys','bpy.ops.object.delete','bpy.ops.mesh.primitive_cube_add','bpy.ops.transform.translate','bpy.ops.mesh.extrude_region_move','bpy.ops.export_scene.gltf','bpy.ops.import_scene.fbx','bpy.ops.wm.open_mainfile']
conversion=[]
for call in representative:
    op=ops.get(call)
    if not op:
        conversion.append({'callname':call,'status':'excluded or unavailable; not represented as checked'});continue
    path=R/'Operators'/op['namespace']/(op['operation']+'.md');text=path.read_text(encoding='utf-8')
    checks={'description':op['description'] in text,'all_parameter_headings':all('### `'+p['identifier']+'`' in text for p in op['parameters']),'parameter_descriptions':all(not p['description'] or p['description'] in text for p in op['parameters']),'explicit_context_limits':'No poll or operator was called' in text,'property_flag_distinction':'Property flags (not operator registration options)' in text if op['parameters'] else True,'unresolved_enums':all(p.get('default_validation') not in {'not-in-static-enum','not-verifiable-from-empty-static-enum'} or '**Unresolved enum default:**' in text for p in op['parameters'])}
    conversion.append({'callname':call,'checks':checks,'passed':all(checks.values())})
    if not all(checks.values()):errors.append({'callname':call,'reason':'representative conversion failure','checks':checks})

shutil.copyfile(O/'blender-operators-audit.py',R/'Recipe/blender-operators-audit.py')
all_files=[p for p in R.rglob('*') if p.is_file() and p.relative_to(R).as_posix() not in {'Records/manifest.json','Records/audit.json'}]
file_records=[{'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in sorted(all_files)]
manifest={'title':'Installed Blender 4.4.3 operator reference conversion','completed_utc':datetime.now(timezone.utc).isoformat(),'blender_version':snapshot['blender_version'],'build_hash':snapshot['build_hash'],'evidence':'imported-unreviewed metadata; no operator or poll invocation','counts':{'registered_operator_callnames':len(snapshot['operators']),'eligible_operator_cards':len(card_records),'excluded_sparse_or_undocumented':len(excluded),'namespaces':len(snapshot['namespaces']),'snapshot_parameter_records':snapshot['counts']['parameters'],'card_parameter_records':sum(x['parameters'] for x in card_records),'markdown_notes':len(list(R.rglob('*.md'))),'local_link_occurrences':len(edges),'unique_local_edges':len(set(edges)),'metadata_warnings':len(warnings['python_metadata_warnings']),'native_warning_lines':len(warnings['native_warning_lines']),'extraction_failures':len(snapshot['failures']),'copied_python_sources':len(src['source_records']),'source_files_bytes':sum((R/r['local']).stat().st_size for r in src['source_records']),'archive_bytes_excluding_self_and_audit':sum(x['bytes'] for x in file_records)},'eligibility':'No explicit undocumented operators; at least four words in operator description or one parameter description. Sparse records retained in namespace tables and raw metadata. No count target overrides eligibility.','operators':card_records,'files':file_records,'source_provenance':'Records/source-provenance.json','warnings':'Records/warnings.json','exclusions':'Records/excluded-operators.json','limits':['No operator, poll, invoke, execute, undo, import, export, scene load or save tested.','No live Blender or Studio session contacted.','Factory registration inventory differs from customized sessions and other versions.','Complete operator context predicates and bl_options not inferred from RNA property flags.','Expected official API endpoints not individually HTTP-verified.','Most native C/C++ definitions not individually mapped; Python class matches are syntactic.','Imported records are not individually authored lessons or individually studied techniques.']}
audit={'checked_utc':datetime.now(timezone.utc).isoformat(),'method':'Filesystem conversion checks and source-hash checks; no Blender operators executed','passed':not errors and not metadata,'errors':errors,'metadata_failures':metadata,'representative_conversion_checks':conversion,'counts':manifest['counts'],'license_checks':{'gltf_comparison':src['gltf_pinned_source_comparison'],'copied_licenses':license_copy_checks,'source_hashes_valid':not any(x.get('reason')=='preserved source hash mismatch' for x in errors)}}
(R/'Records/manifest.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
(R/'Records/audit.json').write_text(json.dumps(audit,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
(O/'blender-operators-manifest.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
(O/'blender-operators-audit.json').write_text(json.dumps(audit,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps(audit,indent=2,ensure_ascii=False))
