---
title: "bpy.types.SpaceOutliner.display_mode (property)"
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
symbol_key: "SpaceOutliner:property:display_mode"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "a9309738c112b376ec7828922873020b6b4f42a735f2e197e6175de4ab6cb8e7"
source_json_path: "types.SpaceOutliner.own_properties[0]"
---

# bpy.types.SpaceOutliner.display\_mode (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/SpaceOutliner.md) · [Subject](../../Subjects/Interface%20Editors%20and%20Input.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Type of information to display

## Property metadata

- `identifier`: `"display_mode"`
- `name`: `"Display Mode"`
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
- `default`: `"SCENES"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| SCENES | Scenes | Display scenes and their view layers, collections and objects | 0 |
| VIEW\_LAYER | View Layer | Display collections and objects in the view layer | 15 |
| SEQUENCE | Video Sequencer | Display data belonging to the Video Sequencer | 10 |
| LIBRARIES | Blender File | Display data of current file and linked libraries | 7 |
| DATA\_API | Data API | Display low level Blender data and its properties | 11 |
| LIBRARY\_OVERRIDES | Library Overrides | Display data-blocks with library overrides and list their overridden properties | 16 |
| ORPHAN\_DATA | Unused Data | Display data that is unused and/or will be lost when the file is reloaded | 14 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `a9309738c112b376ec7828922873020b6b4f42a735f2e197e6175de4ab6cb8e7`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_space.cc:3970](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_space.cc#L3970) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_space.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
