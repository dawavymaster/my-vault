---
title: "bpy.types.CompositorNodeDenoise.prefilter (property)"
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
symbol_key: "CompositorNodeDenoise:property:prefilter"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "7dcc01151b0d621cb2476fd034e94e17dfeafbdaf553a20535d57c6ef96a4565"
source_json_path: "types.CompositorNodeDenoise.own_properties[1]"
---

# bpy.types.CompositorNodeDenoise.prefilter (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/CompositorNodeDenoise.md) · [Subject](../../Subjects/Compositor%20and%20Texture%20Nodes.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Denoising prefilter

## Property metadata

- `identifier`: `"prefilter"`
- `name`: `""`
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
- `default`: `"ACCURATE"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| NONE | None | No prefiltering, use when guiding passes are noise-free | 1 |
| FAST | Fast | Denoise image and guiding passes together. Improves quality when guiding passes are noisy using least amount of extra processing time. | 0 |
| ACCURATE | Accurate | Prefilter noisy guiding passes before denoising image. Improves quality when guiding passes are noisy using extra processing time. | 2 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `7dcc01151b0d621cb2476fd034e94e17dfeafbdaf553a20535d57c6ef96a4565`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

No literal owning-type declaration match was recorded. [Pinned source revision](https://github.com/blender/blender/tree/802179c51ccc68b776e7a2fad23503b961577013) and the snapshot provide provenance; no exact C++ member location is claimed.

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
