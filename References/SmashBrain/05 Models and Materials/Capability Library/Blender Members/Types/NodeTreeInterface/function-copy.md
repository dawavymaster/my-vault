---
title: "bpy.types.NodeTreeInterface.copy (function)"
tags: ["blender-api","symbol-reference","imported-metadata"]
date: "2026-10-17"
status: "reference-metadata"
implementation: false
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
evidence: "imported-rna-metadata-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
member_kind: "function"
symbol_key: "NodeTreeInterface:function:copy"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "df3524d3b99a3c4e978b4659aa14cccf5010703bea0529ae4342bce8006ce6bf"
source_json_path: "types.NodeTreeInterface.own_functions[2]"
---

# bpy.types.NodeTreeInterface.copy (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/NodeTreeInterface.md) · [Subject](../../Subjects/Node%20Infrastructure.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Add a copy of an item to the interface

## Function metadata

- `identifier`: `"copy"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `false`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. item — input

> Item to copy

- `identifier`: `"item"`
- `name`: `"Item"`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"NodeTreeInterfaceItem"`
- `srna`: `null`

### 2. item\_copy — output

> Copy of the item

- `identifier`: `"item_copy"`
- `name`: `"Item Copy"`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"NodeTreeInterfaceItem"`
- `srna`: `null`

## Recorded type relationships

- [item.fixed\_type → NodeTreeInterfaceItem](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/NodeTreeInterfaceItem.md) · [documented own members](../NodeTreeInterfaceItem/INDEX.md)
- [item\_copy.fixed\_type → NodeTreeInterfaceItem](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/NodeTreeInterfaceItem.md) · [documented own members](../NodeTreeInterfaceItem/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `df3524d3b99a3c4e978b4659aa14cccf5010703bea0529ae4342bce8006ce6bf`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_node\_tree\_interface.cc:1276](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_node_tree_interface.cc#L1276) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_node_tree_interface.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
