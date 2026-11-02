---
title: "bpy.types.Action.pose_markers (property)"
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
symbol_key: "Action:property:pose_markers"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "d29ede6d7cec4065fbb156a7a92ca73225b3416e6681ff24d5ff2519428779b3"
source_json_path: "types.Action.own_properties[5]"
---

# bpy.types.Action.pose\_markers (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Action.md) · [Subject](../../Subjects/Animation%20and%20Rigging.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Markers specific to this action, for labeling poses

## Property metadata

- `identifier`: `"pose_markers"`
- `name`: `"Pose Markers"`
- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"TimelineMarker"`
- `srna`: `"ActionPoseMarkers"`

## Recorded type relationships

- [pose\_markers.fixed\_type → TimelineMarker](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/TimelineMarker.md) · [documented own members](../TimelineMarker/INDEX.md)
- [pose\_markers.srna → ActionPoseMarkers](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ActionPoseMarkers.md) · [documented own members](../ActionPoseMarkers/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `d29ede6d7cec4065fbb156a7a92ca73225b3416e6681ff24d5ff2519428779b3`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_action.cc:2903](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_action.cc#L2903) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_action.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
