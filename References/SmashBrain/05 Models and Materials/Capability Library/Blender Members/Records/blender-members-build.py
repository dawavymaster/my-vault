"""Reorganize verified Blender 4.4.3 RNA metadata into symbol references.

SPDX-License-Identifier: GPL-3.0-or-later
No Blender invocation, live edits, network acquisition or existing-vault edits.
"""
from pathlib import Path
from collections import Counter, defaultdict
from datetime import datetime, timezone
from urllib.parse import quote
import hashlib, html, json, os, re, shutil

V = Path('C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain')
OLD = V / '05 Models and Materials/Motion Atlas/Blender Python API Reference'
D = V / '05 Models and Materials/Capability Library/Blender Members'
O = Path('C:/Users/hayks/OneDrive/Documents/ChatGPT/Roblox Studio/outputs/StudioPlaybook')
SCRIPT = O / 'blender-members-build.py'
SNAP = OLD / 'Records/rna-snapshot.json'
RAW = json.loads(SNAP.read_text(encoding='utf-8'))
PRIOR = json.loads((OLD/'Records/manifest.json').read_text(encoding='utf-8'))
DECL = json.loads((OLD/'Records/type-source-declarations.json').read_text(encoding='utf-8'))
TM = {r['identifier']:r for r in PRIOR['type_notes_manifest']}
COMMIT = PRIOR['upstream_commit']
NOW = datetime.now(timezone.utc).isoformat()
SNAP_HASH = hashlib.sha256(SNAP.read_bytes()).hexdigest()
assert RAW['version'] == '4.4.3' and RAW['build_hash'] == '802179c51ccc'
assert SNAP_HASH == '944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158'

def js(v):
    return json.dumps(v, ensure_ascii=False, separators=(',',':'))

def sha(v):
    return hashlib.sha256(v).hexdigest()

def esc(v):
    s = html.escape(str(v), quote=False)
    return re.sub(r'([\\`*_\[\]])', r'\\\1', s)

def link(label, target, origin):
    rel = os.path.relpath(target, origin.parent).replace('\\','/')
    return f'[{esc(label)}]({quote(rel, safe="/")})'

def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip()+'\n', encoding='utf-8', newline='\n')

def record(path, obj):
    write(path, json.dumps(obj, ensure_ascii=False, indent=2))

def eligible(m):
    s = m.get('description','').strip()
    return bool(s and s.lower() not in {m['identifier'].replace('_',' ').lower(),m.get('name','').strip().lower()})

def bounded_name(name, limit):
    if len(name) <= limit:
        return name
    return name[:limit-13]+'-'+sha(name.encode())[:12]

def owner_dir(owner):
    return D/'Types'/bounded_name(owner,50)

rows=[]
excluded=[]
by_type=defaultdict(list)
by_subject=defaultdict(list)
for owner,t in RAW['types'].items():
    for kind,field in [('property','own_properties'),('function','own_functions')]:
        for position,m in enumerate(t[field]):
            key = f'{owner}:{kind}:{m["identifier"]}'
            if not eligible(m):
                excluded.append({'symbol_key':key,'reason':'blank-description' if not m.get('description','').strip() else 'description-repeats-identifier-or-display-name'})
                continue
            assert owner in TM
            assert re.fullmatch(r'[A-Za-z0-9_]+',owner) and re.fullmatch(r'[A-Za-z0-9_]+',m['identifier'])
            path = owner_dir(owner)/f'{kind}-{bounded_name(m["identifier"],44)}.md'
            assert len(str(path)) <= 240, f'Windows path budget exceeded: {path}'
            row={'owner':owner,'kind':kind,'member':m,'symbol_key':key,'path':path,'source_field':field,'source_position':position,'subject':TM[owner]['subject']}
            rows.append(row);by_type[owner].append(row);by_subject[row['subject']].append(row)
assert len(rows)==9700
assert len({r['symbol_key'] for r in rows})==9700
assert len({str(r['path']).lower() for r in rows})==9700

def fm(title, **kw):
    d={'title':title,'tags':['blender-api','symbol-reference','imported-metadata'],'date':'2026-10-17','status':'reference-metadata','implementation':False, 'source_version':RAW['version'],'source_commit':COMMIT,'evidence':'imported-rna-metadata-unreviewed','license':'GPL-3.0-or-later','tested_implementation':False}
    d.update(kw)
    return '---\n'+'\n'.join(f'{k}: {js(v)}' for k,v in d.items())+'\n---\n\n'

def description(m):
    s=m.get('description','')
    if not s:
        return ''
    return '\n'.join('> '+esc(l) for l in s.splitlines())+'\n\n'

