---
title: "bpy.types.PreferencesSystem.viewport_aa (property)"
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
symbol_key: "PreferencesSystem:property:viewport_aa"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "6bc0e3eb7759852fd5ffd227a9fa268098986db61e4e22306112208c300aad8e"
source_json_path: "types.PreferencesSystem.own_properties[14]"
---

# bpy.types.PreferencesSystem.viewport\_aa (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/PreferencesSystem.md) · [Subject](../../Subjects/Interface%20Editors%20and%20Input.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Method of anti-aliasing in 3d viewport

## Property metadata

- `identifier`: `"viewport_aa"`
- `name`: `"Viewport Anti-Aliasing"`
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
- `default`: `"8"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| OFF | No Anti-Aliasing | Scene will be rendering without any anti-aliasing | 0 |
| FXAA | Single Pass Anti-Aliasing | Scene will be rendered using a single pass anti-aliasing method (FXAA) | 1 |
| 5 | 5 Samples | Scene will be rendered using 5 anti-aliasing samples | 5 |
| 8 | 8 Samples | Scene will be rendered using 8 anti-aliasing samples | 8 |
| 11 | 11 Samples | Scene will be rendered using 11 anti-aliasing samples | 11 |
| 16 | 16 Samples | Scene will be rendered using 16 anti-aliasing samples | 16 |
| 32 | 32 Samples | Scene will be rendered using 32 anti-aliasing samples | 32 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `6bc0e3eb7759852fd5ffd227a9fa268098986db61e4e22306112208c300aad8e`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_userdef.cc:6157](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_userdef.cc#L6157) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_userdef.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
