---
title: "bpy.types.ShaderNodeBsdfHairPrincipled.model (property)"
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
symbol_key: "ShaderNodeBsdfHairPrincipled:property:model"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "e20a58b904cd9a492d6226519d21a465ada0cb5c7912d81e9c09773ceebee5da"
source_json_path: "types.ShaderNodeBsdfHairPrincipled.own_properties[0]"
---

# bpy.types.ShaderNodeBsdfHairPrincipled.model (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ShaderNodeBsdfHairPrincipled.md) · [Subject](../../Subjects/Shader%20Nodes.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Select from Chiang or Huang model

## Property metadata

- `identifier`: `"model"`
- `name`: `"Scattering model"`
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
- `default`: `"HUANG"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| CHIANG | Chiang | Near-field hair scattering model by Chiang et al. 2016, suitable for close-up looks, but is more noisy when viewing from a distance. | 0 |
| HUANG | Huang | Multi-scale hair scattering model by Huang et al. 2022, suitable for viewing both up close and from a distance, supports elliptical cross-sections and has more precise highlight in forward scattering directions. | 1 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `e20a58b904cd9a492d6226519d21a465ada0cb5c7912d81e9c09773ceebee5da`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

No literal owning-type declaration match was recorded. [Pinned source revision](https://github.com/blender/blender/tree/802179c51ccc68b776e7a2fad23503b961577013) and the snapshot provide provenance; no exact C++ member location is claimed.

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
