---
title: "bpy.types.Constraint.target_space (property)"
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
symbol_key: "Constraint:property:target_space"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "2e8693bcaff8e296b9e47fb173e3c86ee863c525205e3110d69aa98e868cebc4"
source_json_path: "types.Constraint.own_properties[4]"
---

# bpy.types.Constraint.target\_space (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Constraint.md) · [Subject](../../Subjects/Animation%20and%20Rigging.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Space that target is evaluated in

## Property metadata

- `identifier`: `"target_space"`
- `name`: `"Target Space"`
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
- `default`: `"WORLD"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| WORLD | World Space | The transformation of the target is evaluated relative to the world coordinate system | 0 |
| CUSTOM | Custom Space | The transformation of the target is evaluated relative to a custom object/bone/vertex group | 5 |
| POSE | Pose Space | The transformation of the target is only evaluated in the Pose Space, the target armature object transformation is ignored | 2 |
| LOCAL\_WITH\_PARENT | Local With Parent | The transformation of the target bone is evaluated relative to its rest pose local coordinate system, thus including the parent-induced transformation | 3 |
| LOCAL | Local Space | The transformation of the target is evaluated relative to its local coordinate system | 1 |
| LOCAL\_OWNER\_ORIENT | Local Space (Owner Orientation) | The transformation of the target bone is evaluated relative to its local coordinate system, followed by a correction for the difference in target and owner rest pose orientations. When applied as local transform to the owner produces the same global motion as the target if the parents are still in rest pose. | 6 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `2e8693bcaff8e296b9e47fb173e3c86ee863c525205e3110d69aa98e868cebc4`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_constraint.cc:3675](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_constraint.cc#L3675) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_constraint.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
