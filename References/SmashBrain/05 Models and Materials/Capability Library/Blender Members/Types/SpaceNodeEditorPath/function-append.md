---
title: "bpy.types.SpaceNodeEditorPath.append (function)"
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
symbol_key: "SpaceNodeEditorPath:function:append"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "d3fc48e3682f05aba32fe0bbf4fbfa119ff0b11748d35bdb7e4ee87e396afdb2"
source_json_path: "types.SpaceNodeEditorPath.own_functions[2]"
---

# bpy.types.SpaceNodeEditorPath.append (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/SpaceNodeEditorPath.md) · [Subject](../../Subjects/Interface%20Editors%20and%20Input.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Append a node group tree to the path

## Function metadata

- `identifier`: `"append"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `false`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. node\_tree — input

> Node tree to append to the node editor path

- `identifier`: `"node_tree"`
- `name`: `"Node Tree"`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"NodeTree"`
- `srna`: `null`

### 2. node — input

> Group node linking to this node tree

- `identifier`: `"node"`
- `name`: `"Node"`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"Node"`
- `srna`: `null`

## Recorded type relationships

- [node\_tree.fixed\_type → NodeTree](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/NodeTree.md) · [documented own members](../NodeTree/INDEX.md)
- [node.fixed\_type → Node](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Node.md) · [documented own members](../Node/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `d3fc48e3682f05aba32fe0bbf4fbfa119ff0b11748d35bdb7e4ee87e396afdb2`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_space.cc:7631](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_space.cc#L7631) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_space.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
