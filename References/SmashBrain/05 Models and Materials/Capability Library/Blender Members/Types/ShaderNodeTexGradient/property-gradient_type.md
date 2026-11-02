---
title: "bpy.types.ShaderNodeTexGradient.gradient_type (property)"
tags: ["blender-api","symbol-reference","imported-metadata"]
date: "2026-10-17"
status: "reference-metadata"
implementation: false
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
evidence: "imported-rna-metadata-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
member_kind: "property"
symbol_key: "ShaderNodeTexGradient:property:gradient_type"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "550687bee97ec4b5e0b9731ae0a0ccccdaa472aa1f76df933c0dadb2df1d611b"
source_json_path: "types.ShaderNodeTexGradient.own_properties[2]"
---

# bpy.types.ShaderNodeTexGradient.gradient\_type (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ShaderNodeTexGradient.md) · [Subject](../../Subjects/Shader%20Nodes.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Style of the color blending

## Property metadata

- `identifier`: `"gradient_type"`
- `name`: `"Gradient Type"`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `"LINEAR"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| LINEAR | Linear | Create a linear progression | 0 |
| QUADRATIC | Quadratic | Create a quadratic progression | 1 |
| EASING | Easing | Create a progression easing from one step to the next | 2 |
| DIAGONAL | Diagonal | Create a diagonal progression | 3 |
| SPHERICAL | Spherical | Create a spherical progression | 6 |
| QUADRATIC\_SPHERE | Quadratic Sphere | Create a quadratic progression in the shape of a sphere | 5 |
| RADIAL | Radial | Create a radial progression | 4 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `550687bee97ec4b5e0b9731ae0a0ccccdaa472aa1f76df933c0dadb2df1d611b`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

No literal owning-type declaration match was recorded. [Pinned source revision](https://github.com/blender/blender/tree/802179c51ccc68b776e7a2fad23503b961577013) and the snapshot provide provenance; no exact C++ member location is claimed.

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
