---
title: "bpy.types.KeyMap.keymap_items (property)"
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
symbol_key: "KeyMap:property:keymap_items"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "710cee40d5efa84950c0d0076c3989bf1180733aa5b01e49d4ddcdce8068f151"
source_json_path: "types.KeyMap.own_properties[4]"
---

# bpy.types.KeyMap.keymap\_items (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/KeyMap.md) · [Subject](../../Subjects/Interface%20Editors%20and%20Input.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Items in the keymap, linking an operator to an input event

## Property metadata

- `identifier`: `"keymap_items"`
- `name`: `"Items"`
- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"KeyMapItem"`
- `srna`: `"KeyMapItems"`

## Recorded type relationships

- [keymap\_items.fixed\_type → KeyMapItem](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/KeyMapItem.md) · [documented own members](../KeyMapItem/INDEX.md)
- [keymap\_items.srna → KeyMapItems](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/KeyMapItems.md) · [documented own members](../KeyMapItems/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `710cee40d5efa84950c0d0076c3989bf1180733aa5b01e49d4ddcdce8068f151`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_wm.cc:2823](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_wm.cc#L2823) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_wm.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
