---
title: "bpy.types.Depsgraph"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.Depsgraph.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.Depsgraph

[Archive index](../INDEX.md) · [Subject route](../Subjects/Scene%20Objects%20and%20Data%20Management.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [Depsgraph](https://docs.blender.org/api/4.4/bpy.types.Depsgraph.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `Depsgraph`
- Python name exposed in `bpy.types`: `Depsgraph`
- RNA display name: Dependency Graph

_This type has no class-level description in the extracted RNA metadata; member documentation below is preserved._

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_depsgraph.cc:701](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_depsgraph.cc#L701) · [preserved source](../Sources/source/blender/makesrna/intern/rna_depsgraph.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property mode

Evaluation mode

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"VIEWPORT"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `VIEWPORT` | Viewport | Viewport non-rendered mode | 0 |
| `RENDER` | Render | Render | 1 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property scene

Original scene dependency graph is built for

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Scene](Scene.md)

### property view_layer

Original view layer dependency graph is built for

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [ViewLayer](ViewLayer.md)

### property scene_eval

Scene at its evaluated state

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Scene](Scene.md)

### property view_layer_eval

View layer at its evaluated state

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [ViewLayer](ViewLayer.md)

### property ids

All evaluated data-blocks

- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [ID](ID.md)

### property objects

Evaluated objects in the dependency graph

- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Object](Object.md)

### property object_instances

All object instances to display or render (Warning: Only use this as an iterator, never as a sequence, and do not keep any references to its items)

- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [DepsgraphObjectInstance](DepsgraphObjectInstance.md)

### property updates

Updates to data-blocks

- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [DepsgraphUpdate](DepsgraphUpdate.md)

## Functions defined at this RNA level


### function debug_relations_graphviz

debug_relations_graphviz

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter filepath

Optional output path for the graphviz debug file

- `type`: `"STRING"`
- `subtype`: `"FILE_PATH"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `""`

#### parameter dot_graph

Graph in dot format

- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `""`

### function debug_stats_gnuplot

debug_stats_gnuplot

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter filepath

Output path for the gnuplot debug file

- `type`: `"STRING"`
- `subtype`: `"FILE_PATH"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `""`

#### parameter output_filepath

File name where gnuplot script will save the result

- `type`: `"STRING"`
- `subtype`: `"FILE_PATH"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `""`

### function debug_tag_update

debug_tag_update

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

No parameters are exposed by RNA.

### function debug_stats

Report the number of elements in the Dependency Graph

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter result

_No description is exposed for this field in this RNA snapshot._

- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `""`

### function update

Re-evaluate any modified data-blocks, for example for animation or modifiers. This invalidates all references to evaluated data-blocks from this dependency graph.

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

No parameters are exposed by RNA.

### function id_eval_get

id_eval_get

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter id

Original ID to get evaluated complementary part for

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [ID](ID.md)

#### parameter id_eval

Evaluated ID for the given original one

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [ID](ID.md)

### function id_type_updated

id_type_updated

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter id_type

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"ACTION"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `ACTION` | Action |  | 17217 |
| `ARMATURE` | Armature |  | 21057 |
| `BRUSH` | Brush |  | 21058 |
| `CACHEFILE` | Cache File |  | 17987 |
| `CAMERA` | Camera |  | 16707 |
| `COLLECTION` | Collection |  | 21063 |
| `CURVE` | Curve |  | 21827 |
| `CURVES` | Curves |  | 22083 |
| `FONT` | Font |  | 18006 |
| `GREASEPENCIL` | Grease Pencil |  | 17479 |
| `GREASEPENCIL_V3` | Grease Pencil v3 |  | 20551 |
| `IMAGE` | Image |  | 19785 |
| `KEY` | Key |  | 17739 |
| `LATTICE` | Lattice |  | 21580 |
| `LIBRARY` | Library |  | 18764 |
| `LIGHT` | Light |  | 16716 |
| `LIGHT_PROBE` | Light Probe |  | 20556 |
| `LINESTYLE` | Line Style |  | 21324 |
| `MASK` | Mask |  | 21325 |
| `MATERIAL` | Material |  | 16717 |
| `MESH` | Mesh |  | 17741 |
| `META` | Metaball |  | 16973 |
| `MOVIECLIP` | Movie Clip |  | 17229 |
| `NODETREE` | Node Tree |  | 21582 |
| `OBJECT` | Object |  | 16975 |
| `PAINTCURVE` | Paint Curve |  | 17232 |
| `PALETTE` | Palette |  | 19536 |
| `PARTICLE` | Particle |  | 16720 |
| `POINTCLOUD` | Point Cloud |  | 21584 |
| `SCENE` | Scene |  | 17235 |
| `SCREEN` | Screen |  | 21075 |
| `SOUND` | Sound |  | 20307 |
| `SPEAKER` | Speaker |  | 19283 |
| `TEXT` | Text |  | 22612 |
| `TEXTURE` | Texture |  | 17748 |
| `VOLUME` | Volume |  | 20310 |
| `WINDOWMANAGER` | Window Manager |  | 19799 |
| `WORKSPACE` | Workspace |  | 21335 |
| `WORLD` | World |  | 20311 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

#### parameter updated

True if any datablock with this type was added, updated or removed

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

## Inherited member routes

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [BlendDataMeshes](BlendDataMeshes.md) — function `new_from_object`.
- [Context](Context.md) — function `evaluated_depsgraph_get`.
- [ID](ID.md) — function `evaluated_get`.
- [Object](Object.md) — function `calc_matrix_camera`.
- [Object](Object.md) — function `camera_fit_coords`.
- [Object](Object.md) — function `closest_point_on_mesh`.
- [Object](Object.md) — function `crazyspace_eval`.
- [Object](Object.md) — function `ray_cast`.
- [Object](Object.md) — function `to_curve`.
- [Object](Object.md) — function `to_mesh`.
- [RenderEngine](RenderEngine.md) — function `bake`.
- [RenderEngine](RenderEngine.md) — function `draw`.
- [RenderEngine](RenderEngine.md) — function `render`.
- [RenderEngine](RenderEngine.md) — function `update`.
- [RenderEngine](RenderEngine.md) — function `view_draw`.
- [RenderEngine](RenderEngine.md) — function `view_update`.
- [Scene](Scene.md) — function `ray_cast`.
- [ShaderNodeTexPointDensity](ShaderNodeTexPointDensity.md) — function `cache_point_density`.
- [ShaderNodeTexPointDensity](ShaderNodeTexPointDensity.md) — function `calc_point_density`.
- [ShaderNodeTexPointDensity](ShaderNodeTexPointDensity.md) — function `calc_point_density_minmax`.
- [ViewLayer](ViewLayer.md) — property `depsgraph`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of Depsgraph](../../../Capability%20Library/Blender%20Members/Types/Depsgraph/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
