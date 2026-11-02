"""Convert the pinned installed RNA snapshot into licensed operator reference cards."""
from pathlib import Path
from urllib.parse import quote, unquote
from datetime import datetime, timezone
import ast, collections, hashlib, json, os, re, shutil, urllib.request

V=Path('C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain')
O=Path('C:/Users/hayks/OneDrive/Documents/ChatGPT/Roblox Studio/outputs/StudioPlaybook')
ROOT=V/'05 Models and Materials/Capability Library/Blender Operators'
OLD=V/'05 Models and Materials/Motion Atlas/Blender Python API Reference'
MEM=ROOT.parent/'Blender Members'
SCRIPTS=Path('C:/Program Files/Blender Foundation/Blender 4.4/4.4/scripts')
COMMIT='802179c51ccc68b776e7a2fad23503b961577013'
snapshot=json.loads((ROOT/'Records/operator-snapshot.json').read_text(encoding='utf-8'))
assert snapshot['blender_version']=='4.4.3' and snapshot['build_hash']=='802179c51ccc'

def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def link(src,dst,label):return '['+label+']('+quote(os.path.relpath(dst,src.parent).replace('\\','/'),safe='/.-_')+')'
def out(path,text):
    path.parent.mkdir(parents=True,exist_ok=True);path.write_text(text.rstrip()+'\n',encoding='utf-8')
def cell(text):return str(text).replace('|','\\|').replace('\n','<br>')
def jsonval(x):return json.dumps(x,ensure_ascii=False)
def wc(s):return len(re.findall(r'\w+',s))

eligible=[];excluded=[]
for op in snapshot['operators']:
    reason=None
    if 'undocumented' in op['description'].lower():reason='Operator description explicitly undocumented; retained in snapshot, no standalone card.'
    elif wc(op['description'])<4 and not any(wc(p['description'])>=4 for p in op['parameters']):reason='Sparse description below four words and no parameter description at least four words; namespace row only.'
    if reason:excluded.append({'callname':op['callname'],'rna_identifier':op['rna_identifier'],'description':op['description'],'parameter_count':len(op['parameters']),'reason':reason})
    else:eligible.append(op)
paths={op['callname']:ROOT/'Operators'/op['namespace']/(op['operation']+'.md') for op in eligible}
rna_map={op['rna_identifier']:op for op in snapshot['operators']}

# Read installed Python declarations without importing or executing those modules.
python_matches=collections.defaultdict(list);parse_warnings=[]
known={op['callname'] for op in snapshot['operators']}
for path in SCRIPTS.rglob('*.py'):
    try:
        payload=path.read_text(encoding='utf-8-sig');tree=ast.parse(payload)
    except Exception as exc:
        parse_warnings.append({'file':str(path),'error':type(exc).__name__+': '+str(exc)});continue
    for node in ast.walk(tree):
        if not isinstance(node,ast.ClassDef):continue
        call=None
        for sub in node.body:
            if isinstance(sub,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='bl_idname' for t in sub.targets) and isinstance(sub.value,ast.Constant) and isinstance(sub.value.value,str):call='bpy.ops.'+sub.value.value
        if not call and '_OT_' in node.name:
            ns,name=node.name.split('_OT_',1);call='bpy.ops.'+ns.lower()+'.'+name
        if call in known:
            python_matches[call].append({'installed_path':str(path),'relative_path':path.relative_to(SCRIPTS).as_posix(),'class_name':node.name,'line':node.lineno,'spdx':re.findall(r'SPDX-License-Identifier:\s*([^\r\n]+)',payload),'sha256':digest(path)})

source_records=[];copied=set()
for matches in python_matches.values():
    for row in matches:
        rel=row['relative_path']
        if rel in copied:continue
        copied.add(rel);dest=ROOT/'Sources/scripts'/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(row['installed_path'],dest)
        source_records.append({**row,'local':dest.relative_to(ROOT).as_posix(),'expected_pinned_url':'https://github.com/blender/blender/blob/'+COMMIT+'/scripts/'+rel,'pinned_url_individually_verified':False})

for name in ['GPL3-license.txt','GPL-license.txt','AUTHORS','COPYING','README.md.txt']:
    dest=ROOT/'Licenses'/name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(OLD/'Licenses'/name,dest)
