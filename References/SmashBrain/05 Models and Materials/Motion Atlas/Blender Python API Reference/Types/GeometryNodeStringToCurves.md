---
title: "bpy.types.GeometryNodeStringToCurves"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.GeometryNodeStringToCurves.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.GeometryNodeStringToCurves

[Archive index](../INDEX.md) · [Subject route](../Subjects/Geometry%20Nodes.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [GeometryNodeStringToCurves](https://docs.blender.org/api/4.4/bpy.types.GeometryNodeStringToCurves.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `GeometryNodeStringToCurves`
- Python name exposed in `bpy.types`: `GeometryNodeStringToCurves`
- RNA display name: String to Curves

Generate a paragraph of text with a specific font, using a curve instance to store each character

## Structural relationships

RNA base: [GeometryNode](https://docs.blender.org/api/4.4/bpy.types.GeometryNode.html) (not archived as a standalone type).

No exact literal `RNA_def_struct` declaration was located by the source mapper. The type is verified in the installed RNA snapshot; generated registrations and other source locations are not guessed. [Pinned complete upstream source tree](https://github.com/blender/blender/tree/802179c51ccc68b776e7a2fad23503b961577013).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property font

Font of the text. Falls back to the UI font by default.

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [VectorFont](VectorFont.md)

### property overflow

Handle the text behavior when it doesn't fit in the text boxes

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"OVERFLOW"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `OVERFLOW` | Overflow | Let the text use more space than the specified height | 0 |
| `SCALE_TO_FIT` | Scale To Fit | Scale the text size to fit inside the width and height | 1 |
| `TRUNCATE` | Truncate | Only output curves that fit within the width and height. Output the remainder to the "Remainder" output. | 2 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property align_x

Text horizontal alignment from the object or text box center

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"LEFT"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `LEFT` | Left | Align text to the left | 0 |
| `CENTER` | Center | Align text to the center | 1 |
| `RIGHT` | Right | Align text to the right | 2 |
| `JUSTIFY` | Justify | Align text to the left and the right | 3 |
| `FLUSH` | Flush | Align text to the left and the right, with equal character spacing | 4 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property align_y

Text vertical alignment from the object center

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"TOP_BASELINE"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `TOP` | Top | Align text to the top | 1 |
| `TOP_BASELINE` | Top Baseline | Align text to the top line's baseline | 0 |
| `MIDDLE` | Middle | Align text to the middle | 2 |
| `BOTTOM_BASELINE` | Bottom Baseline | Align text to the bottom line's baseline | 3 |
| `BOTTOM` | Bottom | Align text to the bottom | 4 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property pivot_mode

Pivot point position relative to character

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"BOTTOM_LEFT"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `MIDPOINT` | Midpoint | Midpoint | 0 |
| `TOP_LEFT` | Top Left | Top Left | 1 |
| `TOP_CENTER` | Top Center | Top Center | 2 |
| `TOP_RIGHT` | Top Right | Top Right | 3 |
| `BOTTOM_LEFT` | Bottom Left | Bottom Left | 4 |
| `BOTTOM_CENTER` | Bottom Center | Bottom Center | 5 |
| `BOTTOM_RIGHT` | Bottom Right | Bottom Right | 6 |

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

[Documented own members of GeometryNodeStringToCurves](../../../Capability%20Library/Blender%20Members/Types/GeometryNodeStringToCurves/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