def fields(m, omit):
    out=[]
    for k,v in m.items():
        if k not in omit:
            out.append(f'- `{k}`: `{js(v)}`')
    return '\n'.join(out)+'\n\n'

def enums(m):
    if 'enum_items_static' not in m:
        return ''
    out=['Static enum items recorded in this process:', '', '| Identifier | Display name | Description | Value |','|---|---|---|---|']
    for e in m['enum_items_static']:
        vals=[e.get('identifier',''),e.get('name',''),e.get('description',''),e.get('value','')]
        out.append('| '+' | '.join(esc(v).replace('|','&#124;').replace('\n','<br>') for v in vals)+' |')
    if not m['enum_items_static']:
        out += ['','No static enum items were exposed in this snapshot.']
    return '\n'.join(out)+'\n\n'

def references(m,kind):
    out=[]
    records=[m] if kind=='property' else m.get('parameters',[])
    for p in records:
        for field in ['fixed_type','srna']:
            if p.get(field):
                out.append((p.get('identifier',''),field,p[field]))
    return out

def member_text(r):
    owner,kind,m,p=r['owner'],r['kind'],r['member'],r['path']
    title=f'bpy.types.{owner}.{m["identifier"]} ({kind})'
    out=fm(title,member_kind=kind,symbol_key=r['symbol_key'],source_snapshot_sha256=SNAP_HASH,source_record_sha256=sha(js(m).encode()),source_json_path=f'types.{owner}.{r["source_field"]}[{r["source_position"]}]')
    out+=f'# {esc(title)}\n\n'
    out+='Related: '+' · '.join([link('Own-member index',p.parent/'INDEX.md',p),link('Existing type reference',OLD/TM[owner]['path'],p),link('Subject',D/'Subjects'/f'{r["subject"]}.md',p),link('Method and evidence limits',D/'METHOD.md',p),link('License',D/'LICENSE-AND-PROVENANCE.md',p)])+'\n\n'
    out+='Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.\n\n'
    out+='## Source description\n\n'+description(m)
    out+='## '+('Property' if kind=='property' else 'Function')+' metadata\n\n'
    out+=fields(m,{'description','enum_items_static','parameters'})
    out+=enums(m)
    if kind=='function':
        out+='## Parameters in recorded order\n\n'
        if not m['parameters']:
            out+='No parameters are exposed by this RNA record. This does not assert that arbitrary Python invocation succeeds.\n\n'
        for i,param in enumerate(m['parameters'],1):
            direction='output' if param.get('is_output') else 'input'
            out+=f'### {i}. {esc(param["identifier"])} — {direction}\n\n'
            out+=description(param)
            out+=fields(param,{'description','enum_items_static'})+enums(param)
    refs=references(m,kind)
    if refs:
        out+='## Recorded type relationships\n\n'
        for param,field,target in refs:
            label=f'{param}.{field} → {target}'
            if target in TM:
                route=link(label,OLD/TM[target]['path'],p)
            else:
                route=f'{esc(label)}; '+link('raw type record',SNAP,p)+f' (`types.{target}`)'
            if target in by_type:
                route+=' · '+link('documented own members',owner_dir(target)/'INDEX.md',p)
            out+='- '+route+'\n'
        out+='\n'
    out+='## Provenance\n\n'
    out+=f'Snapshot `{SNAP_HASH}`; record `{sha(js(m).encode())}`. '+link('Original complete RNA snapshot',SNAP,p)+'; '+link('Source acquisition receipt',OLD/'Records/source-acquisition.json',p)+'.\n\n'
    decl=DECL.get(owner,[])
    if decl:
        out+='The following match locates the **owning type declaration**, not the exact member implementation:\n\n'
        for d in decl:
            url=f'https://github.com/blender/blender/blob/{COMMIT}/{d["path"]}#L{d["line"]}'
            out+=f'- [{esc(d["path"])}:{d["line"]}]({url}) · '+link('preserved source',OLD/'Sources'/d['path'],p)+'\n'
        out+='\n'
    else:
        out+=f'No literal owning-type declaration match was recorded. [Pinned source revision](https://github.com/blender/blender/tree/{COMMIT}) and the snapshot provide provenance; no exact C++ member location is claimed.\n\n'
    out+='Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.\n'
    return out

for r in rows:
    write(r['path'],member_text(r))

