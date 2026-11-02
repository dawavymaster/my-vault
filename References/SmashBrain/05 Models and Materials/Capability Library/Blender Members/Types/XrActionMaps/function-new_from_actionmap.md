---
title: "bpy.types.XrActionMaps.new_from_actionmap (function)"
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
symbol_key: "XrActionMaps:function:new_from_actionmap"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "a40ed7469b5256d2bfd1f4dad4977eb1e67e9d2d126d7872ec6f5534cec3735d"
source_json_path: "types.XrActionMaps.own_functions[1]"
---

# bpy.types.XrActionMaps.new\_from\_actionmap (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/XrActionMaps.md) · [Subject](../../Subjects/RNA%20Collections%20and%20Supporting%20Types.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> new\_from\_actionmap

## Function metadata

- `identifier`: `"new_from_actionmap"`
- `use_self`: `false`
- `use_self_type`: `false`
- `is_registered`: `false`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. xr\_session\_state — input

- `identifier`: `"xr_session_state"`
- `name`: `"XR Session State"`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"XrSessionState"`
- `srna`: `null`

### 2. actionmap — input

> Action map to use as a reference

- `identifier`: `"actionmap"`
- `name`: `"Action Map"`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"XrActionMap"`
- `srna`: `null`

### 3. result — output

> Added action map

- `identifier`: `"result"`
- `name`: `"Action Map"`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"XrActionMap"`
- `srna`: `null`

## Recorded type relationships

- [xr\_session\_state.fixed\_type → XrSessionState](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/XrSessionState.md) · [documented own members](../XrSessionState/INDEX.md)
- [actionmap.fixed\_type → XrActionMap](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/XrActionMap.md) · [documented own members](../XrActionMap/INDEX.md)
- [result.fixed\_type → XrActionMap](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/XrActionMap.md) · [documented own members](../XrActionMap/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `a40ed7469b5256d2bfd1f4dad4977eb1e67e9d2d126d7872ec6f5534cec3735d`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_xr.cc:1609](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_xr.cc#L1609) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_xr.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
