---
title: "bpy.types.MetaStrip.sequences (property)"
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
symbol_key: "MetaStrip:property:sequences"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "84ef9c5fc71b0f60c7a0955f88c206a152d0b4f26eac6204e54af58689d60a07"
source_json_path: "types.MetaStrip.own_properties[0]"
---

# bpy.types.MetaStrip.sequences (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/MetaStrip.md) · [Subject](../../Subjects/Mesh%20and%20Geometry%20Data.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> (Deprecated: Replaced by '.strips') Strips nested in meta strip

## Property metadata

- `identifier`: `"sequences"`
- `name`: `"Strips"`
- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"Strip"`
- `srna`: `"StripsMeta"`

## Recorded type relationships

- [sequences.fixed\_type → Strip](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Strip.md) · [documented own members](../Strip/INDEX.md)
- [sequences.srna → StripsMeta](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/StripsMeta.md) · [documented own members](../StripsMeta/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `84ef9c5fc71b0f60c7a0955f88c206a152d0b4f26eac6204e54af58689d60a07`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_sequencer.cc:2820](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_sequencer.cc#L2820) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_sequencer.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
