# SPDX-License-Identifier: GPL-3.0-or-later
from pathlib import Path
from urllib.parse import quote
import json, re, hashlib, datetime, shutil, collections
O=Path(__file__).parent
T=Path('C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/05 Models and Materials/Motion Atlas/Blender Python API Reference')
D=json.loads((O/'blender-api-rna.json').read_text(encoding='utf-8'));ALL=D['types']
S=json.loads((T/'Records/source-acquisition.json').read_text(encoding='utf-8'))
COMMIT=S['commit'];NOW=datetime.datetime.now(datetime.timezone.utc).isoformat()
assert COMMIT.startswith(D['build_hash'])
for d in ['Types','Subjects','Records','Licenses','Recipe']:(T/d).mkdir(parents=True,exist_ok=True)
selected={k:v for k,v in ALL.items() if v['own_properties'] or v['own_functions']}
assert len(selected)==1467
def save(path,obj):path.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def link(name):
    if name in selected:return '['+name+']('+quote(name+'.md')+')'
    return '['+name+'](https://docs.blender.org/api/4.4/bpy.types.'+quote(name)+'.html) (not archived as a standalone type)'
def val(v):return json.dumps(v,ensure_ascii=False)
def esc(s):return str(s).replace('|','\\|').replace('\n','<br>')

# Link only source declarations whose exact literal RNA identifier was found.
source_map=collections.defaultdict(list)
for r in S['records']:
    if not r['path'].startswith('source/blender/makesrna/') or not r['path'].endswith(('.cc','.c')):continue
    raw=(T/r['local']).read_text(encoding='utf-8')
    for m in re.finditer(r'RNA_def_struct\s*\(\s*[^,]+,\s*"([^"]+)"',raw):
        ident=m.group(1)
        source_map[ident].append({'path':r['path'],'line':raw.count('\n',0,m.start())+1,'sha256':r['sha256'],'spdx':r['spdx']})
save(T/'Records/type-source-declarations.json',source_map)

lograw=(O/'blender-api-introspection.log').read_bytes()
log=lograw.decode('utf-16' if lograw.startswith((b'\xff\xfe',b'\xfe\xff')) else 'utf-8-sig',errors='replace')
warnings=sorted(set(l for l in log.splitlines() if 'WARN (bpy.rna)' in l))
warn_fields=set()
for w in warnings:
    m=re.search(r"matches no enum in '[^']+', '([^']+)', '([^']+)'",w)
    if m:warn_fields.add(m.groups())
save(T/'Records/introspection-warnings.json',{'count_unique':len(warnings),'lines':warnings,'interpretation':'Unmapped enum defaults/subtypes are preserved as raw returns and flagged; do not infer a valid enum from an empty value. Static enum lists do not include all context-dependent values.'})
(T/'Records/introspection.log').write_text(log,encoding='utf-8')
shutil.copyfile(O/'blender-api-rna.json',T/'Records/rna-snapshot.json')

