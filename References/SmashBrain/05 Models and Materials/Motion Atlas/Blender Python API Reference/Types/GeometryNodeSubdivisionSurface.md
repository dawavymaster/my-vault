---
title: "bpy.types.GeometryNodeSubdivisionSurface"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.GeometryNodeSubdivisionSurface.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.GeometryNodeSubdivisionSurface

[Archive index](../INDEX.md) · [Subject route](../Subjects/Geometry%20Nodes.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [GeometryNodeSubdivisionSurface](https://docs.blender.org/api/4.4/bpy.types.GeometryNodeSubdivisionSurface.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `GeometryNodeSubdivisionSurface`
- Python name exposed in `bpy.types`: `GeometryNodeSubdivisionSurface`
- RNA display name: Subdivision Surface

Divide mesh faces to form a smooth surface, using the Catmull-Clark subdivision method

## Structural relationships

RNA base: [GeometryNode](https://docs.blender.org/api/4.4/bpy.types.GeometryNode.html) (not archived as a standalone type).

No exact literal `RNA_def_struct` declaration was located by the source mapper. The type is verified in the installed RNA snapshot; generated registrations and other source locations are not guessed. [Pinned complete upstream source tree](https://github.com/blender/blender/tree/802179c51ccc68b776e7a2fad23503b961577013).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property uv_smooth

Controls how smoothing is applied to UVs

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"PRESERVE_BOUNDARIES"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `NONE` | None | UVs are not smoothed, boundaries are kept sharp | 0 |
| `PRESERVE_CORNERS` | Keep Corners | UVs are smoothed, corners on discontinuous boundary are kept sharp | 1 |
| `PRESERVE_CORNERS_AND_JUNCTIONS` | Keep Corners, Junctions | UVs are smoothed, corners on discontinuous boundary and junctions of 3 or more regions are kept sharp | 2 |
| `PRESERVE_CORNERS_JUNCTIONS_AND_CONCAVE` | Keep Corners, Junctions, Concave | UVs are smoothed, corners on discontinuous boundary, junctions of 3 or more regions and darts and concave corners are kept sharp | 3 |
| `PRESERVE_BOUNDARIES` | Keep Boundaries | UVs are smoothed, boundaries are kept sharp | 4 |
| `SMOOTH_ALL` | All | UVs and boundaries are smoothed | 5 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property boundary_smooth

Controls how open boundaries are smoothed

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"ALL"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `PRESERVE_CORNERS` | Keep Corners | Smooth boundaries, but corners are kept sharp | 1 |
| `ALL` | All | Smooth boundaries, including corners | 0 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

## Functions defined at this RNA level


### function input_template

Input socket template

RNA flags: `use_self=false`, `use_self_type=true`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter index

_No description is exposed for this field in this RNA snapshot._

- `type`: `"INT"`
- `subtype`: `"UNSIGNED"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0`
- `hard_max`: `2147483647`
- `soft_min`: `0`
- `soft_max`: `10000`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

#### parameter result

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [NodeInternalSocketTemplate](NodeInternalSocketTemplate.md)

### function output_template

Output socket template

RNA flags: `use_self=false`, `use_self_type=true`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter index

_No description is exposed for this field in this RNA snapshot._

- `type`: `"INT"`
- `subtype`: `"UNSIGNED"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0`
- `hard_max`: `2147483647`
- `soft_min`: `0`
- `soft_max`: `10000`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

#### parameter result

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [NodeInternalSocketTemplate](NodeInternalSocketTemplate.md)

## Inherited member routes


Inherited properties:

- [Node](Node.md): `bl_description`, `bl_height_default`, `bl_height_max`, `bl_height_min`, `bl_icon`, `bl_idname`, `bl_label`, `bl_static_type`, `bl_width_default`, `bl_width_max`, `bl_width_min`, `color`, `color_tag`, `dimensions`, `height`, `hide`, `inputs`, `internal_links`, `label`, `location`, `location_absolute`, `mute`, `name`, `outputs`, `parent`, `select`, `show_options`, `show_preview`, `show_texture`, `type`, `use_custom_color`, `warning_propagation`, `width`.

Inherited functions:

- [Node](Node.md): `copy`, `debug_zone_body_lazy_function_graph`, `debug_zone_lazy_function_graph`, `draw_buttons`, `draw_buttons_ext`, `draw_label`, `free`, `init`, `insert_link`, `is_registered_node_type`, `poll`, `poll_instance`, `socket_value_update`, `update`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of GeometryNodeSubdivisionSurface](../../../Capability%20Library/Blender%20Members/Types/GeometryNodeSubdivisionSurface/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
