---
title: "bpy.types.PreferencesSystem.audio_mixing_buffer (property)"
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
symbol_key: "PreferencesSystem:property:audio_mixing_buffer"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "66400798f2447424e13ede7612d72ae33058716a4b30e73d5342fb4b8961a6e8"
source_json_path: "types.PreferencesSystem.own_properties[34]"
---

# bpy.types.PreferencesSystem.audio\_mixing\_buffer (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/PreferencesSystem.md) · [Subject](../../Subjects/Interface%20Editors%20and%20Input.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Number of samples used by the audio mixing buffer

## Property metadata

- `identifier`: `"audio_mixing_buffer"`
- `name`: `"Audio Mixing Buffer"`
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
- `default`: `"SAMPLES_2048"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| SAMPLES\_256 | 256 Samples | Set audio mixing buffer size to 256 samples | 256 |
| SAMPLES\_512 | 512 Samples | Set audio mixing buffer size to 512 samples | 512 |
| SAMPLES\_1024 | 1024 Samples | Set audio mixing buffer size to 1024 samples | 1024 |
| SAMPLES\_2048 | 2048 Samples | Set audio mixing buffer size to 2048 samples | 2048 |
| SAMPLES\_4096 | 4096 Samples | Set audio mixing buffer size to 4096 samples | 4096 |
| SAMPLES\_8192 | 8192 Samples | Set audio mixing buffer size to 8192 samples | 8192 |
| SAMPLES\_16384 | 16384 Samples | Set audio mixing buffer size to 16384 samples | 16384 |
| SAMPLES\_32768 | 32768 Samples | Set audio mixing buffer size to 32768 samples | 32768 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `66400798f2447424e13ede7612d72ae33058716a4b30e73d5342fb4b8961a6e8`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_userdef.cc:6157](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_userdef.cc#L6157) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_userdef.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
