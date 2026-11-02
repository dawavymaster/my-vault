---
title: "bpy.types.FluidDomainSettings.guide_source (property)"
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
symbol_key: "FluidDomainSettings:property:guide_source"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "ee0dd630bf6d6ec9977b7cf6ea7d26fb677987ee4efc934a82f8367817ee1b48"
source_json_path: "types.FluidDomainSettings.own_properties[97]"
---

# bpy.types.FluidDomainSettings.guide\_source (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/FluidDomainSettings.md) · [Subject](../../Subjects/Physics%20and%20Simulation.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Choose where to get guiding velocities from

## Property metadata

- `identifier`: `"guide_source"`
- `name`: `"Guiding source"`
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
- `default`: `"DOMAIN"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| DOMAIN | Domain | Use a fluid domain for guiding (domain needs to be baked already so that velocities can be extracted). Guiding domain can be of any type (i.e. gas or liquid). | 0 |
| EFFECTOR | Effector | Use guiding (effector) objects to create fluid guiding (guiding objects should be animated and baked once set up completely) | 1 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `ee0dd630bf6d6ec9977b7cf6ea7d26fb677987ee4efc934a82f8367817ee1b48`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_fluid.cc:1447](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_fluid.cc#L1447) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_fluid.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
