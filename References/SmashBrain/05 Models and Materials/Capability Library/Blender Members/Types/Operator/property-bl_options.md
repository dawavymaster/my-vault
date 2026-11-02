---
title: "bpy.types.Operator.bl_options (property)"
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
symbol_key: "Operator:property:bl_options"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "0958014df930d3af9d450122e46654bac0a4c291aac733c473acbd66f376d9d1"
source_json_path: "types.Operator.own_properties[8]"
---

# bpy.types.Operator.bl\_options (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Operator.md) · [Subject](../../Subjects/Interface%20Editors%20and%20Input.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Options for this operator type

## Property metadata

- `identifier`: `"bl_options"`
- `name`: `"Options"`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `true`
- `is_animatable`: `true`
- `unit`: `"NONE"`
- `srna`: `null`
- `default_flag`: `["REGISTER"]`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| REGISTER | Register | Display in the info window and support the redo toolbar panel | 1 |
| UNDO | Undo | Push an undo event when the operator returns \`FINISHED\` (needed for operator redo, mandatory if the operator modifies Blender data) | 2 |
| UNDO\_GROUPED | Grouped Undo | Push a single undo event for repeated instances of this operator | 1024 |
| BLOCKING | Blocking | Block anything else from using the cursor | 4 |
| MACRO | Macro | Use to check if an operator is a macro | 8 |
| GRAB\_CURSOR | Grab Pointer | Use so the operator grabs the mouse focus, enables wrapping when continuous grab is enabled | 16 |
| GRAB\_CURSOR\_X | Grab Pointer X | Grab, only warping the X axis | 32 |
| GRAB\_CURSOR\_Y | Grab Pointer Y | Grab, only warping the Y axis | 64 |
| DEPENDS\_ON\_CURSOR | Depends on Cursor | The initial cursor location is used, when running from a menus or buttons the user is prompted to place the cursor before beginning the operation | 2048 |
| PRESET | Preset | Display a preset button with the operators settings | 128 |
| INTERNAL | Internal | Removes the operator from search results | 256 |
| MODAL\_PRIORITY | Modal Priority | Handle events before other modal operators without this option. Use with caution, do not modify data that other modal operators assume is unchanged during their operation. | 4096 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `0958014df930d3af9d450122e46654bac0a4c291aac733c473acbd66f376d9d1`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_wm.cc:2142](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_wm.cc#L2142) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_wm.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
