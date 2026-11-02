---
title: "bpy.types.RenderPasses.find_by_type (function)"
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
symbol_key: "RenderPasses:function:find_by_type"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "795479177997034d54263101b743bf14b386efeadcb807d941966429670c92cc"
source_json_path: "types.RenderPasses.own_functions[0]"
---

# bpy.types.RenderPasses.find\_by\_type (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/RenderPasses.md) · [Subject](../../Subjects/Rendering%20Camera%20and%20Lighting.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Get the render pass for a given type and view

## Function metadata

- `identifier`: `"find_by_type"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `false`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. pass\_type — input

- `identifier`: `"pass_type"`
- `name`: `"Pass"`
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
- `default`: `"COMBINED"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| COMBINED | Combined |  | 1 |
| Z | Z |  | 2 |
| SHADOW | Shadow |  | 32 |
| AO | Ambient Occlusion |  | 64 |
| POSITION | Position |  | 128 |
| NORMAL | Normal |  | 256 |
| VECTOR | Vector |  | 512 |
| OBJECT\_INDEX | Object Index |  | 2048 |
| UV | UV |  | 4096 |
| MIST | Mist |  | 16384 |
| EMIT | Emit |  | 65536 |
| ENVIRONMENT | Environment |  | 131072 |
| MATERIAL\_INDEX | Material Index |  | 262144 |
| DIFFUSE\_DIRECT | Diffuse Direct |  | 524288 |
| DIFFUSE\_INDIRECT | Diffuse Indirect |  | 1048576 |
| DIFFUSE\_COLOR | Diffuse Color |  | 2097152 |
| GLOSSY\_DIRECT | Glossy Direct |  | 4194304 |
| GLOSSY\_INDIRECT | Glossy Indirect |  | 8388608 |
| GLOSSY\_COLOR | Glossy Color |  | 16777216 |
| TRANSMISSION\_DIRECT | Transmission Direct |  | 33554432 |
| TRANSMISSION\_INDIRECT | Transmission Indirect |  | 67108864 |
| TRANSMISSION\_COLOR | Transmission Color |  | 134217728 |
| SUBSURFACE\_DIRECT | Subsurface Direct |  | 268435456 |
| SUBSURFACE\_INDIRECT | Subsurface Indirect |  | 536870912 |
| SUBSURFACE\_COLOR | Subsurface Color |  | 1073741824 |

### 2. view — input

> Render view to get pass from

- `identifier`: `"view"`
- `name`: `"View"`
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
- `default`: `""`

### 3. render\_pass — output

> The matching render pass

- `identifier`: `"render_pass"`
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
- `fixed_type`: `"RenderPass"`
- `srna`: `null`

## Recorded type relationships

- [render\_pass.fixed\_type → RenderPass](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/RenderPass.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `795479177997034d54263101b743bf14b386efeadcb807d941966429670c92cc`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_render.cc:1114](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_render.cc#L1114) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_render.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
