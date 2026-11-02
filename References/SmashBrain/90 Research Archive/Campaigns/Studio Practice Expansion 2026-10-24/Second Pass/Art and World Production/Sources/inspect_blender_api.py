import bpy
import json
from pathlib import Path

# Read RNA metadata only. No objects, scene state, preferences or source files edited.
selected = {
    'BevelModifier': ['width', 'segments', 'affect', 'limit_method', 'harden_normals'],
    'WeightedNormalModifier': ['mode', 'weight', 'keep_sharp'],
    'TriangulateModifier': ['quad_method', 'ngon_method', 'keep_custom_normals'],
    'DecimateModifier': ['decimate_type', 'ratio', 'use_collapse_triangulate'],
    'SubsurfModifier': ['subdivision_type', 'levels', 'render_levels'],
    'RemeshModifier': ['mode', 'voxel_size', 'use_smooth_shade'],
}
result = {'blender_version': bpy.app.version_string, 'evidence': 'read-only RNA inspection; no modeling operation tested', 'types': {}}
for name, properties in selected.items():
    cls = getattr(bpy.types, name, None)
    details = {}
    if cls:
        for key in properties:
            prop = cls.bl_rna.properties.get(key)
            details[key] = None if prop is None else {
                'description': prop.description,
                'type': prop.type,
                'readonly': prop.is_readonly,
                'enum_values': [item.identifier for item in prop.enum_items] if prop.type == 'ENUM' else None,
            }
    result['types'][name] = details
Path(__file__).with_name('Blender_443_RNA_inspection.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
print('READ_ONLY_API_INSPECTION', bpy.app.version_string, len(result['types']))
