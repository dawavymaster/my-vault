---
title: "bpy.types.Camera.panorama_type (property)"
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
symbol_key: "Camera:property:panorama_type"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "6574e219fa0e0971b21200bafb53d46fc6468d9e7666ef041584b6716f508fe6"
source_json_path: "types.Camera.own_properties[33]"
---

# bpy.types.Camera.panorama\_type (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Camera.md) · [Subject](../../Subjects/Rendering%20Camera%20and%20Lighting.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Distortion to use for the calculation

## Property metadata

- `identifier`: `"panorama_type"`
- `name`: `"Panorama Type"`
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
- `default`: `"FISHEYE_EQUISOLID"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| EQUIRECTANGULAR | Equirectangular | Spherical camera for environment maps, also known as Lat Long panorama | 0 |
| EQUIANGULAR\_CUBEMAP\_FACE | Equiangular Cubemap Face | Single face of an equiangular cubemap | 5 |
| MIRRORBALL | Mirror Ball | Mirror ball mapping for environment maps | 3 |
| FISHEYE\_EQUIDISTANT | Fisheye Equidistant | Ideal for fulldomes, ignore the sensor dimensions | 1 |
| FISHEYE\_EQUISOLID | Fisheye Equisolid | Similar to most fisheye modern lens, takes sensor dimensions into consideration | 2 |
| FISHEYE\_LENS\_POLYNOMIAL | Fisheye Lens Polynomial | Defines the lens projection as polynomial to allow real world camera lenses to be mimicked | 4 |
| CENTRAL\_CYLINDRICAL | Central Cylindrical | Projection onto a virtual cylinder from its center, similar as a rotating panoramic camera | 6 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `6574e219fa0e0971b21200bafb53d46fc6468d9e7666ef041584b6716f508fe6`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_camera.cc:644](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_camera.cc#L644) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_camera.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
