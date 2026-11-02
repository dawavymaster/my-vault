---
title: "bpy.types.PreferencesView.timecode_style (property)"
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
symbol_key: "PreferencesView:property:timecode_style"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "bb1114252e3868b9b89526dc55db603c549f39c4a814934d97dfea4517dbf50b"
source_json_path: "types.PreferencesView.own_properties[42]"
---

# bpy.types.PreferencesView.timecode\_style (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/PreferencesView.md) · [Subject](../../Subjects/Interface%20Editors%20and%20Input.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Format of timecode displayed when not displaying timing in terms of frames

## Property metadata

- `identifier`: `"timecode_style"`
- `name`: `"Timecode Style"`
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
- `default`: `"MINIMAL"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| MINIMAL | Minimal Info | Most compact representation, uses '+' as separator for sub-second frame numbers, with left and right truncation of the timecode as necessary | 0 |
| SMPTE | SMPTE (Full) | Full SMPTE timecode (format is HH:MM:SS:FF) | 2 |
| SMPTE\_COMPACT | SMPTE (Compact) | SMPTE timecode showing minutes, seconds, and frames only - hours are also shown if necessary, but not by default | 1 |
| MILLISECONDS | Compact with Decimals | Similar to SMPTE (Compact), except that the decimal part of the second is shown instead of frames | 3 |
| SECONDS\_ONLY | Only Seconds | Direct conversion of frame numbers to seconds | 4 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `bb1114252e3868b9b89526dc55db603c549f39c4a814934d97dfea4517dbf50b`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_userdef.cc:5128](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_userdef.cc#L5128) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_userdef.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
