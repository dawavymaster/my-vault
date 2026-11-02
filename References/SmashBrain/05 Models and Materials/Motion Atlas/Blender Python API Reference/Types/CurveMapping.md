---
title: "bpy.types.CurveMapping"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.CurveMapping.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.CurveMapping

[Archive index](../INDEX.md) · [Subject route](../Subjects/Mesh%20and%20Geometry%20Data.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [CurveMapping](https://docs.blender.org/api/4.4/bpy.types.CurveMapping.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `CurveMapping`
- Python name exposed in `bpy.types`: `CurveMapping`
- RNA display name: CurveMapping

Curve mapping to map color, vector and scalar values to other values using a user defined curve

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_color.cc:880](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_color.cc#L880) · [preserved source](../Sources/source/blender/makesrna/intern/rna_color.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property tone

Tone of the curve

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"STANDARD"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `STANDARD` | Standard | Combined curve is applied to each channel individually, which may result in a change of hue | 0 |
| `FILMLIKE` | Filmlike | Keeps the hue constant | 2 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property use_clip

Force the curve view to fit a defined boundary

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

### property clip_min_x

_No description is exposed for this field in this RNA snapshot._

- `type`: `"FLOAT"`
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
- `hard_min`: `-100.0`
- `hard_max`: `100.0`
- `soft_min`: `-100.0`
- `soft_max`: `100.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

### property clip_min_y

_No description is exposed for this field in this RNA snapshot._

- `type`: `"FLOAT"`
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
- `hard_min`: `-100.0`
- `hard_max`: `100.0`
- `soft_min`: `-100.0`
- `soft_max`: `100.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

### property clip_max_x

_No description is exposed for this field in this RNA snapshot._

- `type`: `"FLOAT"`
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
- `hard_min`: `-100.0`
- `hard_max`: `100.0`
- `soft_min`: `-100.0`
- `soft_max`: `100.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

### property clip_max_y

_No description is exposed for this field in this RNA snapshot._

- `type`: `"FLOAT"`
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
- `hard_min`: `-100.0`
- `hard_max`: `100.0`
- `soft_min`: `-100.0`
- `soft_max`: `100.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

### property extend

Extrapolate the curve or extend it horizontally

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"HORIZONTAL"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `HORIZONTAL` | Horizontal |  | 0 |
| `EXTRAPOLATED` | Extrapolated |  | 16 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property curves

_No description is exposed for this field in this RNA snapshot._

- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [CurveMap](CurveMap.md)

### property black_level

For RGB curves, the color that black is mapped to

- `type`: `"FLOAT"`
- `subtype`: `"COLOR"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `true`
- `array_length`: `3`
- `array_dimensions`: `[3, 0, 0]`
- `hard_min`: `-3.4028234663852886e+38`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `-1000.0`
- `soft_max`: `1000.0`
- `step`: `1.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[0.0, 0.0, 0.0]`

### property white_level

For RGB curves, the color that white is mapped to

- `type`: `"FLOAT"`
- `subtype`: `"COLOR"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `true`
- `array_length`: `3`
- `array_dimensions`: `[3, 0, 0]`
- `hard_min`: `-3.4028234663852886e+38`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `-1000.0`
- `soft_max`: `1000.0`
- `step`: `1.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[0.0, 0.0, 0.0]`

## Functions defined at this RNA level


### function update

Update curve mapping after making changes

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

No parameters are exposed by RNA.

### function reset_view

Reset the curve mapping grid to its clipping size

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

No parameters are exposed by RNA.

### function initialize

Initialize curve

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

No parameters are exposed by RNA.

### function evaluate

Evaluate curve at given location

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter curve

Curve to evaluate

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [CurveMap](CurveMap.md)

#### parameter position

Position to evaluate curve at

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
- `hard_min`: `-3.4028234663852886e+38`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `-3.4028234663852886e+38`
- `soft_max`: `3.4028234663852886e+38`
- `step`: `1.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

#### parameter value

Value of curve at given location

- `type`: `"FLOAT"`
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
- `hard_min`: `-3.4028234663852886e+38`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `-3.4028234663852886e+38`
- `soft_max`: `3.4028234663852886e+38`
- `step`: `1.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

## Inherited member routes

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [Brush](Brush.md) — property `automasking_cavity_curve`.
- [Brush](Brush.md) — property `curve`.
- [BrushCurvesSculptSettings](BrushCurvesSculptSettings.md) — property `curve_parameter_falloff`.
- [BrushGpencilSettings](BrushGpencilSettings.md) — property `curve_jitter`.
- [BrushGpencilSettings](BrushGpencilSettings.md) — property `curve_random_hue`.
- [BrushGpencilSettings](BrushGpencilSettings.md) — property `curve_random_pressure`.
- [BrushGpencilSettings](BrushGpencilSettings.md) — property `curve_random_saturation`.
- [BrushGpencilSettings](BrushGpencilSettings.md) — property `curve_random_strength`.
- [BrushGpencilSettings](BrushGpencilSettings.md) — property `curve_random_uv`.
- [BrushGpencilSettings](BrushGpencilSettings.md) — property `curve_random_value`.
- [BrushGpencilSettings](BrushGpencilSettings.md) — property `curve_sensitivity`.
- [BrushGpencilSettings](BrushGpencilSettings.md) — property `curve_strength`.
- [ColorManagedViewSettings](ColorManagedViewSettings.md) — property `curve_mapping`.
- [CompositorNodeCurveRGB](CompositorNodeCurveRGB.md) — property `mapping`.
- [CompositorNodeCurveVec](CompositorNodeCurveVec.md) — property `mapping`.
- [CompositorNodeHueCorrect](CompositorNodeHueCorrect.md) — property `mapping`.
- [CompositorNodeTime](CompositorNodeTime.md) — property `curve`.
- [CurvesModifier](CurvesModifier.md) — property `curve_mapping`.
- [EQCurveMappingData](EQCurveMappingData.md) — property `curve_mapping`.
- [GPencilInterpolateSettings](GPencilInterpolateSettings.md) — property `interpolation_curve`.
- [GPencilSculptSettings](GPencilSculptSettings.md) — property `multiframe_falloff_curve`.
- [GPencilSculptSettings](GPencilSculptSettings.md) — property `thickness_primitive_curve`.
- [GreasePencilColorModifier](GreasePencilColorModifier.md) — property `custom_curve`.
- [GreasePencilHookModifier](GreasePencilHookModifier.md) — property `custom_curve`.
- [GreasePencilNoiseModifier](GreasePencilNoiseModifier.md) — property `custom_curve`.
- [GreasePencilOpacityModifier](GreasePencilOpacityModifier.md) — property `custom_curve`.
- [GreasePencilSmoothModifier](GreasePencilSmoothModifier.md) — property `custom_curve`.
- [GreasePencilThickModifierData](GreasePencilThickModifierData.md) — property `custom_curve`.
- [GreasePencilTintModifier](GreasePencilTintModifier.md) — property `custom_curve`.
- [HookModifier](HookModifier.md) — property `falloff_curve`.
- [HueCorrectModifier](HueCorrectModifier.md) — property `curve_mapping`.
- [LineStyleAlphaModifier_AlongStroke](LineStyleAlphaModifier_AlongStroke.md) — property `curve`.
- [LineStyleAlphaModifier_CreaseAngle](LineStyleAlphaModifier_CreaseAngle.md) — property `curve`.
- [LineStyleAlphaModifier_Curvature_3D](LineStyleAlphaModifier_Curvature_3D.md) — property `curve`.
- [LineStyleAlphaModifier_DistanceFromCamera](LineStyleAlphaModifier_DistanceFromCamera.md) — property `curve`.
- [LineStyleAlphaModifier_DistanceFromObject](LineStyleAlphaModifier_DistanceFromObject.md) — property `curve`.
- [LineStyleAlphaModifier_Material](LineStyleAlphaModifier_Material.md) — property `curve`.
- [LineStyleAlphaModifier_Noise](LineStyleAlphaModifier_Noise.md) — property `curve`.
- [LineStyleAlphaModifier_Tangent](LineStyleAlphaModifier_Tangent.md) — property `curve`.
- [LineStyleThicknessModifier_AlongStroke](LineStyleThicknessModifier_AlongStroke.md) — property `curve`.
- [LineStyleThicknessModifier_CreaseAngle](LineStyleThicknessModifier_CreaseAngle.md) — property `curve`.
- [LineStyleThicknessModifier_Curvature_3D](LineStyleThicknessModifier_Curvature_3D.md) — property `curve`.
- [LineStyleThicknessModifier_DistanceFromCamera](LineStyleThicknessModifier_DistanceFromCamera.md) — property `curve`.
- [LineStyleThicknessModifier_DistanceFromObject](LineStyleThicknessModifier_DistanceFromObject.md) — property `curve`.
- [LineStyleThicknessModifier_Material](LineStyleThicknessModifier_Material.md) — property `curve`.
- [LineStyleThicknessModifier_Tangent](LineStyleThicknessModifier_Tangent.md) — property `curve`.
- [Paint](Paint.md) — property `cavity_curve`.
- [ParticleBrush](ParticleBrush.md) — property `curve`.
- [ParticleSettings](ParticleSettings.md) — property `clump_curve`.
- [ParticleSettings](ParticleSettings.md) — property `roughness_curve`.
- [ParticleSettings](ParticleSettings.md) — property `twist_curve`.
- [RenderSettings](RenderSettings.md) — property `motion_blur_shutter_curve`.
- [Sculpt](Sculpt.md) — property `automasking_cavity_curve`.
- [Sculpt](Sculpt.md) — property `automasking_cavity_curve_op`.
- [ShaderNodeFloatCurve](ShaderNodeFloatCurve.md) — property `mapping`.
- [ShaderNodeRGBCurve](ShaderNodeRGBCurve.md) — property `mapping`.
- [ShaderNodeVectorCurve](ShaderNodeVectorCurve.md) — property `mapping`.
- [TextureNodeCurveRGB](TextureNodeCurveRGB.md) — property `mapping`.
- [TextureNodeCurveTime](TextureNodeCurveTime.md) — property `curve`.
- [UvSculpt](UvSculpt.md) — property `strength_curve`.
- [VertexWeightEditModifier](VertexWeightEditModifier.md) — property `map_curve`.
- [VertexWeightProximityModifier](VertexWeightProximityModifier.md) — property `map_curve`.
- [WarpModifier](WarpModifier.md) — property `falloff_curve`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of CurveMapping](../../../Capability%20Library/Blender%20Members/Types/CurveMapping/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
