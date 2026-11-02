---
title: "bpy.types.PreferencesEdit.keyframe_new_interpolation_type (property)"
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
symbol_key: "PreferencesEdit:property:keyframe_new_interpolation_type"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "8f843f9acc11f7b63098c1015eb3de993217202d46a45563dca81c358c812d61"
source_json_path: "types.PreferencesEdit.own_properties[19]"
---

# bpy.types.PreferencesEdit.keyframe\_new\_interpolation\_type (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/PreferencesEdit.md) · [Subject](../../Subjects/Interface%20Editors%20and%20Input.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Interpolation mode used for first keyframe on newly added F-Curves (subsequent keyframes take interpolation from preceding keyframe)

## Property metadata

- `identifier`: `"keyframe_new_interpolation_type"`
- `name`: `"New Interpolation Type"`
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
- `default`: `"BEZIER"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| CONSTANT | Constant | No interpolation, value of A gets held until B is encountered | 0 |
| LINEAR | Linear | Straight-line interpolation between A and B (i.e. no ease in/out) | 1 |
| BEZIER | Bézier | Smooth interpolation between A and B, with some control over curve shape | 2 |
| SINE | Sinusoidal | Sinusoidal easing (weakest, almost linear but with a slight curvature) | 12 |
| QUAD | Quadratic | Quadratic easing | 9 |
| CUBIC | Cubic | Cubic easing | 6 |
| QUART | Quartic | Quartic easing | 10 |
| QUINT | Quintic | Quintic easing | 11 |
| EXPO | Exponential | Exponential easing (dramatic) | 8 |
| CIRC | Circular | Circular easing (strongest and most dynamic) | 5 |
| BACK | Back | Cubic easing with overshoot and settle | 3 |
| BOUNCE | Bounce | Exponentially decaying parabolic bounce, like when objects collide | 4 |
| ELASTIC | Elastic | Exponentially decaying sine wave, like an elastic band | 7 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `8f843f9acc11f7b63098c1015eb3de993217202d46a45563dca81c358c812d61`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_userdef.cc:5632](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_userdef.cc#L5632) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_userdef.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
