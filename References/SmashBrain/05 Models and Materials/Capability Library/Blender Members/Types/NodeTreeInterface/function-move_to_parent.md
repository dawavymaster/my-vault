---
title: "bpy.types.NodeTreeInterface.move_to_parent (function)"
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
symbol_key: "NodeTreeInterface:function:move_to_parent"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "a27776cb3da6e4e0c851c345c9a58a15d0ee865bb058b94857f62a824545168f"
source_json_path: "types.NodeTreeInterface.own_functions[6]"
---

# bpy.types.NodeTreeInterface.move\_to\_parent (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/NodeTreeInterface.md) · [Subject](../../Subjects/Node%20Infrastructure.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Move an item to a new panel and/or position.

## Function metadata

- `identifier`: `"move_to_parent"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `false`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. item — input

> The item to move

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

### 2. parent — input

> New parent of the item

- `identifier`: `"parent"`
- `name`: `"Parent"`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"NodeTreeInterfacePanel"`
- `srna`: `null`

### 3. to\_position — input

> Target position for the item in the new parent panel

- `identifier`: `"to_position"`
- `name`: `"To Position"`
- `type`: `"INT"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0,0,0]`
- `unit`: `"NONE"`
- `hard_min`: `0`
- `hard_max`: `2147483647`
- `soft_min`: `0`
- `soft_max`: `10000`
- `step`: `1`
- `default_array`: `[]`
- `srna`: `null`
- `default`: `-1`

## Recorded type relationships

- [item.fixed\_type → NodeTreeInterfaceItem](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/NodeTreeInterfaceItem.md) · [documented own members](../NodeTreeInterfaceItem/INDEX.md)
- [parent.fixed\_type → NodeTreeInterfacePanel](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/NodeTreeInterfacePanel.md) · [documented own members](../NodeTreeInterfacePanel/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `a27776cb3da6e4e0c851c345c9a58a15d0ee865bb058b94857f62a824545168f`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_node\_tree\_interface.cc:1276](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_node_tree_interface.cc#L1276) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_node_tree_interface.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
