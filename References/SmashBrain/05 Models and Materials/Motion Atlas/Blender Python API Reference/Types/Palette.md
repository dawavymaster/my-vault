---
title: "bpy.types.Palette"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.Palette.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.Palette

[Archive index](../INDEX.md) · [Subject route](../Subjects/Materials%20Images%20and%20Textures.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [Palette](https://docs.blender.org/api/4.4/bpy.types.Palette.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `Palette`
- Python name exposed in `bpy.types`: `Palette`
- RNA display name: Palette

_This type has no class-level description in the extracted RNA metadata; member documentation below is preserved._

## Structural relationships

RNA base: [ID](ID.md).

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_palette.cc:164](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_palette.cc#L164) · [preserved source](../Sources/source/blender/makesrna/intern/rna_palette.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property colors

_No description is exposed for this field in this RNA snapshot._

- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [PaletteColor](PaletteColor.md)
- Property collection/interface RNA (`srna`): [PaletteColors](PaletteColors.md)

## Functions defined at this RNA level

No additional functions are defined at this RNA level. See inherited members below.

## Inherited member routes


Inherited properties:

- [ID](ID.md): `asset_data`, `id_type`, `is_editable`, `is_embedded_data`, `is_evaluated`, `is_library_indirect`, `is_missing`, `is_runtime_data`, `library`, `library_weak_reference`, `name`, `name_full`, `original`, `override_library`, `preview`, `session_uid`, `tag`, `use_extra_user`, `use_fake_user`, `users`.

Inherited functions:

- [ID](ID.md): `animation_data_clear`, `animation_data_create`, `asset_clear`, `asset_generate_preview`, `asset_mark`, `copy`, `evaluated_get`, `make_local`, `override_create`, `override_hierarchy_create`, `preview_ensure`, `rename`, `update_tag`, `user_clear`, `user_of_id`, `user_remap`.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [BlendData](BlendData.md) — property `palettes`.
- [BlendDataPalettes](BlendDataPalettes.md) — function `new`.
- [BlendDataPalettes](BlendDataPalettes.md) — function `remove`.
- [Paint](Paint.md) — property `palette`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).
