---
title: "bpy.types.ImageFormatSettings.exr_codec (property)"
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
symbol_key: "ImageFormatSettings:property:exr_codec"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "25262c8ce86ca2de6b39315d79e1176d617fca590112d851070aef9e99a55a28"
source_json_path: "types.ImageFormatSettings.own_properties[6]"
---

# bpy.types.ImageFormatSettings.exr\_codec (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ImageFormatSettings.md) · [Subject](../../Subjects/Materials%20Images%20and%20Textures.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Compression codec settings for OpenEXR

## Property metadata

- `identifier`: `"exr_codec"`
- `name`: `"Codec"`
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
| NONE | None | No compression | 0 |
| ZIP | ZIP | Lossless zip compression of 16 row image blocks | 2 |
| PIZ | PIZ | Lossless wavelet compression, effective for noisy/grainy images | 3 |
| DWAA | DWAA (lossy) | JPEG-like lossy compression on 32 row image blocks | 8 |
| DWAB | DWAB (lossy) | JPEG-like lossy compression on 256 row image blocks | 9 |
| ZIPS | ZIPS | Lossless zip compression, each image row compressed separately | 5 |
| RLE | RLE | Lossless run length encoding compression | 4 |
| PXR24 | Pxr24 (lossy) | Lossy compression for 32 bit float images (stores 24 bits of each float) | 1 |
| B44 | B44 (lossy) | Lossy compression for 16 bit float images, at fixed 2.3:1 ratio | 6 |
| B44A | B44A (lossy) | Lossy compression for 16 bit float images, at fixed 2.3:1 ratio | 7 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `25262c8ce86ca2de6b39315d79e1176d617fca590112d851070aef9e99a55a28`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_scene.cc:6236](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_scene.cc#L6236) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_scene.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