apache_url='https://www.apache.org/licenses/LICENSE-2.0.txt'
apache=urllib.request.urlopen(apache_url,timeout=30).read();(ROOT/'Licenses/Apache-2.0.txt').write_bytes(apache)
gltf_rel='addons_core/io_scene_gltf2/__init__.py'
gltf_url='https://raw.githubusercontent.com/blender/blender/'+COMMIT+'/scripts/'+gltf_rel
upstream=urllib.request.urlopen(gltf_url,timeout=30).read()
local=(SCRIPTS/gltf_rel).read_bytes()
gltf_match=upstream.replace(b'\r\n',b'\n')==local.replace(b'\r\n',b'\n')
gltf_comparison={'normalized_text_equal':gltf_match,'exact_bytes_equal':upstream==local,'installed_sha256':hashlib.sha256(local).hexdigest(),'upstream_sha256':hashlib.sha256(upstream).hexdigest(),'normalization':'CRLF to LF only','url':gltf_url}
if not gltf_match:raise RuntimeError('Pinned glTF source differs beyond line endings; inspect before licensing/rendering')
for row in source_records:
    if row['relative_path']==gltf_rel:row['pinned_url_individually_verified']=True

by_namespace=collections.defaultdict(list)
for op in eligible:by_namespace[op['namespace']].append(op)

for op in eligible:
    path=paths[op['callname']]
    lines=['---','title: '+jsonval(op['callname']),'date: 2026-10-17','tags: [blender-operators, official-reference, imported-metadata]','evidence: imported-unreviewed','implementation: false','tested_operator_call: false','tested_poll: false','blender_version: "4.4.3"','build_hash: "802179c51ccc"','license: "GPL-3.0-or-later; upstream notices retained"','---','', '# '+op['callname'],'','Related: '+link(path,ROOT/'Namespaces'/(op['namespace']+'.md'),op['namespace']+' namespace')+' · '+link(path,ROOT/'METHOD.md','Reading contract')+' · '+link(path,ROOT/'LICENSE-AND-PROVENANCE.md','Provenance'),'', '## Installed description','',op['description'],'', '| Identity | Captured value |','| --- | --- |','| RNA identifier | `'+op['rna_identifier']+'` |','| Display name | '+cell(op['name'])+' |','| RNA base | `'+str(op['base'])+'` |','| Keyword-property records | '+str(len(op['parameters']))+' |','', '## Parameters','']
    if not op['parameters']:lines+=['No keyword properties were exposed by this operator RNA. This does not mean the operation is context-free.','']
    for p in op['parameters']:
        lines+=['### `'+p['identifier']+'` — '+p['type'],'',p['description'] or '*No parameter description exposed.*','']
        if p.get('default_validation') in {'not-in-static-enum','not-verifiable-from-empty-static-enum'}:
            lines+=['**Unresolved enum default:** '+p['default_validation']+'. The extracted value below is metadata, not a recommended executable argument.','']
        rows=[]
        for key in ['name','subtype','unit','default','default_flag','default_array','array_length','array_dimensions','hard_min','hard_max','soft_min','soft_max','step','precision','fixed_type','srna','default_validation']:
            if key in p and p[key] is not None and not (key in ['array_length','array_dimensions'] and not p.get('is_array')):
                rows.append('| `'+key+'` | '+cell(jsonval(p[key]))+' |')
        if rows:lines+=['| Metadata | Value |','| --- | --- |']+rows+['']
        flags={k:v for k,v in p.items() if k.startswith('is_')}
        if flags:lines+=['Property flags (not operator registration options):','', '```json',json.dumps(flags,indent=2),'```','']
        enum=p.get('enum_items_static')
        if enum is not None:
            if enum:
                lines+=['Static enum items; dynamic/context choices are not evaluated:','','| Identifier | Label | Value | Description |','| --- | --- | --- | --- |']
                lines+=['| `'+cell(e['identifier'])+'` | '+cell(e['name'])+' | '+str(e['value'])+' | '+cell(e['description'])+' |' for e in enum]
                lines+=['']
            else:lines+=['No static enum items exposed. Do not interpret this as an empty set of legal runtime choices.','']
    typed=[]
    for p in op['parameters']:
        typename=p.get('fixed_type') or p.get('srna')
        if not typename:continue
        if typename in rna_map:
            other=rna_map[typename]
            target=paths.get(other['callname'],ROOT/'Namespaces'/(other['namespace']+'.md'))
            typed.append(link(path,target,'`'+p['identifier']+'` → '+other['callname'])+' (RNA typed property; macro/operation execution not tested).')
        elif (OLD/'Types'/(typename+'.md')).exists():typed.append(link(path,OLD/'Types'/(typename+'.md'),'`'+p['identifier']+'` → '+typename)+' (RNA fixed type).')
    if typed:lines+=['## Typed relationships','']+['- '+s for s in dict.fromkeys(typed)]+['']
    lines+=['## Context and evidence boundary','','Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See '+link(path,MEM/'Types/Operator/function-poll.md','Operator.poll')+' and '+link(path,OLD/'Types/Context.md','Context')+'.','', 'This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.','', '## Source','', '- Blender 4.4.3, build `802179c51ccc`; '+link(path,ROOT/'Records/operator-snapshot.json','raw extraction')+'.','- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.'+op['namespace']+'.html#'+op['callname']+'). Individual endpoint not verified.']
    for row in python_matches.get(op['callname'],[]):
        lines+=['- Installed declaration '+link(path,ROOT/'Sources/scripts'/row['relative_path'],row['relative_path'])+', class `'+row['class_name']+'`, line '+str(row['line'])+'; source notice '+', '.join(row['spdx'] or ['not found; see provenance'])+'. Declaration matched syntactically, not behaviorally reviewed.']
    out(path,'\n'.join(lines))

