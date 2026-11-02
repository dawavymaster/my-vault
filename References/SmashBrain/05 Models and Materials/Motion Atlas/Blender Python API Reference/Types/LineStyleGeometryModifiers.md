---
title: "bpy.types.LineStyleGeometryModifiers"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.LineStyleGeometryModifiers.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.LineStyleGeometryModifiers

[Archive index](../INDEX.md) · [Subject route](../Subjects/Rendering%20Camera%20and%20Lighting.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [LineStyleGeometryModifiers](https://docs.blender.org/api/4.4/bpy.types.LineStyleGeometryModifiers.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `LineStyleGeometryModifiers`
- Python name exposed in `bpy.types`: `LineStyleGeometryModifiers`
- RNA display name: Geometry Modifiers

Geometry modifiers for changing line geometries

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_linestyle.cc:1730](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_linestyle.cc#L1730) · [preserved source](../Sources/source/blender/makesrna/intern/rna_linestyle.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.
No additional properties are defined at this RNA level. See inherited members below.

## Functions defined at this RNA level


### function new

Add a geometry modifier to line style

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter name

New name for the geometry modifier (not unique)

- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"GeometryModifier"`

#### parameter type

Geometry modifier type to add

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"2D_OFFSET"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `2D_OFFSET` | 2D Offset |  | 17 |
| `2D_TRANSFORM` | 2D Transform |  | 18 |
| `BACKBONE_STRETCHER` | Backbone Stretcher |  | 11 |
| `BEZIER_CURVE` | Bézier Curve |  | 6 |
| `BLUEPRINT` | Blueprint |  | 16 |
| `GUIDING_LINES` | Guiding Lines |  | 15 |
| `PERLIN_NOISE_1D` | Perlin Noise 1D |  | 9 |
| `PERLIN_NOISE_2D` | Perlin Noise 2D |  | 10 |
| `POLYGONIZATION` | Polygonization |  | 14 |
| `SAMPLING` | Sampling |  | 5 |
| `SIMPLIFICATION` | Simplification |  | 22 |
| `SINUS_DISPLACEMENT` | Sinus Displacement |  | 7 |
| `SPATIAL_NOISE` | Spatial Noise |  | 8 |
| `TIP_REMOVER` | Tip Remover |  | 12 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

#### parameter modifier

Newly added geometry modifier

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [LineStyleGeometryModifier](LineStyleGeometryModifier.md)

### function remove

Remove a geometry modifier from line style

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter modifier

Geometry modifier to remove

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [LineStyleGeometryModifier](LineStyleGeometryModifier.md)

## Inherited member routes

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [FreestyleLineStyle](FreestyleLineStyle.md) — property container/interface `geometry_modifiers`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of LineStyleGeometryModifiers](../../../Capability%20Library/Blender%20Members/Types/LineStyleGeometryModifiers/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
