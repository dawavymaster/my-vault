---
title: "bpy.types.ObjectLineArt.usage (property)"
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
symbol_key: "ObjectLineArt:property:usage"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "1f18726f98db4364a471a87cfff82782d419dab657d7a4d7b969fc73dbb88465"
source_json_path: "types.ObjectLineArt.own_properties[0]"
---

# bpy.types.ObjectLineArt.usage (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ObjectLineArt.md) · [Subject](../../Subjects/Scene%20Objects%20and%20Data%20Management.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> How to use this object in Line Art calculation

## Property metadata

- `identifier`: `"usage"`
- `name`: `"Usage"`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `"INHERIT"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| INHERIT | Inherit | Use settings from the parent collection | 0 |
| INCLUDE | Include | Generate feature lines for this object's data | 1 |
| OCCLUSION\_ONLY | Occlusion Only | Only use the object data to produce occlusion | 2 |
| EXCLUDE | Exclude | Don't use this object for Line Art rendering | 4 |
| INTERSECTION\_ONLY | Intersection Only | Only generate intersection lines for this collection | 8 |
| NO\_INTERSECTION | No Intersection | Include this object but do not generate intersection lines | 16 |
| FORCE\_INTERSECTION | Force Intersection | Generate intersection lines even with objects that disabled intersection | 32 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `1f18726f98db4364a471a87cfff82782d419dab657d7a4d7b969fc73dbb88465`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_object.cc:2727](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_object.cc#L2727) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_object.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