def category(name):
    tests=[
     ('Animation and Rigging',r'^(Action|Anim|FCurve|Keyframe|Keying|Driver|Nla|Pose|Bone|Armature|Dopesheet|Timeline|MotionPath|Itasc|IK|SplineIK|Kinematic|ChildOf|Copy.*Constraint|.*Constraint$)'),
     ('Geometry Nodes',r'^(GeometryNode|GeometryNodeTree)'),
     ('Shader Nodes',r'^(ShaderNode|ShaderNodeTree)'),
     ('Compositor and Texture Nodes',r'^(CompositorNode|TextureNode)'),
     ('Node Infrastructure',r'^(Node|.*NodeSocket|.*NodeLink|.*NodeTree)'),
     ('Mesh and Geometry Data',r'^(Mesh|Curve|Curves|Spline|Point|Lattice|Vertex|Attribute|Corner|Polygon|Edge|Bezier|Surface|Meta|GreasePencil|GPencil)'),
     ('Modifiers',r'.*Modifier$|^Modifiers'),
     ('Physics and Simulation',r'^(Particle|Fluid|Smoke|Cloth|Collision|RigidBody|SoftBody|Field|DynamicPaint|PointCache|Effector|Boid|SPH|Simulation)'),
     ('Materials Images and Textures',r'^(Material|Texture|Image|Color|Ramp|Brush|Paint|Palette|Tex|UDIM)'),
     ('Rendering Camera and Lighting',r'^(Render|Camera|Light|World|Cycles|EEVEE|Freestyle|LineStyle|ViewLayer|LayerCollection|AOV|Cryptomatte|Bake)'),
     ('Scene Objects and Data Management',r'^(Scene|Object|Collection|BlendData|ID|Library|Asset|DependencyGraph|Depsgraph|UnitSettings|TransformOrientation)'),
     ('Video Audio and Tracking',r'^(Sequence|Strip|Movie|Sound|Speaker|Tracking|Mask|Text|VSE|CacheFile)'),
     ('Interface Editors and Input',r'^(UI|Panel|Menu|Header|Operator|Window|Screen|Area|Space|Region|Gizmo|Event|KeyMap|KeyConfig|WorkSpace|wm|File|Console|Outliner|View3D|Tool|Preferences|UserPreferences)'),
    ]
    for title,pat in tests:
        if re.search(pat,name):return title
    return 'RNA Collections and Supporting Types'
groups=collections.defaultdict(list)
for name in selected:groups[category(name)].append(name)

incoming=collections.defaultdict(list)
for name,t in selected.items():
    for p in t['own_properties']:
        fixed=p.get('fixed_type')
        if isinstance(fixed,str):incoming[fixed].append((name,p['identifier'],'property'))
        srna=p.get('srna')
        if isinstance(srna,str):incoming[srna].append((name,p['identifier'],'property container/interface'))
    for f in t['own_functions']:
        for p in f['parameters']:
            fixed=p.get('fixed_type')
            if isinstance(fixed,str):incoming[fixed].append((name,f['identifier'],'function'))

def owner_of(name,member,kind):
    while name in ALL:
        t=ALL[name]
        if any(x['identifier']==member for x in t['own_'+kind]):return name
        name=t['base']
    return None

def describe_property(p,parameter=False):
    name=p['identifier'];lines=[]
    lines.append(p.get('description') or '_No description is exposed for this field in this RNA snapshot._')
    lines.append('')
    meta=[]
    for k in ['type','subtype','unit','is_readonly','is_required','is_never_none','is_optional','is_output','is_enum_flag','is_animatable','is_array','array_length','array_dimensions','hard_min','hard_max','soft_min','soft_max','step','precision','default','default_flag','default_array']:
        if k not in p:continue
        # Preserve all raw metadata, including large arrays and sentinel ranges.
        note=' **Unmapped RNA value warning; do not treat this as a validated enum.**' if (name,k) in warn_fields and p[k]=='' else ''
        meta.append('- `'+k+'`: `'+val(p[k]).replace('`','\\`')+'`'+note)
    lines+=meta
    fixed=p.get('fixed_type')
    if isinstance(fixed,str):lines.append('- Referenced RNA type: '+link(fixed))
    elif isinstance(fixed,dict):lines.append('- Referenced RNA type unavailable: `'+val(fixed)+'`')
    srna=p.get('srna')
    if isinstance(srna,str):lines.append('- Property collection/interface RNA (`srna`): '+link(srna))
    if p.get('enum_items_static'):
        lines+=['','Static enum items exposed in this process:','','| Identifier | Label | Description | Numeric value |','|---|---|---|---|']
        for e in p['enum_items_static']:lines.append('| `'+esc(e['identifier'])+'` | '+esc(e['name'])+' | '+esc(e['description'])+' | '+str(e['value'])+' |')
    if 'enum_scope' in p:lines+=['',p['enum_scope']]
    if 'enum_items_unavailable' in p:lines+=['','Enum access unavailable: '+p['enum_items_unavailable']]
    return '\n'.join(lines)

