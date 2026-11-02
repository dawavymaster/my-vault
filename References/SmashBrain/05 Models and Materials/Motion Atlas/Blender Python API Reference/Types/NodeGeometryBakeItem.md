---
title: "bpy.types.NodeGeometryBakeItem"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.NodeGeometryBakeItem.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.NodeGeometryBakeItem

[Archive index](../INDEX.md) · [Subject route](../Subjects/Node%20Infrastructure.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [NodeGeometryBakeItem](https://docs.blender.org/api/4.4/bpy.types.NodeGeometryBakeItem.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `NodeGeometryBakeItem`
- Python name exposed in `bpy.types`: `NodeGeometryBakeItem`
- RNA display name: Bake Item

_This type has no class-level description in the extracted RNA metadata; member documentation below is preserved._

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_nodetree.cc:10457](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_nodetree.cc#L10457) · [preserved source](../Sources/source/blender/makesrna/intern/rna_nodetree.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property name

_No description is exposed for this field in this RNA snapshot._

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

### property socket_type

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
- `default`: `"FLOAT"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `FLOAT` | Float |  | 0 |
| `INT` | Integer |  | 6 |
| `BOOLEAN` | Boolean |  | 4 |
| `VECTOR` | Vector |  | 1 |
| `ROTATION` | Rotation |  | 14 |
| `MATRIX` | Matrix |  | 16 |
| `STRING` | String |  | 7 |
| `MENU` | Menu |  | 15 |
| `RGBA` | Color |  | 2 |
| `OBJECT` | Object |  | 8 |
| `IMAGE` | Image |  | 9 |
| `GEOMETRY` | Geometry |  | 10 |
| `COLLECTION` | Collection |  | 11 |
| `TEXTURE` | Texture |  | 12 |
| `MATERIAL` | Material |  | 13 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property color

Color of the corresponding socket type in the node editor

- `type`: `"FLOAT"`
- `subtype`: `"COLOR_GAMMA"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `true`
- `array_length`: `4`
- `array_dimensions`: `[4, 0, 0]`
- `hard_min`: `0.0`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `0.0`
- `soft_max`: `1.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[0.0, 0.0, 0.0, 0.0]`

### property attribute_domain

Attribute domain where the attribute is stored in the baked data

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"POINT"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `POINT` | Point | Attribute on point | 0 |
| `EDGE` | Edge | Attribute on mesh edge | 1 |
| `FACE` | Face | Attribute on mesh faces | 2 |
| `CORNER` | Face Corner | Attribute on mesh face corner | 3 |
| `CURVE` | Spline | Attribute on spline | 4 |
| `INSTANCE` | Instance | Attribute on instance | 5 |
| `LAYER` | Layer | Attribute on Grease Pencil layer | 6 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property is_attribute

Bake item is an attribute stored on a geometry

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

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [GeometryNodeBake](GeometryNodeBake.md) — property `bake_items`.
- [NodeGeometryBakeItems](NodeGeometryBakeItems.md) — function `new`.
- [NodeGeometryBakeItems](NodeGeometryBakeItems.md) — function `remove`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of NodeGeometryBakeItem](../../../Capability%20Library/Blender%20Members/Types/NodeGeometryBakeItem/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
