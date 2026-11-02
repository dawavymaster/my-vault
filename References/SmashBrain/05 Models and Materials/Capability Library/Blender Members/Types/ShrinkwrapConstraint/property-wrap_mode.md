---
title: "bpy.types.ShrinkwrapConstraint.wrap_mode (property)"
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
symbol_key: "ShrinkwrapConstraint:property:wrap_mode"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "c4fbc0345a62ef500de7366e848d02dbef5359481d9185b391e55ea6a50375ad"
source_json_path: "types.ShrinkwrapConstraint.own_properties[2]"
---

# bpy.types.ShrinkwrapConstraint.wrap\_mode (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ShrinkwrapConstraint.md) · [Subject](../../Subjects/Animation%20and%20Rigging.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Select how to constrain the object to the target surface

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

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `c4fbc0345a62ef500de7366e848d02dbef5359481d9185b391e55ea6a50375ad`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_constraint.cc:3071](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_constraint.cc#L3071) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_constraint.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
