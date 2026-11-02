"""Read installed operator RNA metadata only. Never call an operator or poll it."""
from pathlib import Path
from datetime import datetime, timezone
import bpy, json, math, re, sys

OUT = Path('C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/05 Models and Materials/Capability Library/Blender Operators/Records')
OUT.mkdir(parents=True, exist_ok=True)
warnings = []

def plain(value):
    if value is None or isinstance(value, (str, bool, int)):
        return value
    if isinstance(value, float):
        return value if math.isfinite(value) else str(value)
    if isinstance(value, bytes):
        return value.decode('utf-8', 'replace')
    if isinstance(value, set):
        return sorted(plain(x) for x in value)
    try:
        return [plain(x) for x in value]
    except TypeError:
        return str(value)

def field(obj, key, where):
    try:
        return plain(getattr(obj, key))
    except AttributeError:
        return None
    except Exception as exc:
        warnings.append({'path': where, 'field': key, 'error': type(exc).__name__ + ': ' + str(exc)})
        return None

def prop_record(prop, op):
    where = op + '.' + prop.identifier
    out = {'identifier': prop.identifier, 'name': prop.name, 'description': prop.description, 'type': prop.type}
    for key in ['subtype','is_readonly','is_required','is_enum_flag','is_hidden','is_skip_save','is_output','is_registered','is_registered_optional','is_never_none','is_library_editable','is_animatable','is_overridable','is_array','array_length','array_dimensions','hard_min','hard_max','soft_min','soft_max','step','precision','unit','srna']:
        if key == 'srna':
            try:
                fixed = getattr(prop, key, None)
                out[key] = fixed.identifier if fixed else None
            except Exception as exc:
                warnings.append({'path': where, 'field': key, 'error': str(exc)})
        else:
            value = field(prop, key, where)
            if value is not None:
                out[key] = value
    if prop.type in {'POINTER','COLLECTION'}:
        try:
            out['fixed_type'] = prop.fixed_type.identifier if prop.fixed_type else None
        except Exception as exc:
            warnings.append({'path': where, 'field': 'fixed_type', 'error': str(exc)})
    elif prop.type == 'ENUM' and getattr(prop, 'is_enum_flag', False):
        out['default_flag'] = field(prop, 'default_flag', where)
    elif getattr(prop, 'is_array', False):
        out['default_array'] = field(prop, 'default_array', where)
    else:
        out['default'] = field(prop, 'default', where)
    if prop.type == 'ENUM':
        try:
            out['enum_items_static'] = [{'identifier': item.identifier, 'name': item.name, 'description': item.description, 'value': item.value} for item in prop.enum_items_static]
            ids = {item['identifier'] for item in out['enum_items_static'] if item['identifier']}
            selected = set(out.get('default_flag') or []) if out.get('is_enum_flag') else {out.get('default')}
            if not ids:
                out['default_validation'] = 'not-verifiable-from-empty-static-enum'
                warnings.append({'path': where, 'field': 'enum_default', 'error': 'No static enum values; context-dependent choices/default not established.'})
            elif not selected.issubset(ids):
                out['default_validation'] = 'not-in-static-enum'
                warnings.append({'path': where, 'field': 'enum_default', 'error': 'Extracted default does not match the preserved static enum; do not treat it as an executable argument.'})
            else:
                out['default_validation'] = 'matches-static-enum-identifiers'
        except Exception as exc:
            warnings.append({'path': where, 'field': 'enum_items_static', 'error': str(exc)})
    return out

snapshot = {'captured_utc': datetime.now(timezone.utc).isoformat(), 'blender_version': bpy.app.version_string, 'version_tuple': list(bpy.app.version), 'build_hash': plain(bpy.app.build_hash), 'background': bpy.app.background, 'method': 'Separate background --factory-startup --disable-autoexec process; dir(bpy.ops), dir(namespace), get_rna_type and RNA property reads only. No operator call or poll call.', 'operators': [], 'namespaces': [], 'failures': []}
if snapshot['blender_version'] != '4.4.3' or snapshot['build_hash'] != '802179c51ccc':
    raise RuntimeError('Installed Blender does not match required pinned version/build: ' + repr(snapshot))
for ns_name in sorted(x for x in dir(bpy.ops) if not x.startswith('_')):
    ns = getattr(bpy.ops, ns_name)
    names = sorted(x for x in dir(ns) if not x.startswith('_'))
    snapshot['namespaces'].append({'name': ns_name, 'listed_operations': len(names)})
    for name in names:
        callname = 'bpy.ops.' + ns_name + '.' + name
        try:
            op = getattr(ns, name)
            rna = op.get_rna_type()
            record = {'callname': callname, 'namespace': ns_name, 'operation': name, 'rna_identifier': rna.identifier, 'name': rna.name, 'description': rna.description, 'base': rna.base.identifier if rna.base else None, 'parameters': [prop_record(prop, callname) for prop in rna.properties if prop.identifier != 'rna_type']}
            snapshot['operators'].append(record)
        except Exception as exc:
            snapshot['failures'].append({'callname': callname, 'error': type(exc).__name__ + ': ' + str(exc)})

snapshot['warnings'] = warnings
snapshot['counts'] = {'namespaces': len(snapshot['namespaces']), 'operators': len(snapshot['operators']), 'parameters': sum(len(x['parameters']) for x in snapshot['operators']), 'blank_descriptions': sum(not x['description'].strip() for x in snapshot['operators']), 'failures': len(snapshot['failures']), 'warnings': len(warnings)}
(OUT/'operator-snapshot.json').write_text(json.dumps(snapshot, indent=2, ensure_ascii=False, allow_nan=False)+'\n', encoding='utf-8')
print('OPERATOR_INVENTORY ' + json.dumps(snapshot['counts']))
