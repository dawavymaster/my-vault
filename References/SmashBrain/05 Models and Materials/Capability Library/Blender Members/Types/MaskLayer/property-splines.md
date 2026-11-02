---
title: "bpy.types.MaskLayer.splines (property)"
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
symbol_key: "MaskLayer:property:splines"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "52fe23a18f78f533f5d3c6dd8afbc6499e24cbac3b14f354418d97ddee5eb72b"
source_json_path: "types.MaskLayer.own_properties[1]"
---

# bpy.types.MaskLayer.splines (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/MaskLayer.md) · [Subject](../../Subjects/Video%20Audio%20and%20Tracking.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Collection of splines which defines this layer

## Property metadata

- `identifier`: `"splines"`
- `name`: `"Splines"`
- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"MaskSpline"`
- `srna`: `"MaskSplines"`

## Recorded type relationships

- [splines.fixed\_type → MaskSpline](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/MaskSpline.md) · [documented own members](../MaskSpline/INDEX.md)
- [splines.srna → MaskSplines](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/MaskSplines.md) · [documented own members](../MaskSplines/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `52fe23a18f78f533f5d3c6dd8afbc6499e24cbac3b14f354418d97ddee5eb72b`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_mask.cc:1003](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_mask.cc#L1003) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_mask.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
