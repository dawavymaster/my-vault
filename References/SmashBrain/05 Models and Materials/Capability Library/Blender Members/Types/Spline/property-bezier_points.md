---
title: "bpy.types.Spline.bezier_points (property)"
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
symbol_key: "Spline:property:bezier_points"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "f7fe6e3a26e70d728764c633df56daf084c16336e282e5f3ebc42659de896b03"
source_json_path: "types.Spline.own_properties[1]"
---

# bpy.types.Spline.bezier\_points (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Spline.md) · [Subject](../../Subjects/Mesh%20and%20Geometry%20Data.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Collection of points for Bézier curves only

## Property metadata

- `identifier`: `"bezier_points"`
- `name`: `"Bézier Points"`
- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"BezierSplinePoint"`
- `srna`: `"SplineBezierPoints"`

## Recorded type relationships

- [bezier\_points.fixed\_type → BezierSplinePoint](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/BezierSplinePoint.md) · [documented own members](../BezierSplinePoint/INDEX.md)
- [bezier\_points.srna → SplineBezierPoints](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/SplineBezierPoints.md) · [documented own members](../SplineBezierPoints/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `f7fe6e3a26e70d728764c633df56daf084c16336e282e5f3ebc42659de896b03`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_curve.cc:1957](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_curve.cc#L1957) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_curve.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
