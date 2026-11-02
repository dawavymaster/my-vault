---
title: "bpy.types.XrActionMap.actionmap_items (property)"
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
symbol_key: "XrActionMap:property:actionmap_items"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "b2bee7d748760ac2d808fe521c5d3da932edd990d425afb661b65f8d63e74b80"
source_json_path: "types.XrActionMap.own_properties[1]"
---

# bpy.types.XrActionMap.actionmap\_items (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/XrActionMap.md) · [Subject](../../Subjects/RNA%20Collections%20and%20Supporting%20Types.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Items in the action map, mapping an XR event to an operator, pose, or haptic output

## Property metadata

- `identifier`: `"actionmap_items"`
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
- `fixed_type`: `"XrActionMapItem"`
- `srna`: `"XrActionMapItems"`

## Recorded type relationships

- [actionmap\_items.fixed\_type → XrActionMapItem](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/XrActionMapItem.md) · [documented own members](../XrActionMapItem/INDEX.md)
- [actionmap\_items.srna → XrActionMapItems](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/XrActionMapItems.md) · [documented own members](../XrActionMapItems/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `b2bee7d748760ac2d808fe521c5d3da932edd990d425afb661b65f8d63e74b80`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_xr.cc:1662](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_xr.cc#L1662) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_xr.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
