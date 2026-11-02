---
title: "bpy.types.GeometryNodeForeachGeometryElementOutput.output_template (function)"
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
symbol_key: "GeometryNodeForeachGeometryElementOutput:function:output_template"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "90fd29837ba86b985c4187c6f2f1a9a83d9932442d942ed39e233e216973ee1d"
source_json_path: "types.GeometryNodeForeachGeometryElementOutput.own_functions[1]"
---

# bpy.types.GeometryNodeForeachGeometryElementOutput.output\_template (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/GeometryNodeForeachGeometryElementOutput.md) · [Subject](../../Subjects/Geometry%20Nodes.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Output socket template

## Function metadata

- `identifier`: `"output_template"`
- `use_self`: `false`
- `use_self_type`: `true`
- `is_registered`: `false`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. index — input

- `identifier`: `"index"`
- `name`: `"Index"`
- `type`: `"INT"`
- `subtype`: `"UNSIGNED"`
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
- `default`: `0`

### 2. result — output

- `identifier`: `"result"`
- `name`: `"result"`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"NodeInternalSocketTemplate"`
- `srna`: `null`

## Recorded type relationships

- [result.fixed\_type → NodeInternalSocketTemplate](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/NodeInternalSocketTemplate.md) · [documented own members](../NodeInternalSocketTemplate/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `90fd29837ba86b985c4187c6f2f1a9a83d9932442d942ed39e233e216973ee1d`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

No literal owning-type declaration match was recorded. [Pinned source revision](https://github.com/blender/blender/tree/802179c51ccc68b776e7a2fad23503b961577013) and the snapshot provide provenance; no exact C++ member location is claimed.

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
