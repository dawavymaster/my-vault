---
title: "bpy.types.NodeLink.swap_multi_input_sort_id (function)"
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
symbol_key: "NodeLink:function:swap_multi_input_sort_id"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "72c7fe963233087b6c1a065e98eaf85f6a44826f0a5ced61008e8c3cbddc555c"
source_json_path: "types.NodeLink.own_functions[0]"
---

# bpy.types.NodeLink.swap\_multi\_input\_sort\_id (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/NodeLink.md) · [Subject](../../Subjects/Node%20Infrastructure.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Swap the order of two links connected to the same multi-input socket

## Function metadata

- `identifier`: `"swap_multi_input_sort_id"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `false`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. other — input

> The other link. Must link to the same multi-input socket.

- `identifier`: `"other"`
- `name`: `"Other"`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"NodeLink"`
- `srna`: `null`

## Recorded type relationships

- [other.fixed\_type → NodeLink](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/NodeLink.md) · [documented own members](INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `72c7fe963233087b6c1a065e98eaf85f6a44826f0a5ced61008e8c3cbddc555c`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_nodetree.cc:11554](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_nodetree.cc#L11554) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_nodetree.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
