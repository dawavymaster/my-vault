---
title: "bpy.types.ActionChannelbag.fcurves (property)"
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
symbol_key: "ActionChannelbag:property:fcurves"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "c60762c81b41670c01748a0c1cf52e3b254d0efd5b8dbda2bbf865dad962ddbc"
source_json_path: "types.ActionChannelbag.own_properties[2]"
---

# bpy.types.ActionChannelbag.fcurves (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ActionChannelbag.md) · [Subject](../../Subjects/Animation%20and%20Rigging.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> The individual F-Curves that animate the slot

## Property metadata

- `identifier`: `"fcurves"`
- `name`: `"F-Curves"`
- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"FCurve"`
- `srna`: `"ActionChannelbagFCurves"`

## Recorded type relationships

- [fcurves.fixed\_type → FCurve](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/FCurve.md) · [documented own members](../FCurve/INDEX.md)
- [fcurves.srna → ActionChannelbagFCurves](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ActionChannelbagFCurves.md) · [documented own members](../ActionChannelbagFCurves/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `c60762c81b41670c01748a0c1cf52e3b254d0efd5b8dbda2bbf865dad962ddbc`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_action.cc:2568](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_action.cc#L2568) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_action.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
