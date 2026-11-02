---
title: "bpy.types.FileAssetSelectParams"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.FileAssetSelectParams.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.FileAssetSelectParams

[Archive index](../INDEX.md) · [Subject route](../Subjects/Interface%20Editors%20and%20Input.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [FileAssetSelectParams](https://docs.blender.org/api/4.4/bpy.types.FileAssetSelectParams.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `FileAssetSelectParams`
- Python name exposed in `bpy.types`: `FileAssetSelectParams`
- RNA display name: Asset Select Parameters

Settings for the file selection in Asset Browser mode

## Structural relationships

RNA base: [FileSelectParams](FileSelectParams.md).

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_space.cc:7294](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_space.cc#L7294) · [preserved source](../Sources/source/blender/makesrna/intern/rna_space.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property asset_library_reference

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"ALL"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `ALL` | All Libraries | Show assets from all of the listed asset libraries | 2 |
| `LOCAL` | Current File | Show the assets currently available in this Blender session | 1 |
| `ESSENTIALS` | Essentials | Show the basic building blocks and utilities coming with Blender | 3 |
| `CUSTOM` | Custom | Show assets from the asset libraries configured in the Preferences | 100 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property catalog_id

The UUID of the catalog shown in the browser

- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `""`

### property filter_asset_id

Which asset types to show/hide, when browsing an asset library

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [FileAssetSelectIDFilter](FileAssetSelectIDFilter.md)

### property import_method

Determine how the asset will be imported

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"LINK"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `FOLLOW_PREFS` | Follow Preferences | Use the import method set in the Preferences for this asset library, don't override it for this Asset Browser | 3 |
| `LINK` | Link | Import the assets as linked data-block | 0 |
| `APPEND` | Append | Import the assets as copied data-block, with no link to the original asset data-block | 1 |
| `APPEND_REUSE` | Append (Reuse Data) | Import the assets as copied data-block while avoiding multiple copies of nested, typically heavy data. For example the textures of a material asset, or the mesh of an object asset, don't have to be copied every time this asset is imported. The instances of the asset share the data instead | 2 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

## Functions defined at this RNA level

No additional functions are defined at this RNA level. See inherited members below.

## Inherited member routes


Inherited properties:

- [FileSelectParams](FileSelectParams.md): `directory`, `display_size`, `display_size_discrete`, `display_type`, `filename`, `filter_glob`, `filter_id`, `filter_search`, `recursion_level`, `show_details_datetime`, `show_details_size`, `show_hidden`, `sort_method`, `title`, `use_filter`, `use_filter_asset_only`, `use_filter_backup`, `use_filter_blender`, `use_filter_blendid`, `use_filter_folder`, `use_filter_font`, `use_filter_image`, `use_filter_movie`, `use_filter_script`, `use_filter_sound`, `use_filter_text`, `use_filter_volume`, `use_library_browsing`, `use_sort_invert`.
No inherited functions are exposed in this snapshot.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of FileAssetSelectParams](../../../Capability%20Library/Blender%20Members/Types/FileAssetSelectParams/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
