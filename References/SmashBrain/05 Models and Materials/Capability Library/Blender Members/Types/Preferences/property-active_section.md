---
title: "bpy.types.Preferences.active_section (property)"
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
symbol_key: "Preferences:property:active_section"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "f3ef8211702d7a5e3a694de5621c8b64ff3cfc3c7208d7aeee02088acdda23ca"
source_json_path: "types.Preferences.own_properties[0]"
---

# bpy.types.Preferences.active\_section (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Preferences.md) · [Subject](../../Subjects/Interface%20Editors%20and%20Input.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Preferences

## Property metadata

- `identifier`: `"active_section"`
- `name`: `"Active Section"`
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
- `default`: `"INTERFACE"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| INTERFACE | Interface |  | 0 |
| VIEWPORT | Viewport |  | 12 |
| LIGHTS | Lights |  | 7 |
| EDITING | Editing |  | 1 |
| ANIMATION | Animation |  | 13 |
| EXTENSIONS | Get Extensions | Browse, install and manage extensions from remote and local repositories | 17 |
| ADDONS | Add-ons | Manage add-ons installed via Extensions | 6 |
| THEMES | Themes | Edit and save themes installed via Extensions | 4 |
| INPUT | Input |  | 5 |
| NAVIGATION | Navigation |  | 14 |
| KEYMAP | Keymap |  | 8 |
| SYSTEM | System |  | 3 |
| SAVE\_LOAD | Save &amp; Load |  | 2 |
| FILE\_PATHS | File Paths |  | 15 |
| EXPERIMENTAL | Experimental |  | 16 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `f3ef8211702d7a5e3a694de5621c8b64ff3cfc3c7208d7aeee02088acdda23ca`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_userdef.cc:7694](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_userdef.cc#L7694) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_userdef.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
