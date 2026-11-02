---
title: "bpy.types.DataTransferModifier.loop_mapping (property)"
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
symbol_key: "DataTransferModifier:property:loop_mapping"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "6d0e301799349d690c883408404a47934e531d9ca06816e9345476f87664a97a"
source_json_path: "types.DataTransferModifier.own_properties[12]"
---

# bpy.types.DataTransferModifier.loop\_mapping (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/DataTransferModifier.md) · [Subject](../../Subjects/Modifiers.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Method used to map source faces' corners to destination ones

## Property metadata

- `identifier`: `"loop_mapping"`
- `name`: `"Face Corner Mapping"`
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
- `default`: `"NEAREST_POLYNOR"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| TOPOLOGY | Topology | Copy from identical topology meshes | 251658240 |
| NEAREST\_NORMAL | Nearest Corner and Best Matching Normal | Copy from nearest corner which has the best matching normal | 67111248 |
| NEAREST\_POLYNOR | Nearest Corner and Best Matching Face Normal | Copy from nearest corner which has the face with the best matching normal to destination corner's face one | 67111312 |
| NEAREST\_POLY | Nearest Corner of Nearest Face | Copy from nearest corner of nearest face | 67109248 |
| POLYINTERP\_NEAREST | Nearest Face Interpolated | Copy from interpolated corners of the nearest source face | 67110272 |
| POLYINTERP\_LNORPROJ | Projected Face Interpolated | Copy from interpolated corners of the source face hit by corner normal projection | 67110528 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `6d0e301799349d690c883408404a47934e531d9ca06816e9345476f87664a97a`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_modifier.cc:7236](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_modifier.cc#L7236) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_modifier.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
