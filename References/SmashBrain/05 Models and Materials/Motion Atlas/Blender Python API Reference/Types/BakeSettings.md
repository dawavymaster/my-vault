---
title: "bpy.types.BakeSettings"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.BakeSettings.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.BakeSettings

[Archive index](../INDEX.md) · [Subject route](../Subjects/Rendering%20Camera%20and%20Lighting.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [BakeSettings](https://docs.blender.org/api/4.4/bpy.types.BakeSettings.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `BakeSettings`
- Python name exposed in `bpy.types`: `BakeSettings`
- RNA display name: Bake Data

Bake data for a Scene data-block

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.
Nested owner: [RenderSettings](RenderSettings.md).

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_scene.cc:5828](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_scene.cc#L5828) · [preserved source](../Sources/source/blender/makesrna/intern/rna_scene.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property cage_object

Object to use as cage instead of calculating the cage from the active object with cage extrusion

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Object](Object.md)

### property filepath

Image filepath to use when saving externally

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

### property width

Horizontal dimension of the baking map

- `type`: `"INT"`
- `subtype`: `"PIXEL"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `4`
- `hard_max`: `10000`
- `soft_min`: `4`
- `soft_max`: `10000`
- `step`: `1`
- `default`: `512`
- `default_array`: `[]`

### property height

Vertical dimension of the baking map

- `type`: `"INT"`
- `subtype`: `"PIXEL"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `4`
- `hard_max`: `10000`
- `soft_min`: `4`
- `soft_max`: `10000`
- `step`: `1`
- `default`: `512`
- `default_array`: `[]`

### property margin

Extends the baked result as a post process filter

- `type`: `"INT"`
- `subtype`: `"PIXEL"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0`
- `hard_max`: `32767`
- `soft_min`: `0`
- `soft_max`: `64`
- `step`: `1`
- `default`: `16`
- `default_array`: `[]`

### property margin_type

Algorithm to extend the baked result

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"ADJACENT_FACES"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `ADJACENT_FACES` | Adjacent Faces | Use pixels from adjacent faces across UV seams | 0 |
| `EXTEND` | Extend | Extend border pixels outwards | 1 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property max_ray_distance

The maximum ray distance for matching points between the active and selected objects. If zero, there is no limit.

- `type`: `"FLOAT"`
- `subtype`: `"DISTANCE"`
- `unit`: `"LENGTH"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0.0`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `0.0`
- `soft_max`: `1.0`
- `step`: `1.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

### property cage_extrusion

Inflate the active object by the specified distance for baking. This helps matching to points nearer to the outside of the selected object meshes.

- `type`: `"FLOAT"`
- `subtype`: `"DISTANCE"`
- `unit`: `"LENGTH"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0.0`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `0.0`
- `soft_max`: `1.0`
- `step`: `1.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

### property normal_space

Choose normal space for baking

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"OBJECT"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `OBJECT` | Object | Bake the normals in object space | 2 |
| `TANGENT` | Tangent | Bake the normals in tangent space | 3 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property normal_r

Axis to bake in red channel

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"POS_X"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `POS_X` | +X |  | 0 |
| `POS_Y` | +Y |  | 1 |
| `POS_Z` | +Z |  | 2 |
| `NEG_X` | -X |  | 3 |
| `NEG_Y` | -Y |  | 4 |
| `NEG_Z` | -Z |  | 5 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property normal_g

Axis to bake in green channel

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"POS_X"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `POS_X` | +X |  | 0 |
| `POS_Y` | +Y |  | 1 |
| `POS_Z` | +Z |  | 2 |
| `NEG_X` | -X |  | 3 |
| `NEG_Y` | -Y |  | 4 |
| `NEG_Z` | -Z |  | 5 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property normal_b

Axis to bake in blue channel

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"POS_X"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `POS_X` | +X |  | 0 |
| `POS_Y` | +Y |  | 1 |
| `POS_Z` | +Z |  | 2 |
| `NEG_X` | -X |  | 3 |
| `NEG_Y` | -Y |  | 4 |
| `NEG_Z` | -Z |  | 5 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property image_settings

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [ImageFormatSettings](ImageFormatSettings.md)

### property target

Where to output the baked map

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"IMAGE_TEXTURES"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `IMAGE_TEXTURES` | Image Textures | Bake to image data-blocks associated with active image texture nodes in materials | 0 |
| `VERTEX_COLORS` | Active Color Attribute | Bake to the active color attribute on meshes | 1 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property save_mode

Where to save baked image textures

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"INTERNAL"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `INTERNAL` | Internal | Save the baking map in an internal image data-block | 0 |
| `EXTERNAL` | External | Save the baking map in an external file | 1 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property view_from

Source of reflection ray directions

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"ABOVE_SURFACE"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `ABOVE_SURFACE` | Above Surface | Cast rays from above the surface | 0 |
| `ACTIVE_CAMERA` | Active Camera | Use the active camera's position to cast rays | 1 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property use_selected_to_active

Bake shading on the surface of selected objects to the active object

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property use_clear

Clear Images before baking (internal only)

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `true`
- `default_array`: `[]`

### property use_split_materials

Split external images per material (external only)

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property use_automatic_name

Automatically name the output file with the pass type (external only)

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property use_cage

Cast rays to active object from a cage

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property use_pass_emit

Add emission contribution

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `true`
- `default_array`: `[]`

### property use_pass_direct

Add direct lighting contribution

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `true`
- `default_array`: `[]`

### property use_pass_indirect

Add indirect lighting contribution

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `true`
- `default_array`: `[]`

### property use_pass_color

Color the pass

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `true`
- `default_array`: `[]`

### property use_pass_diffuse

Add diffuse contribution

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `true`
- `default_array`: `[]`

### property use_pass_glossy

Add glossy contribution

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `true`
- `default_array`: `[]`

### property use_pass_transmission

Add transmission contribution

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `true`
- `default_array`: `[]`

### property pass_filter

Passes to include in the active baking pass

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `true`
- `is_animatable`: `false`
- `default_flag`: `[]`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `NONE` | None |  | 0 |
| `EMIT` | Emit |  | 2 |
| `DIRECT` | Direct |  | 64 |
| `INDIRECT` | Indirect |  | 128 |
| `COLOR` | Color |  | 256 |
| `DIFFUSE` | Diffuse |  | 4 |
| `GLOSSY` | Glossy |  | 8 |
| `TRANSMISSION` | Transmission |  | 16 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

## Functions defined at this RNA level

No additional functions are defined at this RNA level. See inherited members below.

## Inherited member routes

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [RenderSettings](RenderSettings.md) — property `bake`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of BakeSettings](../../../Capability%20Library/Blender%20Members/Types/BakeSettings/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
