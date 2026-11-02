---
title: "bpy.types.VertexWeightMixModifier.mix_mode (property)"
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
symbol_key: "VertexWeightMixModifier:property:mix_mode"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "5a34a824cc89aed9400d20ee117aac416fe293184d10c850a58448a6edfc1cf6"
source_json_path: "types.VertexWeightMixModifier.own_properties[6]"
---

# bpy.types.VertexWeightMixModifier.mix\_mode (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/VertexWeightMixModifier.md) · [Subject](../../Subjects/Mesh%20and%20Geometry%20Data.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> How weights from vgroup B affect weights of vgroup A

## Property metadata

- `identifier`: `"mix_mode"`
- `name`: `"Mix Mode"`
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
- `default`: `"SET"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| SET | Replace | Replace VGroup A's weights by VGroup B's ones | 1 |
| ADD | Add | Add VGroup B's weights to VGroup A's ones | 2 |
| SUB | Subtract | Subtract VGroup B's weights from VGroup A's ones | 3 |
| MUL | Multiply | Multiply VGroup A's weights by VGroup B's ones | 4 |
| DIV | Divide | Divide VGroup A's weights by VGroup B's ones | 5 |
| DIF | Difference | Difference between VGroup A's and VGroup B's weights | 6 |
| AVG | Average | Average value of VGroup A's and VGroup B's weights | 7 |
| MIN | Minimum | Minimum of VGroup A's and VGroup B's weights | 8 |
| MAX | Maximum | Maximum of VGroup A's and VGroup B's weights | 9 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `5a34a824cc89aed9400d20ee117aac416fe293184d10c850a58448a6edfc1cf6`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_modifier.cc:6060](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_modifier.cc#L6060) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_modifier.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
