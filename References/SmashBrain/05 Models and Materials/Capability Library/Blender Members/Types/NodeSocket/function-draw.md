---
title: "bpy.types.NodeSocket.draw (function)"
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
symbol_key: "NodeSocket:function:draw"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "ed136363405178f01e01ffcf17e9313ccae5c0c13c844bac5d748650a70190c8"
source_json_path: "types.NodeSocket.own_functions[0]"
---

# bpy.types.NodeSocket.draw (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/NodeSocket.md) · [Subject](../../Subjects/Node%20Infrastructure.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Draw socket

## Function metadata

- `identifier`: `"draw"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `true`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. context — input

- `identifier`: `"context"`
- `name`: `""`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"Context"`
- `srna`: `null`

### 2. layout — input

> Layout in the UI

- `identifier`: `"layout"`
- `name`: `"Layout"`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"UILayout"`
- `srna`: `null`

### 3. node — input

> Node the socket belongs to

- `identifier`: `"node"`
- `name`: `"Node"`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"Node"`
- `srna`: `null`

### 4. text — input

> Text label to draw alongside properties

- `identifier`: `"text"`
- `name`: `"Text"`
- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `""`

## Recorded type relationships

- [context.fixed\_type → Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md) · [documented own members](../Context/INDEX.md)
- [layout.fixed\_type → UILayout](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/UILayout.md) · [documented own members](../UILayout/INDEX.md)
- [node.fixed\_type → Node](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Node.md) · [documented own members](../Node/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `ed136363405178f01e01ffcf17e9313ccae5c0c13c844bac5d748650a70190c8`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_node\_socket.cc:626](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_node_socket.cc#L626) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_node_socket.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