records=[]
for name,t in sorted(selected.items()):
    cat=category(name);url='https://docs.blender.org/api/4.4/bpy.types.'+name+'.html'
    text=['---','title: '+json.dumps('bpy.types.'+name),'tags: [blender-api, official-reference, imported-unreviewed]',
          'source_version: "4.4.3"','source_commit: "'+COMMIT+'"','source_url: "'+url+'"',
          'evidence: "installed-rna-metadata-extracted-unreviewed"','license: "GPL-3.0-or-later"','tested_implementation: false','---','',
          '# bpy.types.'+name,'',
          '[Archive index](../INDEX.md) · [Subject route](../Subjects/'+quote(cat+'.md')+') · [License and attribution](../LICENSE-AND-PROVENANCE.md)','',
          '**Version:** Blender 4.4.3, build `'+D['build_hash']+'`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.','',
          '**Official class route:** ['+name+']('+url+'). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.','',
          '## Type identity','',
          '- RNA identifier: `'+t['identifier']+'`','- Python name exposed in `bpy.types`: `'+t['python_name']+'`','- RNA display name: '+t['name'],'',
          t['description'] or '_This type has no class-level description in the extracted RNA metadata; member documentation below is preserved._']
    if t['class_doc'] and t['class_doc'].strip()!=(t['description'] or '').strip():text+=['','Class docstring:','','```text',t['class_doc'],'```']
    text+=['','## Structural relationships','']
    text.append('RNA base: '+link(t['base'])+'.' if t['base'] else 'RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.')
    if t['nested']:text.append('Nested owner: '+link(t['nested'])+'.')
    children=[k for k,v in selected.items() if v['base']==name]
    if children:text+=['','Archived immediate RNA subclasses: '+', '.join(link(k) for k in children)+'.']
    if source_map.get(name):
        text+=['','Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):','']
        for m in source_map[name]:
            path=m['path'];line=m['line']
            text.append('- ['+path+':'+str(line)+'](https://github.com/blender/blender/blob/'+COMMIT+'/'+path+'#L'+str(line)+') · [preserved source](../Sources/'+quote(path,safe='/')+').')
    else:text+=['','No exact literal `RNA_def_struct` declaration was located by the source mapper. The type is verified in the installed RNA snapshot; generated registrations and other source locations are not guessed. [Pinned complete upstream source tree](https://github.com/blender/blender/tree/'+COMMIT+').']
    text+=['','## Properties defined at this RNA level','','Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.']
    if not t['own_properties']:text.append('No additional properties are defined at this RNA level. See inherited members below.')
    for p in t['own_properties']:
        text+=['','### property '+p['identifier'],'',describe_property(p)]
    text+=['','## Functions defined at this RNA level','']
    if not t['own_functions']:text.append('No additional functions are defined at this RNA level. See inherited members below.')
    for f in t['own_functions']:
        text+=['','### function '+f['identifier'],'',f.get('description') or '_No description exposed by RNA._','',
               'RNA flags: '+', '.join('`'+k+'='+val(f[k])+'`' for k in ['use_self','use_self_type','is_registered','is_registered_optional'])+'.','',
               'Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.']
        if not f['parameters']:text+=['','No parameters are exposed by RNA.']
        for p in f['parameters']:text+=['','#### parameter '+p['identifier'],'',describe_property(p,True)]
    text+=['','## Inherited member routes','']
    for kind,key in [('properties','inherited_property_names'),('functions','inherited_function_names')]:
        if not t[key]:text+=['No inherited '+kind+' are exposed in this snapshot.'];continue
        text+=['','Inherited '+kind+':','']
        byowner=collections.defaultdict(list)
        for member in t[key]:byowner[owner_of(t['base'],member,kind)].append(member)
        for owner,members in byowner.items():
            text.append('- '+(link(owner) if owner else 'Owner not resolved in this RNA extraction')+': '+', '.join('`'+m+'`' for m in members)+'.')
    refs=sorted(set(incoming.get(name,[])))
    if refs:
        text+=['','## Typed usage links','', 'These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.','']
        for source,member,kind in refs:text.append('- '+link(source)+' — '+kind+' `'+member+'`.')
    text+=['','## Evidence and use limits','',
           'Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).','',
           'Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.','',
           'The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).']
    output='\n'.join(text)+'\n';path=T/'Types'/f'{name}.md';path.write_text(output,encoding='utf-8')
    facts=len(t['own_properties'])+len(t['own_functions'])
    records.append({'identifier':name,'path':'Types/'+name+'.md','subject':cat,'source_snapshot_key':'types.'+name,
                    'source_record_sha256':hashlib.sha256(json.dumps(t,sort_keys=True,ensure_ascii=False).encode()).hexdigest(),
                    'output_sha256':sha(path),'output_bytes':path.stat().st_size,'own_properties':len(t['own_properties']),
                    'own_functions':len(t['own_functions']),'description_present':bool(t['description']),
                    'literal_source_declarations':source_map.get(name,[]),'evidence':'imported-unreviewed'})

