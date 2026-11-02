---
title: "bpy.types.TextureNodeMath"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.TextureNodeMath.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.TextureNodeMath

[Archive index](../INDEX.md) · [Subject route](../Subjects/Compositor%20and%20Texture%20Nodes.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [TextureNodeMath](https://docs.blender.org/api/4.4/bpy.types.TextureNodeMath.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `TextureNodeMath`
- Python name exposed in `bpy.types`: `TextureNodeMath`
- RNA display name: Math

_This type has no class-level description in the extracted RNA metadata; member documentation below is preserved._

## Structural relationships

RNA base: [TextureNode](https://docs.blender.org/api/4.4/bpy.types.TextureNode.html) (not archived as a standalone type).

No exact literal `RNA_def_struct` declaration was located by the source mapper. The type is verified in the installed RNA snapshot; generated registrations and other source locations are not guessed. [Pinned complete upstream source tree](https://github.com/blender/blender/tree/802179c51ccc68b776e7a2fad23503b961577013).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property operation

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"ADD"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `ADD` | Add | A + B | 0 |
| `SUBTRACT` | Subtract | A - B | 1 |
| `MULTIPLY` | Multiply | A * B | 2 |
| `DIVIDE` | Divide | A / B | 3 |
| `MULTIPLY_ADD` | Multiply Add | A * B + C | 36 |
| `POWER` | Power | A power B | 10 |
| `LOGARITHM` | Logarithm | Logarithm A base B | 11 |
| `SQRT` | Square Root | Square root of A | 23 |
| `INVERSE_SQRT` | Inverse Square Root | 1 / Square root of A | 24 |
| `ABSOLUTE` | Absolute | Magnitude of A | 18 |
| `EXPONENT` | Exponent | exp(A) | 26 |
| `MINIMUM` | Minimum | The minimum from A and B | 12 |
| `MAXIMUM` | Maximum | The maximum from A and B | 13 |
| `LESS_THAN` | Less Than | 1 if A < B else 0 | 15 |
| `GREATER_THAN` | Greater Than | 1 if A > B else 0 | 16 |
| `SIGN` | Sign | Returns the sign of A | 25 |
| `COMPARE` | Compare | 1 if (A == B) within tolerance C else 0 | 35 |
| `SMOOTH_MIN` | Smooth Minimum | The minimum from A and B with smoothing C | 38 |
| `SMOOTH_MAX` | Smooth Maximum | The maximum from A and B with smoothing C | 39 |
| `ROUND` | Round | Round A to the nearest integer. Round upward if the fraction part is 0.5 | 14 |
| `FLOOR` | Floor | The largest integer smaller than or equal A | 20 |
| `CEIL` | Ceil | The smallest integer greater than or equal A | 21 |
| `TRUNC` | Truncate | The integer part of A, removing fractional digits | 32 |
| `FRACT` | Fraction | The fraction part of A | 22 |
| `MODULO` | Truncated Modulo | The remainder of truncated division using fmod(A,B) | 17 |
| `FLOORED_MODULO` | Floored Modulo | The remainder of floored division | 40 |
| `WRAP` | Wrap | Wrap value to range, wrap(A,B) | 34 |
| `SNAP` | Snap | Snap to increment, snap(A,B) | 33 |
| `PINGPONG` | Ping-Pong | Wraps a value and reverses every other cycle (A,B) | 37 |
| `SINE` | Sine | sin(A) | 4 |
| `COSINE` | Cosine | cos(A) | 5 |
| `TANGENT` | Tangent | tan(A) | 6 |
| `ARCSINE` | Arcsine | arcsin(A) | 7 |
| `ARCCOSINE` | Arccosine | arccos(A) | 8 |
| `ARCTANGENT` | Arctangent | arctan(A) | 9 |
| `ARCTAN2` | Arctan2 | The signed angle arctan(A / B) | 19 |
| `SINH` | Hyperbolic Sine | sinh(A) | 29 |
| `COSH` | Hyperbolic Cosine | cosh(A) | 30 |
| `TANH` | Hyperbolic Tangent | tanh(A) | 31 |
| `RADIANS` | To Radians | Convert from degrees to radians | 27 |
| `DEGREES` | To Degrees | Convert from radians to degrees | 28 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property use_clamp

Clamp result of the node to 0.0 to 1.0 range

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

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

[Documented own members of TextureNodeMath](../../../Capability%20Library/Blender%20Members/Types/TextureNodeMath/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
