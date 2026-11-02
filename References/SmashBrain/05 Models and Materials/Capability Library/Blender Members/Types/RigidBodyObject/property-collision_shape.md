---
title: "bpy.types.RigidBodyObject.collision_shape (property)"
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
symbol_key: "RigidBodyObject:property:collision_shape"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "346c8eea8d1d311f5cc86d8a92a4d684219ac25e857f9ad2bdb476ae6bcace33"
source_json_path: "types.RigidBodyObject.own_properties[3]"
---

# bpy.types.RigidBodyObject.collision\_shape (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/RigidBodyObject.md) · [Subject](../../Subjects/Physics%20and%20Simulation.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Collision Shape of object in Rigid Body Simulations

## Property metadata

- `identifier`: `"collision_shape"`
- `name`: `"Collision Shape"`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `"BOX"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| BOX | Box | Box-like shapes (i.e. cubes), including planes (i.e. ground planes) | 0 |
| SPHERE | Sphere |  | 1 |
| CAPSULE | Capsule |  | 2 |
| CYLINDER | Cylinder |  | 3 |
| CONE | Cone |  | 4 |
| CONVEX\_HULL | Convex Hull | A mesh-like surface encompassing (i.e. shrinkwrap over) all vertices (best results with fewer vertices) | 5 |
| MESH | Mesh | Mesh consisting of triangles only, allowing for more detailed interactions than convex hulls | 6 |
| COMPOUND | Compound Parent | Combines all of its direct rigid body children into one rigid object | 7 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `346c8eea8d1d311f5cc86d8a92a4d684219ac25e857f9ad2bdb476ae6bcace33`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_rigidbody.cc:1035](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_rigidbody.cc#L1035) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_rigidbody.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
