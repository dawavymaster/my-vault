---
title: "bpy.types.GreasePencilShrinkwrapModifier.wrap_mode (property)"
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
symbol_key: "GreasePencilShrinkwrapModifier:property:wrap_mode"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "f791ec5a7cdcc446e148fd80dfde4fc84eed06b58b3a5ddad901f455803f064e"
source_json_path: "types.GreasePencilShrinkwrapModifier.own_properties[14]"
---

# bpy.types.GreasePencilShrinkwrapModifier.wrap\_mode (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/GreasePencilShrinkwrapModifier.md) · [Subject](../../Subjects/Mesh%20and%20Geometry%20Data.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Select how vertices are constrained to the target surface

## Property metadata

- `identifier`: `"wrap_mode"`
- `name`: `"Snap Mode"`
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
- `default`: `"ON_SURFACE"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| ON\_SURFACE | On Surface | The point is constrained to the surface of the target object, with distance offset towards the original point location | 0 |
| INSIDE | Inside | The point is constrained to be inside the target object | 1 |
| OUTSIDE | Outside | The point is constrained to be outside the target object | 2 |
| OUTSIDE\_SURFACE | Outside Surface | The point is constrained to the surface of the target object, with distance offset always to the outside, towards or away from the original location | 3 |
| ABOVE\_SURFACE | Above Surface | The point is constrained to the surface of the target object, with distance offset applied exactly along the target normal | 4 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `f791ec5a7cdcc446e148fd80dfde4fc84eed06b58b3a5ddad901f455803f064e`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_modifier.cc:10736](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_modifier.cc#L10736) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_modifier.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
