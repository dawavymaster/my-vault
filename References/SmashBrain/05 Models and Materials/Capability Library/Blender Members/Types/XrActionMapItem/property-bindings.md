---
title: "bpy.types.XrActionMapItem.bindings (property)"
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
symbol_key: "XrActionMapItem:property:bindings"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "8e8f45973a8c013b894d1d9d179c2b16405274ed826f8e6fec13c94d4c3da762"
source_json_path: "types.XrActionMapItem.own_properties[16]"
---

# bpy.types.XrActionMapItem.bindings (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/XrActionMapItem.md) · [Subject](../../Subjects/RNA%20Collections%20and%20Supporting%20Types.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Bindings for the action map item, mapping the action to an XR input

## Property metadata

- `identifier`: `"bindings"`
- `name`: `"Bindings"`
- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"XrActionMapBinding"`
- `srna`: `"XrActionMapBindings"`

## Recorded type relationships

- [bindings.fixed\_type → XrActionMapBinding](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/XrActionMapBinding.md) · [documented own members](../XrActionMapBinding/INDEX.md)
- [bindings.srna → XrActionMapBindings](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/XrActionMapBindings.md) · [documented own members](../XrActionMapBindings/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `8e8f45973a8c013b894d1d9d179c2b16405274ed826f8e6fec13c94d4c3da762`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_xr.cc:1703](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_xr.cc#L1703) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_xr.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
