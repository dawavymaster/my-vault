---
title: "bpy.types.EditBone.inherit_scale (property)"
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
symbol_key: "EditBone:property:inherit_scale"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "e2f8cb9faca48b52a178ec79e911d853fb4591796afca080f6f792b04a862aa9"
source_json_path: "types.EditBone.own_properties[12]"
---

# bpy.types.EditBone.inherit\_scale (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/EditBone.md) · [Subject](../../Subjects/RNA%20Collections%20and%20Supporting%20Types.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Specifies how the bone inherits scaling from the parent bone

## Property metadata

- `identifier`: `"inherit_scale"`
- `name`: `"Inherit Scale"`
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
- `default`: `"FULL"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| FULL | Full | Inherit all effects of parent scaling | 0 |
| FIX\_SHEAR | Fix Shear | Inherit scaling, but remove shearing of the child in the rest orientation | 1 |
| ALIGNED | Aligned | Rotate non-uniform parent scaling to align with the child, applying parent X scale to child X axis, and so forth | 5 |
| AVERAGE | Average | Inherit uniform scaling representing the overall change in the volume of the parent | 2 |
| NONE | None | Completely ignore parent scaling | 3 |
| NONE\_LEGACY | None (Legacy) | Ignore parent scaling without compensating for parent shear. Replicates the effect of disabling the original Inherit Scale checkbox. | 4 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `e2f8cb9faca48b52a178ec79e911d853fb4591796afca080f6f792b04a862aa9`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_armature.cc:1811](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_armature.cc#L1811) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_armature.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
