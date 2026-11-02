---
title: "bpy.types.ColorRamp"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.ColorRamp.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.ColorRamp

[Archive index](../INDEX.md) · [Subject route](../Subjects/Materials%20Images%20and%20Textures.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [ColorRamp](https://docs.blender.org/api/4.4/bpy.types.ColorRamp.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `ColorRamp`
- Python name exposed in `bpy.types`: `ColorRamp`
- RNA display name: Color Ramp

Color ramp mapping a scalar value to a color

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_color.cc:1087](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_color.cc#L1087) · [preserved source](../Sources/source/blender/makesrna/intern/rna_color.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property elements

_No description is exposed for this field in this RNA snapshot._

- `type`: `"COLLECTION"`
- `subtype`: `"COLOR"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [ColorRampElement](ColorRampElement.md)
- Property collection/interface RNA (`srna`): [ColorRampElements](ColorRampElements.md)

### property interpolation

Set interpolation between color stops

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"LINEAR"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `EASE` | Ease |  | 1 |
| `CARDINAL` | Cardinal |  | 3 |
| `LINEAR` | Linear |  | 0 |
| `B_SPLINE` | B-Spline |  | 2 |
| `CONSTANT` | Constant |  | 4 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property hue_interpolation

Set color interpolation

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"NEAR"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `NEAR` | Near |  | 0 |
| `FAR` | Far |  | 1 |
| `CW` | Clockwise |  | 2 |
| `CCW` | Counter-Clockwise |  | 3 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property color_mode

Set color mode to use for interpolation

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"RGB"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `RGB` | RGB |  | 0 |
| `HSV` | HSV |  | 1 |
| `HSL` | HSL |  | 2 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

## Functions defined at this RNA level


### function evaluate

Evaluate Color Ramp

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter position

Evaluate Color Ramp at position

- `type`: `"FLOAT"`
- `subtype`: `"NONE"`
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
- `hard_min`: `0.0`
- `hard_max`: `1.0`
- `soft_min`: `0.0`
- `soft_max`: `1.0`
- `step`: `1.0`
- `precision`: `3`
- `default`: `1.0`
- `default_array`: `[]`

#### parameter color

Color at given position

- `type`: `"FLOAT"`
- `subtype`: `"COLOR"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `true`
- `array_length`: `4`
- `array_dimensions`: `[4, 0, 0]`
- `hard_min`: `-3.4028234663852886e+38`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `-3.4028234663852886e+38`
- `soft_max`: `3.4028234663852886e+38`
- `step`: `1.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[0.0, 0.0, 0.0, 0.0]`

## Inherited member routes

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [Brush](Brush.md) — property `gradient`.
- [ColorMapping](ColorMapping.md) — property `color_ramp`.
- [CompositorNodeValToRGB](CompositorNodeValToRGB.md) — property `color_ramp`.
- [DynamicPaintBrushSettings](DynamicPaintBrushSettings.md) — property `paint_ramp`.
- [DynamicPaintBrushSettings](DynamicPaintBrushSettings.md) — property `velocity_ramp`.
- [FluidDomainSettings](FluidDomainSettings.md) — property `color_ramp`.
- [GreasePencilTintModifier](GreasePencilTintModifier.md) — property `color_ramp`.
- [LineStyleColorModifier_AlongStroke](LineStyleColorModifier_AlongStroke.md) — property `color_ramp`.
- [LineStyleColorModifier_CreaseAngle](LineStyleColorModifier_CreaseAngle.md) — property `color_ramp`.
- [LineStyleColorModifier_Curvature_3D](LineStyleColorModifier_Curvature_3D.md) — property `color_ramp`.
- [LineStyleColorModifier_DistanceFromCamera](LineStyleColorModifier_DistanceFromCamera.md) — property `color_ramp`.
- [LineStyleColorModifier_DistanceFromObject](LineStyleColorModifier_DistanceFromObject.md) — property `color_ramp`.
- [LineStyleColorModifier_Material](LineStyleColorModifier_Material.md) — property `color_ramp`.
- [LineStyleColorModifier_Noise](LineStyleColorModifier_Noise.md) — property `color_ramp`.
- [LineStyleColorModifier_Tangent](LineStyleColorModifier_Tangent.md) — property `color_ramp`.
- [PreferencesView](PreferencesView.md) — property `weight_color_range`.
- [ShaderNodeValToRGB](ShaderNodeValToRGB.md) — property `color_ramp`.
- [Texture](Texture.md) — property `color_ramp`.
- [TextureNodeValToRGB](TextureNodeValToRGB.md) — property `color_ramp`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of ColorRamp](../../../Capability%20Library/Blender%20Members/Types/ColorRamp/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