for owner,items in by_type.items():
    p=owner_dir(owner)/'INDEX.md'
    out=fm(f'{owner} — documented own members')+f'# {esc(owner)} — documented own members\n\n'
    out+='Related: '+' · '.join([link('Archive index',D/'INDEX.md',p),link('Subject',D/'Subjects'/f'{items[0]["subject"]}.md',p),link('Full type reference',OLD/TM[owner]['path'],p)])+'\n\n'
    out+=f'{len(items)} eligible records defined at this extracted RNA level. The full type reference retains omitted sparse entries and inherited routes. This index is navigation, not an additional research study.\n\n'
    for kind in ['property','function']:
        selected=[r for r in items if r['kind']==kind]
        if selected:
            out+=f'## {kind.title()} records\n\n'
            for r in selected:
                out+='- '+link(r['member']['identifier'],r['path'],p)+'\n'
            out+='\n'
    write(p,out)

for subject,items in sorted(by_subject.items()):
    p=D/'Subjects'/f'{subject}.md'
    out=fm(f'Blender member route — {subject}')+f'# {esc(subject)}\n\nRelated: '+link('Archive index',D/'INDEX.md',p)+'\n\n'
    out+=f'{len(items):,} symbol references. Grouping is inherited from the existing local type archive and is a retrieval aid, not an official Blender classification.\n\n'
    for owner in sorted(set(r['owner'] for r in items)):
        out+='- '+link(owner,owner_dir(owner)/'INDEX.md',p)+f' — {len(by_type[owner])} symbols\n'
    write(p,out)

licenses=D/'Licenses';licenses.mkdir(parents=True,exist_ok=True)
license_records=[]
for name in ['AUTHORS','COPYING','GPL-license.txt','GPL3-license.txt','README.md.txt']:
    src=OLD/'Licenses'/name;dest=licenses/name;shutil.copyfile(src,dest)
    license_records.append({'file':str(dest.relative_to(D)).replace('\\','/'),'sha256':sha(src.read_bytes()),'copied_from':str(src),'identical':dest.read_bytes()==src.read_bytes()})

p=D/'LICENSE-AND-PROVENANCE.md'
out=fm('Blender member references — license and provenance')+'# License and provenance\n\nRelated: '+link('Archive index',D/'INDEX.md',p)+'\n\n'
out+='These cards reorganize the existing installed Blender RNA metadata archive. Attribution remains **Blender Authors and the upstream contributors**. This conversion and its generator are GPL-3.0-or-later; original source files retain their individual SPDX and copyright notices. This is not an official Blender publication, a newly tested implementation, or material licensed under the Blender Manual\'s Creative Commons terms.\n\n'
out+=f'The installed extraction reports version **4.4.3**, build **802179c51ccc**; the previously acquired corresponding source is pinned to **{COMMIT}**. '+link('The prior license/provenance analysis',OLD/'LICENSE-AND-PROVENANCE.md',p)+' records the individual GPL-2.0-or-later RNA/source notices, overall Blender README, retained source subset and acquisition procedure. That preserved source subset and its notices have not been changed.\n\n'
out+='## License and corresponding materials\n\n'
for name,label in [('GPL3-license.txt','GNU GPL version 3'),('GPL-license.txt','GNU GPL version 2'),('AUTHORS','Upstream authors'),('COPYING','Upstream COPYING'),('README.md.txt','Upstream README')]:
    out+='- '+link(label,licenses/name,p)+'\n'
out+='- '+link('Existing preserved source and acquisition manifest',OLD/'Records/source-acquisition.json',p)+'\n'
out+='- '+link('Existing complete RNA snapshot',SNAP,p)+'\n'
out+='- '+link('New conversion recipe',D/'Records/blender-members-build.py',p)+'\n'
out+='- '+link('Exact original extraction and source-acquisition recipe',OLD/'Recipe/README.md',p)+'\n\n'
out+=f'[Complete pinned upstream revision](https://github.com/blender/blender/tree/{COMMIT}). Preserve these linked materials and notices if redistributing the cards; this folder deliberately reuses the already preserved source instead of claiming its linked subset is a complete buildable Blender distribution.\n\n'
out+='## Changes made\n\n'
out+='One independently addressable Markdown card was generated per eligible own-property or own-function record. The renderer preserves the description, available metadata, static enum entries and parameters; it adds kind-qualified identity, source hashes, scope labels and actual type relationships. It omits unavailable values instead of inventing them. Sparse descriptions are excluded by a recorded deterministic rule. Formatting escapes Markdown/HTML metacharacters without rewriting source meaning. The exact data remains in the prior snapshot, with each selected record identified and hashed in the new manifest.\n\n'
out+='The type-declaration links are explicitly type-level locations. Missing matches use the pinned repository and snapshot; no exact member location is guessed. The published API website was not newly read or verified by this expansion. No new introspection process, Blender operation, live scene edit, asset import or game change occurred.\n'
write(p,out)

