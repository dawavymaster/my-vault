---
title: "bpy.types.VertexWeightMixModifier.mix_set (property)"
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
symbol_key: "VertexWeightMixModifier:property:mix_set"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "9919ba05e608b68668ca33b060d750a129c10d4217785e1f117059243f8b5640"
source_json_path: "types.VertexWeightMixModifier.own_properties[7]"
---

# bpy.types.VertexWeightMixModifier.mix\_set (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/VertexWeightMixModifier.md) · [Subject](../../Subjects/Mesh%20and%20Geometry%20Data.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Which vertices should be affected

## Property metadata

- `identifier`: `"mix_set"`
- `name`: `"Vertex Set"`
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
- `default`: `"AND"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| ALL | All | Affect all vertices (might add some to VGroup A) | 1 |
| A | VGroup A | Affect vertices in VGroup A | 2 |
| B | VGroup B | Affect vertices in VGroup B (might add some to VGroup A) | 3 |
| OR | VGroup A or B | Affect vertices in at least one of both VGroups (might add some to VGroup A) | 4 |
| AND | VGroup A and B | Affect vertices in both groups | 5 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `9919ba05e608b68668ca33b060d750a129c10d4217785e1f117059243f8b5640`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_modifier.cc:6060](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_modifier.cc#L6060) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_modifier.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
