---
title: "bpy.types.ShaderNodeBsdfHairPrincipled.parametrization (property)"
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
symbol_key: "ShaderNodeBsdfHairPrincipled:property:parametrization"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "1440eb683a3fd965262f14975a3dd1f17bc55c6b8e5885621c3fe7043ec936aa"
source_json_path: "types.ShaderNodeBsdfHairPrincipled.own_properties[1]"
---

# bpy.types.ShaderNodeBsdfHairPrincipled.parametrization (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ShaderNodeBsdfHairPrincipled.md) · [Subject](../../Subjects/Shader%20Nodes.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Select the shader's color parametrization

## Property metadata

- `identifier`: `"parametrization"`
- `name`: `"Color Parametrization"`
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
- `default`: `"COLOR"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| ABSORPTION | Absorption Coefficient | Directly set the absorption coefficient "sigma\_a" (this is not the most intuitive way to color hair) | 2 |
| MELANIN | Melanin Concentration | Define the melanin concentrations below to get the most realistic-looking hair (you can get the concentrations for different types of hair online) | 1 |
| COLOR | Direct Coloring | Choose the color of your preference, and the shader will approximate the absorption coefficient to render lookalike hair | 0 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `1440eb683a3fd965262f14975a3dd1f17bc55c6b8e5885621c3fe7043ec936aa`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

No literal owning-type declaration match was recorded. [Pinned source revision](https://github.com/blender/blender/tree/802179c51ccc68b776e7a2fad23503b961577013) and the snapshot provide provenance; no exact C++ member location is claimed.

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
