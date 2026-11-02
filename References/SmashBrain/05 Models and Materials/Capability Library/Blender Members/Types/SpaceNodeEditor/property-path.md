---
title: "bpy.types.SpaceNodeEditor.path (property)"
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
symbol_key: "SpaceNodeEditor:property:path"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "bda7ef10d28119ac15375d91c3c929a933ae624ae0db9ca2744478b2e24a8eea"
source_json_path: "types.SpaceNodeEditor.own_properties[8]"
---

# bpy.types.SpaceNodeEditor.path (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/SpaceNodeEditor.md) · [Subject](../../Subjects/Interface%20Editors%20and%20Input.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Path from the data-block to the currently edited node tree

## Property metadata

- `identifier`: `"path"`
- `name`: `"Node Tree Path"`
- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"NodeTreePath"`
- `srna`: `"SpaceNodeEditorPath"`

## Recorded type relationships

- [path.fixed\_type → NodeTreePath](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/NodeTreePath.md) · [documented own members](../NodeTreePath/INDEX.md)
- [path.srna → SpaceNodeEditorPath](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/SpaceNodeEditorPath.md) · [documented own members](../SpaceNodeEditorPath/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `bda7ef10d28119ac15375d91c3c929a933ae624ae0db9ca2744478b2e24a8eea`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_space.cc:7814](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_space.cc#L7814) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_space.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
