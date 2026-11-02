---
title: "bpy.types.ShaderNodeVolumeScatter.phase (property)"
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
symbol_key: "ShaderNodeVolumeScatter:property:phase"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "30fcc9546c5d953c84ae9e89f17af2f1533926bfffc7c153cd9a2a76dbaef113"
source_json_path: "types.ShaderNodeVolumeScatter.own_properties[0]"
---

# bpy.types.ShaderNodeVolumeScatter.phase (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ShaderNodeVolumeScatter.md) · [Subject](../../Subjects/Shader%20Nodes.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Phase function for the scattered light

## Property metadata

- `identifier`: `"phase"`
- `name`: `"Phase"`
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
- `default`: `"HENYEY_GREENSTEIN"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| HENYEY\_GREENSTEIN | Henyey-Greenstein | Henyey-Greenstein, default phase function for the scattering of light | 0 |
| FOURNIER\_FORAND | Fournier-Forand | Fournier-Forand phase function, used for the scattering of light in underwater environments | 1 |
| DRAINE | Draine | Draine phase functions, mostly used for the scattering of light in interstellar dust | 2 |
| RAYLEIGH | Rayleigh | Rayleigh phase function, mostly used for particles smaller than the wavelength of light, such as scattering of sunlight in earth's atmosphere | 3 |
| MIE | Mie | Approximation of Mie scattering in water droplets, used for scattering in clouds and fog | 4 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `30fcc9546c5d953c84ae9e89f17af2f1533926bfffc7c153cd9a2a76dbaef113`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

No literal owning-type declaration match was recorded. [Pinned source revision](https://github.com/blender/blender/tree/802179c51ccc68b776e7a2fad23503b961577013) and the snapshot provide provenance; no exact C++ member location is claimed.

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