for ns in sorted(x['name'] for x in snapshot['namespaces']):
    path=ROOT/'Namespaces'/(ns+'.md')
    entries=by_namespace[ns];sparse=[x for x in excluded if x['callname'].split('.')[2]==ns]
    lines=['---','title: "Blender operators — '+ns+'"','date: 2026-10-17','tags: [index, blender-operators]','evidence: imported-unreviewed','implementation: false','---','','# '+ns+' operators','','Related: '+link(path,ROOT/'INDEX.md','Operator archive')+' · '+link(path,ROOT/'METHOD.md','Method and limitations'),'','These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.','','## Documented operation cards','','| Call | Installed description |','| --- | --- |']
    for op in entries:lines+=['| '+link(path,paths[op['callname']],op['callname'])+' | '+cell(op['description'])+' |']
    if sparse:
        lines+=['','## Sparse or excluded operations','','These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.','','| Call | Description | Reason |','| --- | --- | --- |']
        for row in sparse:lines+=['| `'+row['callname']+'` | '+cell(row['description'])+' | '+cell(row['reason'])+' |']
    out(path,'\n'.join(lines))

warnings={'python_metadata_warnings':snapshot['warnings'],'extraction_failures':snapshot['failures'],'source_ast_parse_warnings':parse_warnings,'native_warning_lines':[x for x in (O/'blender-operators-introspection.log').read_text(encoding='utf-8-sig').splitlines() if 'WARN' in x]}
out(ROOT/'Records/warnings.json',json.dumps(warnings,indent=2,ensure_ascii=False))
out(ROOT/'Records/excluded-operators.json',json.dumps(excluded,indent=2,ensure_ascii=False))
out(ROOT/'Records/python-source-matches.json',json.dumps(dict(python_matches),indent=2,ensure_ascii=False))
out(ROOT/'Records/source-provenance.json',json.dumps({'captured_utc':datetime.now(timezone.utc).isoformat(),'commit':COMMIT,'prior_archive_provenance':str(OLD/'Records/source-acquisition.json'),'prior_archive_provenance_sha256':digest(OLD/'Records/source-acquisition.json'),'source_records':source_records,'gltf_pinned_source_comparison':gltf_comparison,'apache_license_url':apache_url,'apache_license_sha256':hashlib.sha256(apache).hexdigest(),'limits':'Most installed Python files have local hashes and expected pinned URLs, not independent upstream byte comparison. Most native operator definitions were not individually located. No operator source was executed by this converter.'},indent=2,ensure_ascii=False))
shutil.copyfile(O/'blender-operators-introspection.log',ROOT/'Records/introspection.log')
for name in ['blender-operators-extract.py','blender-operators-build.py']:
    (ROOT/'Recipe').mkdir(exist_ok=True);shutil.copyfile(O/name,ROOT/'Recipe'/name)

