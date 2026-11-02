---
title: "bpy.types.Scene.audio_distance_model (property)"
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
symbol_key: "Scene:property:audio_distance_model"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "3ddef48bea9afbeefb889b4046a2641d04d9cb0f0ed11ee6f257b82e867a9b02"
source_json_path: "types.Scene.own_properties[43]"
---

# bpy.types.Scene.audio\_distance\_model (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Scene.md) · [Subject](../../Subjects/Scene%20Objects%20and%20Data%20Management.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Distance model for distance attenuation calculation

## Property metadata

- `identifier`: `"audio_distance_model"`
- `name`: `"Distance Model"`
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
- `default`: `"NONE"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| NONE | None | No distance attenuation | 0 |
| INVERSE | Inverse | Inverse distance model | 1 |
| INVERSE\_CLAMPED | Inverse Clamped | Inverse distance model with clamping | 2 |
| LINEAR | Linear | Linear distance model | 3 |
| LINEAR\_CLAMPED | Linear Clamped | Linear distance model with clamping | 4 |
| EXPONENT | Exponential | Exponential distance model | 5 |
| EXPONENT\_CLAMPED | Exponential Clamped | Exponential distance model with clamping | 6 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `3ddef48bea9afbeefb889b4046a2641d04d9cb0f0ed11ee6f257b82e867a9b02`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_scene.cc:8540](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_scene.cc#L8540) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_scene.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
