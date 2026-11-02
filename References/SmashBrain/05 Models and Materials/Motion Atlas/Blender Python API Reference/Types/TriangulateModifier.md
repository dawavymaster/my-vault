---
title: "bpy.types.TriangulateModifier"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.TriangulateModifier.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.TriangulateModifier

[Archive index](../INDEX.md) · [Subject route](../Subjects/Modifiers.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [TriangulateModifier](https://docs.blender.org/api/4.4/bpy.types.TriangulateModifier.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `TriangulateModifier`
- Python name exposed in `bpy.types`: `TriangulateModifier`
- RNA display name: Triangulate Modifier

Triangulate Mesh

## Structural relationships

RNA base: [Modifier](Modifier.md).

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_modifier.cc:6722](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_modifier.cc#L6722) · [preserved source](../Sources/source/blender/makesrna/intern/rna_modifier.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property quad_method

Method for splitting the quads into triangles

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"SHORTEST_DIAGONAL"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `BEAUTY` | Beauty | Split the quads in nice triangles, slower method | 0 |
| `FIXED` | Fixed | Split the quads on the first and third vertices | 1 |
| `FIXED_ALTERNATE` | Fixed Alternate | Split the quads on the 2nd and 4th vertices | 2 |
| `SHORTEST_DIAGONAL` | Shortest Diagonal | Split the quads along their shortest diagonal | 3 |
| `LONGEST_DIAGONAL` | Longest Diagonal | Split the quads along their longest diagonal | 4 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property ngon_method

Method for splitting the n-gons into triangles

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"BEAUTY"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `BEAUTY` | Beauty | Arrange the new triangles evenly (slow) | 0 |
| `CLIP` | Clip | Split the polygons with an ear clipping algorithm | 1 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property min_vertices

Triangulate only polygons with vertex count greater than or equal to this number

- `type`: `"INT"`
- `subtype`: `"UNSIGNED"`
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
- `hard_min`: `4`
- `hard_max`: `2147483647`
- `soft_min`: `4`
- `soft_max`: `2147483647`
- `step`: `1`
- `default`: `4`
- `default_array`: `[]`

### property keep_custom_normals

Try to preserve custom normals.
Warning: Depending on chosen triangulation method, shading may not be fully preserved, "Fixed" method usually gives the best result here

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

No additional functions are defined at this RNA level. See inherited members below.

## Inherited member routes


Inherited properties:

- [Modifier](Modifier.md): `execution_time`, `is_active`, `is_override_data`, `name`, `persistent_uid`, `show_expanded`, `show_in_editmode`, `show_on_cage`, `show_render`, `show_viewport`, `type`, `use_apply_on_spline`, `use_pin_to_last`.
No inherited functions are exposed in this snapshot.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of TriangulateModifier](../../../Capability%20Library/Blender%20Members/Types/TriangulateModifier/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
