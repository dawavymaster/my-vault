---
title: "bpy.types.BlendDataTextures.new (function)"
tags: ["blender-api","symbol-reference","imported-metadata"]
date: "2026-10-17"
status: "reference-metadata"
implementation: false
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
evidence: "imported-rna-metadata-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
member_kind: "function"
symbol_key: "BlendDataTextures:function:new"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "e5ee60780047c03ac00b8003977583c60256817d5c04e10aac955b37fc7d2812"
source_json_path: "types.BlendDataTextures.own_functions[0]"
---

# bpy.types.BlendDataTextures.new (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/BlendDataTextures.md) · [Subject](../../Subjects/Scene%20Objects%20and%20Data%20Management.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Add a new texture to the main database

## Function metadata

- `identifier`: `"new"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `false`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. name — input

> New name for the data-block

- `identifier`: `"name"`
- `name`: `""`
- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `"Texture"`

### 2. type — input

> The type of texture to add

- `identifier`: `"type"`
- `name`: `"Type"`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `"NONE"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| NONE | None |  | 0 |
| BLEND | Blend | Procedural - create a ramp texture | 5 |
| CLOUDS | Clouds | Procedural - create a cloud-like fractal noise texture | 1 |
| DISTORTED\_NOISE | Distorted Noise | Procedural - noise texture distorted by two noise algorithms | 13 |
| IMAGE | Image or Movie | Allow for images or movies to be used as textures | 8 |
| MAGIC | Magic | Procedural - color texture based on trigonometric functions | 4 |
| MARBLE | Marble | Procedural - marble-like noise texture with wave generated bands | 3 |
| MUSGRAVE | Musgrave | Procedural - highly flexible fractal noise texture | 11 |
| NOISE | Noise | Procedural - random noise, gives a different result every time, for every frame, for every pixel | 7 |
| STUCCI | Stucci | Procedural - create a fractal noise texture | 6 |
| VORONOI | Voronoi | Procedural - create cell-like patterns based on Worley noise | 12 |
| WOOD | Wood | Procedural - wave generated bands or rings, with optional noise | 2 |

### 3. texture — output

> New texture data-block

- `identifier`: `"texture"`
- `name`: `""`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"Texture"`
- `srna`: `null`

## Recorded type relationships

- [texture.fixed\_type → Texture](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Texture.md) · [documented own members](../Texture/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `e5ee60780047c03ac00b8003977583c60256817d5c04e10aac955b37fc7d2812`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_main\_api.cc:1515](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_main_api.cc#L1515) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_main_api.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