index=['---','title: "Blender operator reference — installed 4.4.3"','date: 2026-10-17','tags: [index, blender-operators, official-reference]','evidence: imported-unreviewed','implementation: false','license: GPL-3.0-or-later','---','','# Blender operator reference — installed 4.4.3','','Related: [Method](METHOD.md) · [License and provenance](LICENSE-AND-PROVENANCE.md) · [Conversion review](CONVERSION-REVIEW.md)','',f'This archive contains **{len(eligible):,} distinct documented operator cards**, drawn from **{len(snapshot["operators"]):,} registered callnames** across **{len(snapshot["namespaces"])} namespaces** in a separate Blender 4.4.3 factory-startup background process. The snapshot preserves {snapshot["counts"]["parameters"]:,} parameter records. No operator, poll function, import, export, file load/save or live Blender scene operation was invoked.','',f'Another **{len(excluded)} sparse or explicitly undocumented operations** are retained in namespace tables and the exclusion record, not inflated into individual notes. {len(snapshot["warnings"])} metadata warnings remain explicit. These are imported reference records, not individually studied techniques or runtime-certified recipes.','','## Namespace routes','','| Namespace | Cards |','| --- | --- |']
for ns in sorted(by_namespace):index+=['| '+link(ROOT/'INDEX.md',ROOT/'Namespaces'/(ns+'.md'),ns)+' | '+str(len(by_namespace[ns]))+' |']
index+=['','## Read before using','','Read [method and constraints](METHOD.md), [provenance](LICENSE-AND-PROVENANCE.md), the [snapshot](Records/operator-snapshot.json), [warnings](Records/warnings.json), [exclusions](Records/excluded-operators.json) and [manifest](Records/manifest.json). For each actual task, verify context and test only within its authorized scope. Do not use this catalog as permission to invoke destructive operators.','',link(ROOT/'INDEX.md',OLD/'INDEX.md','Existing type archive')+' · '+link(ROOT/'INDEX.md',MEM/'INDEX.md','Existing member archive')+' · '+link(ROOT/'INDEX.md',V/'14 Studio Production/Workflows/Reference-first creation and visual acceptance.md','Visual acceptance workflow'),'', 'Current SMASH constraints remain authoritative: approved locomotion/UI, rigid R6 and its owner overlap standard, G-only opponent control denial with the specific approved punch-slowdown exception, and non-mesh VFX except Green Lantern constructs. Physical props remain meshes. This catalog changes no game or authoring scene.']
out(ROOT/'INDEX.md','\n'.join(index))
out(ROOT/'METHOD.md','''---
title: "Blender operator archive — method and limitations"
date: 2026-10-17
tags: [blender-operators, method]
evidence: imported-unreviewed
implementation: false
---

# Method and limitations

Related: [Archive](INDEX.md) · [Provenance](LICENSE-AND-PROVENANCE.md)

The extraction ran the installed executable with `--background --factory-startup --disable-autoexec` and an original metadata reader. It enumerated `dir(bpy.ops)`, enumerated each namespace, obtained each operator's `get_rna_type()`, and read RNA identity and property metadata. It did not call any operator or `poll()`, load a user file, save a scene, create an authored object or contact the live Blender MCP session. Factory startup uses a separate process; its registered inventory can differ from a customized interactive session or another Blender version.

Eligibility is deliberately conservative. Explicitly undocumented descriptions are excluded from standalone cards. Descriptions shorter than four words are also excluded unless at least one parameter has a description of four words or more. Exclusions remain visible with actual descriptions and reasons. This is a retrieval-quality filter, not a claim that excluded operators are useless or unavailable. No target count overrides it.

The cards preserve exact descriptions, labels, numeric bounds, defaults, array dimensions, static enums and property flags where exposed. A blank description stays blank. `is_required`, `is_hidden`, `is_skip_save` and other property flags are captured properties; they are not a substitute for operator `bl_options`, undo behavior or context predicates. Numeric ranges are RNA constraints, not recommended settings. Pointer and collection properties link to genuine fixed types or macro operator properties when a corresponding local record exists.

Enum defaults are especially limited. Dynamic choices are not evaluated. Empty static lists and defaults that cannot be matched to preserved identifiers are flagged. `default_flag` is captured separately for enum flags. Native warnings are preserved in the log and warning record. A displayed empty string or set with unresolved metadata must not be copied into a script as a proven valid argument.

Every operator still needs an actual-context check before execution in an authorized task. Editor area, region, mode, active object, selection, editability and version can matter; this converter did not determine the full predicate for each operation. No cards claim that `poll()` passed, that invoking differs from executing in a tested way, or that an undo path works. Existing type/member references explain exposed interface contracts separately. Normal-speed visual review and Roblox import tests remain distinct evidence requirements.

Python declaration matches are found by parsing installed files without importing them. A literal `bl_idname` or matching `_OT_` class name locates a declaration candidate; it is not an audited inheritance or runtime dispatch map. Matched source files retain exact bytes and license notices. Native C/C++ declarations were not individually resolved in this pass. The pinned Blender source tree and prior provenance archive remain the source route.

The manifest records hashes, link checks and representative conversion comparisons. These checks establish conversion consistency only. No media was viewed, no production behavior was tested, and no new authored lessons about every listed operation were claimed.
''')
out(ROOT/'LICENSE-AND-PROVENANCE.md','''---
title: "Blender operators — license and provenance"
date: 2026-10-17
tags: [blender-operators, provenance, licensing]
implementation: false
license: GPL-3.0-or-later
---

# License and provenance

Related: [Archive](INDEX.md) · [Method](METHOD.md)

Metadata was obtained from installed Blender 4.4.3 build `802179c51ccc`, matching pinned upstream commit `802179c51ccc68b776e7a2fad23503b961577013`. The corresponding [official source tree](https://github.com/blender/blender/tree/802179c51ccc68b776e7a2fad23503b961577013) is the version route. This is an independently rearranged reference archive, not an official Blender publication or endorsement.

Blender as a whole uses GPL version 3, with individual compatible source notices retained. The existing API archive preserves the matching source acquisition and license basis. This conversion and original wrapper/recipe are offered under GPL-3.0-or-later; original files retain their own notices. Do not relabel all component code as GPL. In particular, the bundled glTF importer/exporter source carries Apache-2.0 attribution to the glTF-Blender-IO authors. Its installed `__init__.py` matches the pinned official Blender source after CRLF-to-LF normalization only; raw byte hashes differ and both are recorded. The installed bytes and notice are preserved. The Apache license text is included alongside the GPL texts.

Attribution belongs to Blender Authors and the contributors named in upstream AUTHORS and each copied source file. Installed Python declaration files are copied byte-for-byte; most have expected pinned source URLs and local hashes, not individual remote verification. The source record distinguishes this from the glTF comparison. This subset is not a complete buildable Blender distribution. No Blender Manual Creative Commons license is applied to API implementation metadata.

- [GNU GPL version 3](Licenses/GPL3-license.txt)
- [GNU GPL version 2](Licenses/GPL-license.txt)
- [Apache License 2.0](Licenses/Apache-2.0.txt)
- [AUTHORS](Licenses/AUTHORS)
- [COPYING](Licenses/COPYING)
- [Upstream README](Licenses/README.md.txt)
- [Source provenance and hashes](Records/source-provenance.json)
- [Python declaration matches](Records/python-source-matches.json)
- [Exact installed snapshot](Records/operator-snapshot.json)

Descriptions and parameter metadata were preserved without claiming original authorship. Namespace routing, evidence labels and limitations are this conversion's additions. Source files were never executed by the converter. Individual expected documentation endpoints were not HTTP-verified; installed introspection is the evidence source.
''')

print(json.dumps({'eligible_cards':len(eligible),'excluded':len(excluded),'namespaces':len(snapshot['namespaces']),'metadata_warnings':len(snapshot['warnings']),'python_matched_operators':len(python_matches),'copied_python_sources':len(source_records),'source_parse_warnings':len(parse_warnings),'gltf_pinned_match':gltf_match},indent=2))
