---
title: "bpy.types.FFmpegSettings.codec (property)"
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
symbol_key: "FFmpegSettings:property:codec"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "353757f3db10143ca186fd864f328ec5d5cb078427c839a80cad8fbac682dc2f"
source_json_path: "types.FFmpegSettings.own_properties[1]"
---

# bpy.types.FFmpegSettings.codec (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/FFmpegSettings.md) · [Subject](../../Subjects/RNA%20Collections%20and%20Supporting%20Types.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> FFmpeg codec to use for video output

## Property metadata

- `identifier`: `"codec"`
- `name`: `"Video Codec"`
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
- `default`: `"H264"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| NONE | No Video | Disables video output, for audio-only renders | 0 |
| AV1 | AV1 |  | 226 |
| H264 | H.264 |  | 27 |
| H265 | H.265 / HEVC |  | 173 |
| WEBM | WebM / VP9 |  | 167 |
| DNXHD | DNxHD |  | 99 |
| DV | DV |  | 24 |
| FFV1 | FFmpeg video codec #1 |  | 33 |
| FLASH | Flash Video |  | 21 |
| HUFFYUV | HuffYUV |  | 25 |
| MPEG1 | MPEG-1 |  | 1 |
| MPEG2 | MPEG-2 |  | 2 |
| MPEG4 | MPEG-4 (divx) |  | 12 |
| PNG | PNG |  | 61 |
| QTRLE | QuickTime Animation |  | 55 |
| THEORA | Theora |  | 30 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `353757f3db10143ca186fd864f328ec5d5cb078427c839a80cad8fbac682dc2f`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_scene.cc:6525](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_scene.cc#L6525) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_scene.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
