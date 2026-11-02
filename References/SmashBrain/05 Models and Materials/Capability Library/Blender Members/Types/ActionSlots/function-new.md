---
title: "bpy.types.ActionSlots.new (function)"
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
symbol_key: "ActionSlots:function:new"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "b99f464ab802b42d2e0a75c7977bb7179f579aeb6da6f0250129a22a5a39e6e6"
source_json_path: "types.ActionSlots.own_functions[0]"
---

# bpy.types.ActionSlots.new (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ActionSlots.md) · [Subject](../../Subjects/Animation%20and%20Rigging.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Add a slot to the Action

## Function metadata

- `identifier`: `"new"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `false`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. id\_type — input

> The data-block type that the slot is intended for. This is combined with the slot name to create the slot's unique identifier, and is also used to limit (on a best-effort basis) which data-blocks the slot can be assigned to.

- `identifier`: `"id_type"`
- `name`: `"Data-block Type"`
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
- `default`: `"OBJECT"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| ACTION | Action |  | 17217 |
| ARMATURE | Armature |  | 21057 |
| BRUSH | Brush |  | 21058 |
| CACHEFILE | Cache File |  | 17987 |
| CAMERA | Camera |  | 16707 |
| COLLECTION | Collection |  | 21063 |
| CURVE | Curve |  | 21827 |
| CURVES | Curves |  | 22083 |
| FONT | Font |  | 18006 |
| GREASEPENCIL | Grease Pencil |  | 17479 |
| GREASEPENCIL\_V3 | Grease Pencil v3 |  | 20551 |
| IMAGE | Image |  | 19785 |
| KEY | Key |  | 17739 |
| LATTICE | Lattice |  | 21580 |
| LIBRARY | Library |  | 18764 |
| LIGHT | Light |  | 16716 |
| LIGHT\_PROBE | Light Probe |  | 20556 |
| LINESTYLE | Line Style |  | 21324 |
| MASK | Mask |  | 21325 |
| MATERIAL | Material |  | 16717 |
| MESH | Mesh |  | 17741 |
| META | Metaball |  | 16973 |
| MOVIECLIP | Movie Clip |  | 17229 |
| NODETREE | Node Tree |  | 21582 |
| OBJECT | Object |  | 16975 |
| PAINTCURVE | Paint Curve |  | 17232 |
| PALETTE | Palette |  | 19536 |
| PARTICLE | Particle |  | 16720 |
| POINTCLOUD | Point Cloud |  | 21584 |
| SCENE | Scene |  | 17235 |
| SCREEN | Screen |  | 21075 |
| SOUND | Sound |  | 20307 |
| SPEAKER | Speaker |  | 19283 |
| TEXT | Text |  | 22612 |
| TEXTURE | Texture |  | 17748 |
| VOLUME | Volume |  | 20310 |
| WINDOWMANAGER | Window Manager |  | 19799 |
| WORKSPACE | Workspace |  | 21335 |
| WORLD | World |  | 20311 |

### 2. name — input

> Name of the slot. This will be made unique within the Action among slots of the same type

- `identifier`: `"name"`
- `name`: `"Name"`
- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `""`

### 3. slot — output

> Newly created action slot

- `identifier`: `"slot"`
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
- `fixed_type`: `"ActionSlot"`
- `srna`: `null`

## Recorded type relationships

- [slot.fixed\_type → ActionSlot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ActionSlot.md) · [documented own members](../ActionSlot/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `b99f464ab802b42d2e0a75c7977bb7179f579aeb6da6f0250129a22a5a39e6e6`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_action.cc:2021](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_action.cc#L2021) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_action.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
