---
title: "bpy.types.FModifierEnvelopeControlPoints.remove (function)"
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
symbol_key: "FModifierEnvelopeControlPoints:function:remove"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "ac0e55df0d93482aeecedee325a9b5da785daf14a95220b363d521578ae39f51"
source_json_path: "types.FModifierEnvelopeControlPoints.own_functions[1]"
---

# bpy.types.FModifierEnvelopeControlPoints.remove (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/FModifierEnvelopeControlPoints.md) · [Subject](../../Subjects/RNA%20Collections%20and%20Supporting%20Types.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Remove a control-point from an FModifierEnvelope

## Function metadata

- `identifier`: `"remove"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `false`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. point — input

> Control-point to remove

- `identifier`: `"point"`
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
- `fixed_type`: `"FModifierEnvelopeControlPoint"`
- `srna`: `null`

## Recorded type relationships

- [point.fixed\_type → FModifierEnvelopeControlPoint](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/FModifierEnvelopeControlPoint.md) · [documented own members](../FModifierEnvelopeControlPoint/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `ac0e55df0d93482aeecedee325a9b5da785daf14a95220b363d521578ae39f51`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_fcurve.cc:1407](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_fcurve.cc#L1407) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_fcurve.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
