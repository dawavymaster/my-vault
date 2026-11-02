---
title: "bpy.types.FunctionNodeFloatToInt.rounding_mode (property)"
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
symbol_key: "FunctionNodeFloatToInt:property:rounding_mode"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "8542776baa7ec1d991824524c32fd5092e5775a6960ca76fbe9ec0f1b02e37eb"
source_json_path: "types.FunctionNodeFloatToInt.own_properties[0]"
---

# bpy.types.FunctionNodeFloatToInt.rounding\_mode (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/FunctionNodeFloatToInt.md) · [Subject](../../Subjects/RNA%20Collections%20and%20Supporting%20Types.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Method used to convert the float to an integer

## Property metadata

- `identifier`: `"rounding_mode"`
- `name`: `"Rounding Mode"`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `"ROUND"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| ROUND | Round | Round the float up or down to the nearest integer | 0 |
| FLOOR | Floor | Round the float down to the next smallest integer | 1 |
| CEILING | Ceiling | Round the float up to the next largest integer | 2 |
| TRUNCATE | Truncate | Round the float to the closest integer in the direction of zero (floor if positive; ceiling if negative) | 3 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `8542776baa7ec1d991824524c32fd5092e5775a6960ca76fbe9ec0f1b02e37eb`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

No literal owning-type declaration match was recorded. [Pinned source revision](https://github.com/blender/blender/tree/802179c51ccc68b776e7a2fad23503b961577013) and the snapshot provide provenance; no exact C++ member location is claimed.

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
