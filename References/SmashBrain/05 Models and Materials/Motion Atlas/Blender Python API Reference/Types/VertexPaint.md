---
title: "bpy.types.VertexPaint"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.VertexPaint.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.VertexPaint

[Archive index](../INDEX.md) · [Subject route](../Subjects/Mesh%20and%20Geometry%20Data.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [VertexPaint](https://docs.blender.org/api/4.4/bpy.types.VertexPaint.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `VertexPaint`
- Python name exposed in `bpy.types`: `VertexPaint`
- RNA display name: Vertex Paint

Properties of vertex and weight paint mode

## Structural relationships

RNA base: [Paint](Paint.md).

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_sculpt_paint.cc:1013](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_sculpt_paint.cc#L1013) · [preserved source](../Sources/source/blender/makesrna/intern/rna_sculpt_paint.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property use_group_restrict

Restrict painting to vertices in the group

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

### property radial_symmetry

Number of times to copy strokes across the surface

- `type`: `"INT"`
- `subtype`: `"XYZ"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `true`
- `array_length`: `3`
- `array_dimensions`: `[3, 0, 0]`
- `hard_min`: `1`
- `hard_max`: `64`
- `soft_min`: `1`
- `soft_max`: `32`
- `step`: `1`
- `default`: `1`
- `default_array`: `[1, 1, 1]`

## Functions defined at this RNA level

No additional functions are defined at this RNA level. See inherited members below.

## Inherited member routes


Inherited properties:

- [Paint](Paint.md): `brush`, `brush_asset_reference`, `cavity_curve`, `eraser_brush`, `eraser_brush_asset_reference`, `palette`, `show_brush`, `show_brush_on_surface`, `show_low_resolution`, `tile_offset`, `tile_x`, `tile_y`, `tile_z`, `use_cavity`, `use_sculpt_delay_updates`, `use_symmetry_feather`, `use_symmetry_x`, `use_symmetry_y`, `use_symmetry_z`.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [ToolSettings](ToolSettings.md) — property `vertex_paint`.
- [ToolSettings](ToolSettings.md) — property `weight_paint`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of VertexPaint](../../../Capability%20Library/Blender%20Members/Types/VertexPaint/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
