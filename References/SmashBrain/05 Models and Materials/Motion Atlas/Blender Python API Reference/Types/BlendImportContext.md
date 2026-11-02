---
title: "bpy.types.BlendImportContext"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.BlendImportContext.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.BlendImportContext

[Archive index](../INDEX.md) · [Subject route](../Subjects/RNA%20Collections%20and%20Supporting%20Types.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [BlendImportContext](https://docs.blender.org/api/4.4/bpy.types.BlendImportContext.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `BlendImportContext`
- Python name exposed in `bpy.types`: `BlendImportContext`
- RNA display name: Blendfile Import Context

Contextual data for a blendfile library/linked-data related operation. Currently only exposed as read-only data for the pre/post blendimport handlers

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_blendfile_import.cc:437](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_blendfile_import.cc#L437) · [preserved source](../Sources/source/blender/makesrna/intern/rna_blendfile_import.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property import_items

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
- Referenced RNA type: [BlendImportContextItem](BlendImportContextItem.md)
- Property collection/interface RNA (`srna`): [BlendImportContextItems](https://docs.blender.org/api/4.4/bpy.types.BlendImportContextItems.html) (not archived as a standalone type)

### property options

Options for this blendfile import operation

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `true`
- `is_animatable`: `true`
- `default_flag`: `["LINK"]`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `LINK` |  | Only link data, instead of appending it | 4 |
| `MAKE_PATHS_RELATIVE` |  | Make paths of used library blendfiles relative to current blendfile | 2 |
| `USE_PLACEHOLDERS` |  | Generate a placeholder (empty ID) if not found in any library files | 65536 |
| `FORCE_INDIRECT` |  | Force loaded ID to be tagged as indirectly linked (used in reload context only) | 131072 |
| `APPEND_SET_FAKEUSER` |  | Set fake user on appended IDs | 524288 |
| `APPEND_RECURSIVE` |  | Append (make local) also indirect dependencies of appended IDs coming from other libraries. NOTE: All IDs (including indirectly linked ones) coming from the same initial library are always made local | 1048576 |
| `APPEND_LOCAL_ID_REUSE` |  | Try to re-use previously appended matching IDs when appending them again, instead of creating local duplicates | 2097152 |
| `APPEND_ASSET_DATA_CLEAR` |  | Clear the asset data on append (it is always kept for linked data) | 4194304 |
| `SELECT_OBJECTS` |  | Automatically select imported objects | 16 |
| `USE_ACTIVE_COLLECTION` |  | Use the active Collection of the current View Layer to instantiate imported collections and objects | 32 |
| `OBDATA_INSTANCE` |  | Instantiate object data IDs (i.e. create objects for them if needed) | 16777216 |
| `COLLECTION_INSTANCE` |  | Instantiate collections as empties, instead of linking them into the current view layer | 33554432 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property process_stage

Current stage of the import process

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"INIT"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `INIT` |  | Blendfile import context has been initialized and filled with a list of items to import, no data has been linked or appended yet | 0 |
| `DONE` |  | All data has been imported and is available in the list of ``import_items`` | 4 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

## Functions defined at this RNA level

No additional functions are defined at this RNA level. See inherited members below.

## Inherited member routes

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of BlendImportContext](../../../Capability%20Library/Blender%20Members/Types/BlendImportContext/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
