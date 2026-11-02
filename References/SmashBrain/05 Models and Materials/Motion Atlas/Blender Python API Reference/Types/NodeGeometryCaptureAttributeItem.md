---
title: "bpy.types.NodeGeometryCaptureAttributeItem"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.NodeGeometryCaptureAttributeItem.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.NodeGeometryCaptureAttributeItem

[Archive index](../INDEX.md) · [Subject route](../Subjects/Node%20Infrastructure.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [NodeGeometryCaptureAttributeItem](https://docs.blender.org/api/4.4/bpy.types.NodeGeometryCaptureAttributeItem.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `NodeGeometryCaptureAttributeItem`
- Python name exposed in `bpy.types`: `NodeGeometryCaptureAttributeItem`
- RNA display name: Capture Attribute Item

_This type has no class-level description in the extracted RNA metadata; member documentation below is preserved._

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_nodetree.cc:10388](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_nodetree.cc#L10388) · [preserved source](../Sources/source/blender/makesrna/intern/rna_nodetree.cc).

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

### property data_type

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
| `FLOAT` | Float | Floating-point value | 10 |
| `INT` | Integer | 32-bit integer | 11 |
| `FLOAT_VECTOR` | Vector | 3D vector with floating-point values | 48 |
| `FLOAT_COLOR` | Color | RGBA color with 32-bit floating-point values | 47 |
| `BYTE_COLOR` | Byte Color | RGBA color with 8-bit positive integer values | 17 |
| `STRING` | String | Text string | 12 |
| `BOOLEAN` | Boolean | True or false | 50 |
| `FLOAT2` | 2D Vector | 2D vector with floating-point values | 49 |
| `INT8` | 8-Bit Integer | Smaller integer with a range from -128 to 127 | 45 |
| `INT16_2D` | 2D 16-Bit Integer Vector | 16-bit signed integer vector | 22 |
| `INT32_2D` | 2D Integer Vector | 32-bit signed integer vector | 46 |
| `QUATERNION` | Quaternion | Floating point quaternion rotation | 52 |
| `FLOAT4X4` | 4x4 Matrix | Floating point matrix | 20 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

## Functions defined at this RNA level

No additional functions are defined at this RNA level. See inherited members below.

## Inherited member routes

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [GeometryNodeCaptureAttribute](GeometryNodeCaptureAttribute.md) — property `capture_items`.
- [NodeGeometryCaptureAttributeItems](NodeGeometryCaptureAttributeItems.md) — function `new`.
- [NodeGeometryCaptureAttributeItems](NodeGeometryCaptureAttributeItems.md) — function `remove`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of NodeGeometryCaptureAttributeItem](../../../Capability%20Library/Blender%20Members/Types/NodeGeometryCaptureAttributeItem/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
