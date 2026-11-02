---
title: "bpy.types.FCurveModifiers.new (function)"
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
symbol_key: "FCurveModifiers:function:new"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "c7c4b6f6a615a2a26a82907a331dc4efe54d8095fa69bed1ed07fe572b57842d"
source_json_path: "types.FCurveModifiers.own_functions[0]"
---

# bpy.types.FCurveModifiers.new (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/FCurveModifiers.md) · [Subject](../../Subjects/Animation%20and%20Rigging.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Add a constraint to this object

## Function metadata

- `identifier`: `"new"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `false`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. fmodifier — output

> New fmodifier

- `identifier`: `"fmodifier"`
- `name`: `""`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"FModifier"`
- `srna`: `null`

### 2. type — input

> Constraint type to add

- `identifier`: `"type"`
- `name`: `""`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `"GENERATOR"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| NULL | Invalid |  | 0 |
| GENERATOR | Generator | Generate a curve using a factorized or expanded polynomial | 1 |
| FNGENERATOR | Built-In Function | Generate a curve using standard math functions such as sin and cos | 2 |
| ENVELOPE | Envelope | Reshape F-Curve values, e.g. change amplitude of movements | 3 |
| CYCLES | Cycles | Cyclic extend/repeat keyframe sequence | 4 |
| NOISE | Noise | Add pseudo-random noise on top of F-Curves | 5 |
| LIMITS | Limits | Restrict maximum and minimum values of F-Curve | 8 |
| STEPPED | Stepped Interpolation | Snap values to nearest grid step, e.g. for a stop-motion look | 9 |

## Recorded type relationships

- [fmodifier.fixed\_type → FModifier](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/FModifier.md) · [documented own members](../FModifier/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `c7c4b6f6a615a2a26a82907a331dc4efe54d8095fa69bed1ed07fe572b57842d`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_fcurve.cc:2360](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_fcurve.cc#L2360) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_fcurve.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
