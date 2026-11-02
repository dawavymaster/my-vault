---
title: "bpy.types.Attribute"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.Attribute.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.Attribute

[Archive index](../INDEX.md) · [Subject route](../Subjects/Mesh%20and%20Geometry%20Data.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [Attribute](https://docs.blender.org/api/4.4/bpy.types.Attribute.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `Attribute`
- Python name exposed in `bpy.types`: `Attribute`
- RNA display name: Attribute

Geometry attribute

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.

Archived immediate RNA subclasses: [BoolAttribute](BoolAttribute.md), [ByteColorAttribute](ByteColorAttribute.md), [ByteIntAttribute](ByteIntAttribute.md), [Float2Attribute](Float2Attribute.md), [Float4x4Attribute](Float4x4Attribute.md), [FloatAttribute](FloatAttribute.md), [FloatColorAttribute](FloatColorAttribute.md), [FloatVectorAttribute](FloatVectorAttribute.md), [Int2Attribute](Int2Attribute.md), [IntAttribute](IntAttribute.md), [QuaternionAttribute](QuaternionAttribute.md), [Short2Attribute](Short2Attribute.md), [StringAttribute](StringAttribute.md).

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_attribute.cc:1486](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_attribute.cc#L1486) · [preserved source](../Sources/source/blender/makesrna/intern/rna_attribute.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property name

Name of the Attribute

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

### property data_type

Type of data stored in attribute

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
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

### property domain

Domain of the Attribute

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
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

### property is_internal

The attribute is meant for internal use by Blender

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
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

### property is_required

Whether the attribute can be removed or renamed

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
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

- [AttributeGroupCurves](AttributeGroupCurves.md) — property `active`.
- [AttributeGroupCurves](AttributeGroupCurves.md) — function `new`.
- [AttributeGroupCurves](AttributeGroupCurves.md) — function `remove`.
- [AttributeGroupGreasePencil](AttributeGroupGreasePencil.md) — property `active`.
- [AttributeGroupGreasePencil](AttributeGroupGreasePencil.md) — function `new`.
- [AttributeGroupGreasePencil](AttributeGroupGreasePencil.md) — function `remove`.
- [AttributeGroupGreasePencilDrawing](AttributeGroupGreasePencilDrawing.md) — property `active`.
- [AttributeGroupGreasePencilDrawing](AttributeGroupGreasePencilDrawing.md) — function `new`.
- [AttributeGroupGreasePencilDrawing](AttributeGroupGreasePencilDrawing.md) — function `remove`.
- [AttributeGroupMesh](AttributeGroupMesh.md) — property `active`.
- [AttributeGroupMesh](AttributeGroupMesh.md) — property `active_color`.
- [AttributeGroupMesh](AttributeGroupMesh.md) — function `new`.
- [AttributeGroupMesh](AttributeGroupMesh.md) — function `remove`.
- [AttributeGroupPointCloud](AttributeGroupPointCloud.md) — property `active`.
- [AttributeGroupPointCloud](AttributeGroupPointCloud.md) — function `new`.
- [AttributeGroupPointCloud](AttributeGroupPointCloud.md) — function `remove`.
- [Curves](Curves.md) — property `attributes`.
- [Curves](Curves.md) — property `color_attributes`.
- [GreasePencilDrawing](GreasePencilDrawing.md) — property `attributes`.
- [GreasePencilDrawing](GreasePencilDrawing.md) — property `color_attributes`.
- [GreasePencilv3](GreasePencilv3.md) — property `attributes`.
- [GreasePencilv3](GreasePencilv3.md) — property `color_attributes`.
- [Mesh](Mesh.md) — property `attributes`.
- [Mesh](Mesh.md) — property `color_attributes`.
- [PointCloud](PointCloud.md) — property `attributes`.
- [PointCloud](PointCloud.md) — property `color_attributes`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of Attribute](../../../Capability%20Library/Blender%20Members/Types/Attribute/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
