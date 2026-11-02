# SPDX-License-Identifier: GPL-3.0-or-later
# Read-only RNA introspection in a separate Blender factory-startup process.
import bpy, json, datetime, math
from pathlib import Path
OUT=Path('C:/Users/hayks/OneDrive/Documents/ChatGPT/Roblox Studio/outputs/SmashBrainMotionAtlas/blender-api-rna.json')
errors=[]
def value(obj,key):
    try:
        v=getattr(obj,key)
        if v is None or isinstance(v,(str,bool,int)):return v
        if isinstance(v,float):return v if math.isfinite(v) else repr(v)
        if isinstance(v,set):return sorted(v)
        if hasattr(v,'identifier'):return v.identifier
        return list(v)
    except Exception as ex:
        return {'unavailable':type(ex).__name__+': '+str(ex)}
def prop(p):
    keys=['identifier','name','description','type','subtype','is_readonly','is_required','is_never_none','is_optional','is_output','is_enum_flag','is_animatable','is_array','array_length','array_dimensions','unit','hard_min','hard_max','soft_min','soft_max','step','precision','default_array','fixed_type','srna']
    d={k:value(p,k) for k in keys if hasattr(p,k)}
    if p.type=='ENUM' and p.is_enum_flag:d['default_flag']=value(p,'default_flag')
    elif hasattr(p,'default'):d['default']=value(p,'default')
    if p.type=='ENUM':
        try:d['enum_items_static']=[{'identifier':e.identifier,'name':e.name,'description':e.description,'value':e.value} for e in p.enum_items_static]
        except Exception as ex:d['enum_items_unavailable']=str(ex)
        d['enum_scope']='Static items exposed by RNA; dynamic context-dependent items may be absent.'
    return d
def fun(f):
    return {'identifier':f.identifier,'description':f.description,'use_self':f.use_self,'use_self_type':f.use_self_type,
            'is_registered':f.is_registered,'is_registered_optional':f.is_registered_optional,
            'parameters':[prop(p) for p in f.parameters]}
types={}
for name in dir(bpy.types):
    try:
        cls=getattr(bpy.types,name);rna=getattr(cls,'bl_rna',None)
        if rna is None or rna.identifier in types:continue
        base=rna.base
        bp={p.identifier for p in base.properties} if base else set()
        bf={f.identifier for f in base.functions} if base else set()
        ownp=[prop(p) for p in rna.properties if p.identifier not in bp and p.identifier!='rna_type']
        ownf=[fun(f) for f in rna.functions if f.identifier not in bf]
        types[rna.identifier]={'identifier':rna.identifier,'python_name':name,'name':rna.name,'description':rna.description,
            'base':base.identifier if base else None,'nested':rna.nested.identifier if rna.nested else None,
            'own_properties':ownp,'own_functions':ownf,
            'inherited_property_names':sorted(bp-{'rna_type'}),'inherited_function_names':sorted(bf),
            'class_doc':getattr(cls,'__doc__',None)}
    except Exception as ex:errors.append({'name':name,'error':type(ex).__name__+': '+str(ex)})
result={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'version':bpy.app.version_string,'version_tuple':list(bpy.app.version),
        'build_hash':bpy.app.build_hash.decode(),'build_branch':bpy.app.build_branch.decode(),'build_commit_date':bpy.app.build_commit_date.decode(),
        'background':bpy.app.background,'source':'Read-only bpy.types RNA metadata; no operators, scene edits or file saves invoked',
        'evidence':'metadata-extracted-unreviewed','types':types,'errors':errors}
OUT.write_text(json.dumps(result,indent=2,ensure_ascii=False,allow_nan=False)+'\n',encoding='utf-8')
print(json.dumps({'types':len(types),'errors':errors,'own_properties':sum(len(t['own_properties']) for t in types.values()),
                  'own_functions':sum(len(t['own_functions']) for t in types.values()),
                  'no_own_members':sum(not t['own_properties'] and not t['own_functions'] for t in types.values()),
                  'output':str(OUT)}))