intros=['---','title: "Blender Python API — subject routes"','tags: [index, blender-api]','---','','# Blender Python API — subject routes','','The following routes group real RNA type identifiers for retrieval. Group membership is a navigation aid, not an official Blender API taxonomy. Every page contains its own properties or functions. Empty inherited-only registered classes remain in the raw snapshot but do not receive standalone notes.','','[Archive index](../INDEX.md)','']
for cat,names in sorted(groups.items()):
    intro=['---','title: '+json.dumps('Blender API — '+cat),'tags: [index, blender-api]','---','','# '+cat,'',
           '[Archive index](../INDEX.md) · [All subject routes](INDEX.md)','',
           'Version 4.4.3. These links navigate extracted RNA documentation. This route does not certify the behavior of the listed APIs. Use the exact type page and its version/limitations before implementing.','',
           '| Type | Extracted class description | Own properties | Own functions |','|---|---|---|---|']
    for name in sorted(names):
        t=selected[name];desc=t['description'] or 'No class description exposed; documented members are available.'
        intro.append('| ['+name+'](../Types/'+quote(name+'.md')+') | '+esc(desc)+' | '+str(len(t['own_properties']))+' | '+str(len(t['own_functions']))+' |')
    (T/'Subjects'/f'{cat}.md').write_text('\n'.join(intro)+'\n',encoding='utf-8')
    intros.append('- ['+cat+']('+quote(cat+'.md')+') — '+str(len(names))+' types.')
(T/'Subjects/INDEX.md').write_text('\n'.join(intros)+'\n',encoding='utf-8')

excluded=[{'identifier':k,'reason':'No additional RNA properties or functions; retained in raw snapshot, not promoted to a standalone note.'} for k in sorted(set(ALL)-set(selected))]
save(T/'Records/excluded-types.json',excluded)
manifest={'generated_utc':NOW,'version':D['version'],'build_hash':D['build_hash'],'upstream_commit':COMMIT,
 'evidence':'imported-unreviewed RNA documentation; representative conversion reviews reported separately',
 'published_html_acquired':False,'live_blender_touched':False,'headless_factory_process_used':True,'operators_executed':False,
 'raw_snapshot_sha256':sha(T/'Records/rna-snapshot.json'),'raw_types':len(ALL),'type_notes':len(records),'excluded_inherited_only_types':len(excluded),
 'own_properties_documented':sum(r['own_properties'] for r in records),'own_functions_documented':sum(r['own_functions'] for r in records),
 'subject_routes':len(groups),'source_files':len(S['records']),'source_bytes':sum(r['bytes'] for r in S['records']),
 'type_note_bytes':sum(r['output_bytes'] for r in records),'source_license':'Individual preserved SPDX; RNA definitions and doc generator GPL-2.0-or-later; overall Blender README GPLv3',
 'conversion_license':'GPL-3.0-or-later','not_manual_license':True,'introspection_warning_count':len(warnings),'type_notes_manifest':records}
save(T/'Records/manifest.json',manifest)
save(O/'blender-api-manifest.json',manifest)
for name in ['blender-api-introspect.py','blender-api-acquire-source.py','blender-api-build.py']:
    shutil.copyfile(O/name,T/'Recipe'/name)
print(json.dumps({k:v for k,v in manifest.items() if k!='type_notes_manifest'},indent=2))
