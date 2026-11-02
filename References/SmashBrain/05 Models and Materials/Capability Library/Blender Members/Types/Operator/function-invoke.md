---
title: "bpy.types.Operator.invoke (function)"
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
symbol_key: "Operator:function:invoke"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "ff0a7bc4c0766bac19c6f3400d37b68e9dd1f64abcb348e84db5b68827c4fcec"
source_json_path: "types.Operator.own_functions[5]"
---

# bpy.types.Operator.invoke (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Operator.md) · [Subject](../../Subjects/Interface%20Editors%20and%20Input.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Invoke the operator

## Function metadata

- `identifier`: `"invoke"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `true`
- `is_registered_optional`: `true`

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

### 2. event — input

- `identifier`: `"event"`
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
- `fixed_type`: `"Event"`
- `srna`: `null`

### 3. result — output

- `identifier`: `"result"`
- `name`: `"result"`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `true`
- `is_animatable`: `true`
- `unit`: `"NONE"`
- `srna`: `null`
- `default_flag`: `["FINISHED"]`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| RUNNING\_MODAL | Running Modal | Keep the operator running with blender | 1 |
| CANCELLED | Cancelled | The operator exited without doing anything, so no undo entry should be pushed | 2 |
| FINISHED | Finished | The operator exited after completing its action | 4 |
| PASS\_THROUGH | Pass Through | Do nothing and pass the event on | 8 |
| INTERFACE | Interface | Handled but not executed (popup menus) | 32 |

## Recorded type relationships

- [context.fixed\_type → Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md) · [documented own members](../Context/INDEX.md)
- [event.fixed\_type → Event](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Event.md) · [documented own members](../Event/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `ff0a7bc4c0766bac19c6f3400d37b68e9dd1f64abcb348e84db5b68827c4fcec`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_wm.cc:2142](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_wm.cc#L2142) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_wm.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
