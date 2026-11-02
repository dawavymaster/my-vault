---
title: "bpy.types.RenderPasses"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.RenderPasses.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.RenderPasses

[Archive index](../INDEX.md) · [Subject route](../Subjects/Rendering%20Camera%20and%20Lighting.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [RenderPasses](https://docs.blender.org/api/4.4/bpy.types.RenderPasses.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `RenderPasses`
- Python name exposed in `bpy.types`: `RenderPasses`
- RNA display name: Render Passes

Collection of render passes

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_render.cc:1114](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_render.cc#L1114) · [preserved source](../Sources/source/blender/makesrna/intern/rna_render.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.
No additional properties are defined at this RNA level. See inherited members below.

## Functions defined at this RNA level


### function find_by_type

Get the render pass for a given type and view

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter pass_type

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"COMBINED"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `COMBINED` | Combined |  | 1 |
| `Z` | Z |  | 2 |
| `SHADOW` | Shadow |  | 32 |
| `AO` | Ambient Occlusion |  | 64 |
| `POSITION` | Position |  | 128 |
| `NORMAL` | Normal |  | 256 |
| `VECTOR` | Vector |  | 512 |
| `OBJECT_INDEX` | Object Index |  | 2048 |
| `UV` | UV |  | 4096 |
| `MIST` | Mist |  | 16384 |
| `EMIT` | Emit |  | 65536 |
| `ENVIRONMENT` | Environment |  | 131072 |
| `MATERIAL_INDEX` | Material Index |  | 262144 |
| `DIFFUSE_DIRECT` | Diffuse Direct |  | 524288 |
| `DIFFUSE_INDIRECT` | Diffuse Indirect |  | 1048576 |
| `DIFFUSE_COLOR` | Diffuse Color |  | 2097152 |
| `GLOSSY_DIRECT` | Glossy Direct |  | 4194304 |
| `GLOSSY_INDIRECT` | Glossy Indirect |  | 8388608 |
| `GLOSSY_COLOR` | Glossy Color |  | 16777216 |
| `TRANSMISSION_DIRECT` | Transmission Direct |  | 33554432 |
| `TRANSMISSION_INDIRECT` | Transmission Indirect |  | 67108864 |
| `TRANSMISSION_COLOR` | Transmission Color |  | 134217728 |
| `SUBSURFACE_DIRECT` | Subsurface Direct |  | 268435456 |
| `SUBSURFACE_INDIRECT` | Subsurface Indirect |  | 536870912 |
| `SUBSURFACE_COLOR` | Subsurface Color |  | 1073741824 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

#### parameter view

Render view to get pass from

- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `""`

#### parameter render_pass

The matching render pass

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [RenderPass](RenderPass.md)

### function find_by_name

Get the render pass for a given name and view

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter name

_No description is exposed for this field in this RNA snapshot._

- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"Combined"`

#### parameter view

Render view to get pass from

- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `""`

#### parameter render_pass

The matching render pass

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [RenderPass](RenderPass.md)

## Inherited member routes

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [RenderLayer](RenderLayer.md) — property container/interface `passes`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of RenderPasses](../../../Capability%20Library/Blender%20Members/Types/RenderPasses/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
