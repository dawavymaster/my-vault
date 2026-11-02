---
title: "bpy.types.CompositorNodeSeparateColor.mode (property)"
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
symbol_key: "CompositorNodeSeparateColor:property:mode"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "ab1e2185792b7121c81194048636b566aa61deb31a06aa403644a81e3ef97d83"
source_json_path: "types.CompositorNodeSeparateColor.own_properties[0]"
---

# bpy.types.CompositorNodeSeparateColor.mode (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/CompositorNodeSeparateColor.md) · [Subject](../../Subjects/Compositor%20and%20Texture%20Nodes.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Mode of color processing

## Property metadata

- `identifier`: `"mode"`
- `name`: `"Mode"`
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
- `default`: `"RGB"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| RGB | RGB | Use RGB (Red, Green, Blue) color processing | 0 |
| HSV | HSV | Use HSV (Hue, Saturation, Value) color processing | 1 |
| HSL | HSL | Use HSL (Hue, Saturation, Lightness) color processing | 2 |
| YCC | YCbCr | Use YCbCr (Y - luma, Cb - blue-difference chroma, Cr - red-difference chroma) color processing | 3 |
| YUV | YUV | Use YUV (Y - luma, U V - chroma) color processing | 4 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `ab1e2185792b7121c81194048636b566aa61deb31a06aa403644a81e3ef97d83`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

No literal owning-type declaration match was recorded. [Pinned source revision](https://github.com/blender/blender/tree/802179c51ccc68b776e7a2fad23503b961577013) and the snapshot provide provenance; no exact C++ member location is claimed.

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
