---
title: "bpy.types.BlendTexture"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.BlendTexture.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.BlendTexture

[Archive index](../INDEX.md) · [Subject route](../Subjects/RNA%20Collections%20and%20Supporting%20Types.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [BlendTexture](https://docs.blender.org/api/4.4/bpy.types.BlendTexture.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `BlendTexture`
- Python name exposed in `bpy.types`: `BlendTexture`
- RNA display name: Blend Texture

Procedural color blending texture

## Structural relationships

RNA base: [Texture](Texture.md).

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_texture.cc:1062](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_texture.cc#L1062) · [preserved source](../Sources/source/blender/makesrna/intern/rna_texture.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property progression

Style of the color blending

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"LINEAR"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `LINEAR` | Linear | Create a linear progression | 0 |
| `QUADRATIC` | Quadratic | Create a quadratic progression | 1 |
| `EASING` | Easing | Create a progression easing from one step to the next | 2 |
| `DIAGONAL` | Diagonal | Create a diagonal progression | 3 |
| `SPHERICAL` | Spherical | Create a spherical progression | 4 |
| `QUADRATIC_SPHERE` | Quadratic Sphere | Create a quadratic progression in the shape of a sphere | 5 |
| `RADIAL` | Radial | Create a radial progression | 6 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property use_flip_axis

Flip the texture's X and Y axis

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"HORIZONTAL"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `HORIZONTAL` | Horizontal | No flipping | 0 |
| `VERTICAL` | Vertical | Flip the texture's X and Y axis | 2 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

## Functions defined at this RNA level

No additional functions are defined at this RNA level. See inherited members below.

## Inherited member routes


Inherited properties:

- [Texture](Texture.md): `animation_data`, `color_ramp`, `contrast`, `factor_blue`, `factor_green`, `factor_red`, `intensity`, `node_tree`, `saturation`, `type`, `use_clamp`, `use_color_ramp`, `use_nodes`, `use_preview_alpha`.
- [ID](ID.md): `asset_data`, `id_type`, `is_editable`, `is_embedded_data`, `is_evaluated`, `is_library_indirect`, `is_missing`, `is_runtime_data`, `library`, `library_weak_reference`, `name`, `name_full`, `original`, `override_library`, `preview`, `session_uid`, `tag`, `use_extra_user`, `use_fake_user`, `users`.

Inherited functions:

- [ID](ID.md): `animation_data_clear`, `animation_data_create`, `asset_clear`, `asset_generate_preview`, `asset_mark`, `copy`, `evaluated_get`, `make_local`, `override_create`, `override_hierarchy_create`, `preview_ensure`, `rename`, `update_tag`, `user_clear`, `user_of_id`, `user_remap`.
- [Texture](Texture.md): `evaluate`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of BlendTexture](../../../Capability%20Library/Blender%20Members/Types/BlendTexture/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