p=D/'METHOD.md'
out=fm('Blender member references — selection and evidence method')+'# Selection and evidence method\n\nRelated: '+link('Archive index',D/'INDEX.md',p)+'\n\n'
out+='## Selection and identity\n\n'
out+='The existing snapshot contains 9,800 own-property records and 1,970 own-function records. This expansion selects exactly **9,700**: **7,833 properties** and **1,867 functions**. A record qualifies when its description is nonblank and, after trimming and case normalization, is not exactly its identifier with underscores changed to spaces or its display name. The excluded 2,070 records remain in the full type archive; exclusion is a retrieval-quality choice, not a claim the symbol is invalid or useless.\n\n'
out+='The source extractor compares identifiers with the immediate RNA base to identify own members. Same-name inherited overrides are not expanded; Python convenience methods outside RNA, operators, dynamic enum results and third-party add-ons are not comprehensively represented. The new selection does not repair those upstream extraction limits.\n\n'
out+='Identity is **owner type + member kind + identifier**. Filenames include `property-` or `function-` and are grouped under the owning type. This avoids collisions such as the snapshot\'s property and function both named `RenderEngine.render`; the blank-description property is excluded here, while the function qualifies. Two different owning types with similarly worded metadata remain different symbols, not duplicated inherited cards. There are no cards for individual enum values or individual parameters.\n\n'
out+='## What metadata means here\n\n'
out+='The cards preserve recorded descriptions, names, property types/subtypes, units, read-only/required/output/animation flags, defaults, numeric ranges, arrays and static enum items when present. Function parameters retain their recorded order and direction. Absent fields are omitted. Raw flag names are retained rather than translated into stronger behavioral promises. In particular, a read-only flag is not an audit of all mutation pathways of a returned object or collection, and an exposed RNA function is not proof that an arbitrary Python call, context or lifetime is safe.\n\n'
out+='Static enum lists are only the values exposed by the extraction process. Empty lists are explicitly noted, not filled with guessed values. `default`, `default_array`, `hard_min` and `soft_min` retain their separate names and exact recorded values. They are not converted into recommended artistic settings. `is_registered` and `is_registered_optional` stay visible for callback-style function records; no runnable call signature is invented.\n\n'
out+='## Relationships and navigation\n\n'
out+='Every card links the existing full type page, its own type index, the local subject route, the method and licensing record. Additional links come only from `fixed_type` and `srna` fields on the member or its parameters. If a referenced type has no existing standalone page, the route goes to the raw snapshot and names the JSON key. A same-type index provides sibling navigation without pretending adjacent members are behaviorally interchangeable.\n\n'
out+='Every eligible card is reachable from the archive index through a subject and owner index. Those indexes are navigation documents, not additional API symbols or original research studies. The generated parent-backlink plan is supplied for the coordinator; this helper does not modify existing type pages.\n\n'
out+='## Evidence and version boundaries\n\n'
out+='These are **imported metadata references, unreviewed for behavior**. Full record matching and link validation verify conversion fidelity, not successful use. Representative rendered cards are checked against the stored records, but that does not amount to 9,700 behavioral reviews. No continuous footage, audio, native Blender execution, Studio execution, export, rendering or performance test is claimed. The published web API was not newly read.\n\n'
out+='The API snapshot is Blender 4.4.3; the separate manual archive follows a later main-branch snapshot. Do not combine their capabilities without checking the installed target version. Blender authoring, exported data and imported Roblox behavior require separate verification. This library is a lookup resource, not proof that Claude has been trained or that a SMASH artifact is production-ready.\n\n'
out+='Current SMASH constraints are external to this general API reference. A Blender mesh API does not authorize mesh VFX where the owner requires non-mesh spatial effects. Preserve approved locomotion/UI, the Green Lantern construct exception and the physical-prop distinction, rigid R6 authoring rules, and G-only stun/knockdown with the specifically approved punch-slowdown exception when implementing project work.\n\n'
out+='## Validation\n\n'
out+='The audit checks eligibility, qualified-symbol uniqueness, case-insensitive path uniqueness, metadata/description/parameter/static-enum equality, source hashes, all generated local link targets and fragments, index reachability, unchanged original type pages, and byte-identical license copies. It reports metadata tests separately from representative model text inspection. '+link('Validation receipt',D/'Records/validation.json',p)+', '+link('representative conversion review',D/'Records/representative-review.json',p)+' and '+link('manifest',D/'Records/manifest.json',p)+'.\n'
write(p,out)

