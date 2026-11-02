---
title: "bpy.types.View3DShading.render_pass (property)"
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
symbol_key: "View3DShading:property:render_pass"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "00ade742cf9f263af0cc4e62062f9eb0023e0f7385a41abe3cec07cb4a3509f4"
source_json_path: "types.View3DShading.own_properties[36]"
---

# bpy.types.View3DShading.render\_pass (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/View3DShading.md) · [Subject](../../Subjects/Interface%20Editors%20and%20Input.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Render Pass to show in the viewport

## Property metadata

- `identifier`: `"render_pass"`
- `name`: `"Render Pass"`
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
- `default`: `"COMBINED"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| COMBINED | Combined |  | 1 |
| EMISSION | Emission |  | 1024 |
| ENVIRONMENT | Environment |  | 2048 |
| AO | Ambient Occlusion |  | 8192 |
| SHADOW | Shadow |  | 4096 |
| TRANSPARENT | Transparent |  | 1048576 |
| DIFFUSE\_LIGHT | Diffuse Light |  | 16 |
| DIFFUSE\_COLOR | Diffuse Color |  | 32 |
| SPECULAR\_LIGHT | Specular Light |  | 64 |
| SPECULAR\_COLOR | Specular Color |  | 128 |
| VOLUME\_LIGHT | Volume Light |  | 512 |
| POSITION | Position |  | 2097152 |
| NORMAL | Normal |  | 8 |
| MIST | Mist |  | 4 |
| CryptoObject | CryptoObject |  | 65536 |
| CryptoAsset | CryptoAsset |  | 131072 |
| CryptoMaterial | CryptoMaterial |  | 262144 |
| AOV | AOV |  | 32768 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `00ade742cf9f263af0cc4e62062f9eb0023e0f7385a41abe3cec07cb4a3509f4`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_space.cc:4216](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_space.cc#L4216) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_space.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
