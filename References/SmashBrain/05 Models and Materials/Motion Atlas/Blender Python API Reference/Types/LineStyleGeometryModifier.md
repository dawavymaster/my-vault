---
title: "bpy.types.LineStyleGeometryModifier"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.LineStyleGeometryModifier.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.LineStyleGeometryModifier

[Archive index](../INDEX.md) · [Subject route](../Subjects/Modifiers.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [LineStyleGeometryModifier](https://docs.blender.org/api/4.4/bpy.types.LineStyleGeometryModifier.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `LineStyleGeometryModifier`
- Python name exposed in `bpy.types`: `LineStyleGeometryModifier`
- RNA display name: Line Style Geometry Modifier

Base type to define stroke geometry modifiers

## Structural relationships

RNA base: [LineStyleModifier](https://docs.blender.org/api/4.4/bpy.types.LineStyleModifier.html) (not archived as a standalone type).

Archived immediate RNA subclasses: [LineStyleGeometryModifier_2DOffset](LineStyleGeometryModifier_2DOffset.md), [LineStyleGeometryModifier_2DTransform](LineStyleGeometryModifier_2DTransform.md), [LineStyleGeometryModifier_BackboneStretcher](LineStyleGeometryModifier_BackboneStretcher.md), [LineStyleGeometryModifier_BezierCurve](LineStyleGeometryModifier_BezierCurve.md), [LineStyleGeometryModifier_Blueprint](LineStyleGeometryModifier_Blueprint.md), [LineStyleGeometryModifier_GuidingLines](LineStyleGeometryModifier_GuidingLines.md), [LineStyleGeometryModifier_PerlinNoise1D](LineStyleGeometryModifier_PerlinNoise1D.md), [LineStyleGeometryModifier_PerlinNoise2D](LineStyleGeometryModifier_PerlinNoise2D.md), [LineStyleGeometryModifier_Polygonalization](LineStyleGeometryModifier_Polygonalization.md), [LineStyleGeometryModifier_Sampling](LineStyleGeometryModifier_Sampling.md), [LineStyleGeometryModifier_Simplification](LineStyleGeometryModifier_Simplification.md), [LineStyleGeometryModifier_SinusDisplacement](LineStyleGeometryModifier_SinusDisplacement.md), [LineStyleGeometryModifier_SpatialNoise](LineStyleGeometryModifier_SpatialNoise.md), [LineStyleGeometryModifier_TipRemover](LineStyleGeometryModifier_TipRemover.md).

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_linestyle.cc:1259](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_linestyle.cc#L1259) · [preserved source](../Sources/source/blender/makesrna/intern/rna_linestyle.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property name

Name of the modifier

- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `""`

## Functions defined at this RNA level

No additional functions are defined at this RNA level. See inherited members below.

## Inherited member routes

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [FreestyleLineStyle](FreestyleLineStyle.md) — property `geometry_modifiers`.
- [LineStyleGeometryModifiers](LineStyleGeometryModifiers.md) — function `new`.
- [LineStyleGeometryModifiers](LineStyleGeometryModifiers.md) — function `remove`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of LineStyleGeometryModifier](../../../Capability%20Library/Blender%20Members/Types/LineStyleGeometryModifier/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