p=D/'INDEX.md'
out=fm('Blender 4.4.3 — documented member reference')+'# Blender 4.4.3 — documented member reference\n\nRelated: '+link('Full type archive',OLD/'INDEX.md',p)+' · '+link('Method',D/'METHOD.md',p)+' · '+link('License',D/'LICENSE-AND-PROVENANCE.md',p)+'\n\n'
out+='**9,700 independently addressable symbol references:** 7,833 properties and 1,867 functions, grouped under 1,367 owning types. These are useful lookup cards converted from licensed installed RNA metadata, not 9,700 new studies or tested techniques. Their content is already represented in the full type archive; this expansion changes addressability and retrieval granularity.\n\n'
out+='Read '+link('selection, metadata and evidence boundaries',D/'METHOD.md',p)+' and '+link('license/provenance',D/'LICENSE-AND-PROVENANCE.md',p)+'. '+link('Existing complete type archive',OLD/'INDEX.md',p)+' retains sparse entries, wider class context and inherited-member routes.\n\n'
out+='## Subject routes\n\n'
for subject,items in sorted(by_subject.items()):
    out+='- '+link(subject,D/'Subjects'/f'{subject}.md',p)+f' — {len(items):,} symbols\n'
out+='\n## Records\n\n'
for label,name in [('Every symbol, source key and file hash','manifest.json'),('Conversion validation','validation.json'),('Excluded sparse records','excluded-members.json'),('Parent-type backlink plan','parent-backlinks.json'),('Generator','blender-members-build.py')]:
    out+='- '+link(label,D/'Records'/name,p)+'\n'
out+='\nSource version is installed Blender 4.4.3, not the separate manual\'s main-branch snapshot. No source website reading, new Blender process, game edit, runtime test, model-weight training or measured quality improvement is implied by this archive.\n'
write(p,out)

files=[]
for r in rows:
    p=r['path'];m=r['member']
    files.append({'symbol_key':r['symbol_key'],'path':p.relative_to(D).as_posix(),'owner':r['owner'],'kind':r['kind'],'identifier':m['identifier'],'subject':r['subject'],'source_json_path':f'types.{r["owner"]}.{r["source_field"]}[{r["source_position"]}]','source_record_sha256':sha(js(m).encode()),'output_sha256':sha(p.read_bytes()),'bytes':p.stat().st_size,'parameters':len(m.get('parameters',[])),'type_relationships':[{'member_or_parameter':a,'field':b,'type':c} for a,b,c in references(m,r['kind'])],'type_declaration_match':bool(DECL.get(r['owner']))})
record(D/'Records/excluded-members.json',{'total':len(excluded),'rule':'nonblank description not equal to identifier-with-spaces or display name, ignoring case and outer whitespace','excluded':excluded})
backlinks=[]
for owner in sorted(by_type):
    target=OLD/TM[owner]['path']
    addition='\n<!-- studio-capability-member-route -->\n## Individually addressable member references\n\n'+link(f'Documented own members of {owner}',owner_dir(owner)/'INDEX.md',target)+' provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.\n<!-- /studio-capability-member-route -->\n'
    backlinks.append({'owner':owner,'target_type_path':str(target),'expected_sha256_before_edit':sha(target.read_bytes()),'append_markdown':addition})
record(D/'Records/parent-backlinks.json',{'status':'plan only; existing type pages not edited','entries':backlinks})
manifest={'generated_utc':NOW,'source_snapshot':str(SNAP),'source_snapshot_sha256':SNAP_HASH,'source_version':RAW['version'],'build_hash':RAW['build_hash'],'source_commit':COMMIT,'evidence':'imported metadata, unreviewed behavior','source_webpages_read':False,'new_native_introspection':False,'live_edits':False,'behavior_tests':False,'eligible_symbol_cards':len(rows),'own_properties':sum(r['kind']=='property' for r in rows),'own_functions':sum(r['kind']=='function' for r in rows),'owner_indexes':len(by_type),'subject_indexes':len(by_subject),'supporting_markdown':3,'total_markdown':len(rows)+len(by_type)+len(by_subject)+3,'excluded':len(excluded),'licensed_metadata_reorganization_not_new_studies':True,'license':'GPL-3.0-or-later','licenses':license_records,'source_manifest_sha256':sha((OLD/'Records/manifest.json').read_bytes()),'records':files,'parent_backlinks_applied':False}
record(D/'Records/manifest.json',manifest)
record(O/'blender-members-manifest.json',{k:v for k,v in manifest.items() if k!='records'})
shutil.copyfile(SCRIPT,D/'Records/blender-members-build.py')
print(json.dumps({k:manifest[k] for k in ['eligible_symbol_cards','own_properties','own_functions','owner_indexes','subject_indexes','total_markdown','excluded']},indent=2))
