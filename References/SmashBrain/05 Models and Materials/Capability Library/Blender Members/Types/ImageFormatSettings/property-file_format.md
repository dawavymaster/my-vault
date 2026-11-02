---
title: "bpy.types.ImageFormatSettings.file_format (property)"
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
symbol_key: "ImageFormatSettings:property:file_format"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "7ff39b23099e379c555cd92d873b1fd10b708bcbee17d3101df93aaede06a71c"
source_json_path: "types.ImageFormatSettings.own_properties[0]"
---

# bpy.types.ImageFormatSettings.file\_format (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ImageFormatSettings.md) · [Subject](../../Subjects/Materials%20Images%20and%20Textures.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> File format to save the rendered images as

## Property metadata

- `identifier`: `"file_format"`
- `name`: `"File Format"`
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
- `default`: `"PNG"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| BMP | BMP | Output image in bitmap format | 20 |
| IRIS | Iris | Output image in SGI IRIS format | 1 |
| PNG | PNG | Output image in PNG format | 17 |
| JPEG | JPEG | Output image in JPEG format | 4 |
| JPEG2000 | JPEG 2000 | Output image in JPEG 2000 format | 30 |
| TARGA | Targa | Output image in Targa format | 0 |
| TARGA\_RAW | Targa Raw | Output image in uncompressed Targa format | 14 |
| CINEON | Cineon | Output image in Cineon format | 26 |
| DPX | DPX | Output image in DPX format | 27 |
| OPEN\_EXR\_MULTILAYER | OpenEXR MultiLayer | Output image in multilayer OpenEXR format | 28 |
| OPEN\_EXR | OpenEXR | Output image in OpenEXR format | 23 |
| HDR | Radiance HDR | Output image in Radiance HDR format | 21 |
| TIFF | TIFF | Output image in TIFF format | 22 |
| WEBP | WebP | Output image in WebP format | 35 |
| FFMPEG | FFmpeg Video |  | 24 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `7ff39b23099e379c555cd92d873b1fd10b708bcbee17d3101df93aaede06a71c`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_scene.cc:6236](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_scene.cc#L6236) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_scene.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
