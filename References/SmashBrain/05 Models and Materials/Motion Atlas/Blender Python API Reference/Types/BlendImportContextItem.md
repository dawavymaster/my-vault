---
title: "bpy.types.BlendImportContextItem"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.BlendImportContextItem.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.BlendImportContextItem

[Archive index](../INDEX.md) · [Subject route](../Subjects/RNA%20Collections%20and%20Supporting%20Types.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [BlendImportContextItem](https://docs.blender.org/api/4.4/bpy.types.BlendImportContextItem.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `BlendImportContextItem`
- Python name exposed in `bpy.types`: `BlendImportContextItem`
- RNA display name: Blendfile Import Context Item

An item (representing a data-block) in a BlendImportContext data. Currently only exposed as read-only data for the pre/post linking handlers

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_blendfile_import.cc:279](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_blendfile_import.cc#L279) · [preserved source](../Sources/source/blender/makesrna/intern/rna_blendfile_import.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property name

ID name of the item

- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `""`

### property id_type

ID type of the item

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"ACTION"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `ACTION` | Action |  | 17217 |
| `ARMATURE` | Armature |  | 21057 |
| `BRUSH` | Brush |  | 21058 |
| `CACHEFILE` | Cache File |  | 17987 |
| `CAMERA` | Camera |  | 16707 |
| `COLLECTION` | Collection |  | 21063 |
| `CURVE` | Curve |  | 21827 |
| `CURVES` | Curves |  | 22083 |
| `FONT` | Font |  | 18006 |
| `GREASEPENCIL` | Grease Pencil |  | 17479 |
| `GREASEPENCIL_V3` | Grease Pencil v3 |  | 20551 |
| `IMAGE` | Image |  | 19785 |
| `KEY` | Key |  | 17739 |
| `LATTICE` | Lattice |  | 21580 |
| `LIBRARY` | Library |  | 18764 |
| `LIGHT` | Light |  | 16716 |
| `LIGHT_PROBE` | Light Probe |  | 20556 |
| `LINESTYLE` | Line Style |  | 21324 |
| `MASK` | Mask |  | 21325 |
| `MATERIAL` | Material |  | 16717 |
| `MESH` | Mesh |  | 17741 |
| `META` | Metaball |  | 16973 |
| `MOVIECLIP` | Movie Clip |  | 17229 |
| `NODETREE` | Node Tree |  | 21582 |
| `OBJECT` | Object |  | 16975 |
| `PAINTCURVE` | Paint Curve |  | 17232 |
| `PALETTE` | Palette |  | 19536 |
| `PARTICLE` | Particle |  | 16720 |
| `POINTCLOUD` | Point Cloud |  | 21584 |
| `SCENE` | Scene |  | 17235 |
| `SCREEN` | Screen |  | 21075 |
| `SOUND` | Sound |  | 20307 |
| `SPEAKER` | Speaker |  | 19283 |
| `TEXT` | Text |  | 22612 |
| `TEXTURE` | Texture |  | 17748 |
| `VOLUME` | Volume |  | 20310 |
| `WINDOWMANAGER` | Window Manager |  | 19799 |
| `WORKSPACE` | Workspace |  | 21335 |
| `WORLD` | World |  | 20311 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property source_libraries

List of libraries to search and import that ID from. The ID will be imported from the first file in that list that contains it

- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [BlendImportContextLibrary](BlendImportContextLibrary.md)
- Property collection/interface RNA (`srna`): [BlendImportContextLibraries](https://docs.blender.org/api/4.4/bpy.types.BlendImportContextLibraries.html) (not archived as a standalone type)

### property append_action

How this item has been handled by the append operation. Only set if the data has been appended

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"UNSET"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `UNSET` |  | Not yet defined | 0 |
| `KEEP_LINKED` |  | ID has been kept linked | 1 |
| `REUSE_LOCAL` |  | An existing matching local ID has been re-used | 2 |
| `MAKE_LOCAL` |  | The newly linked ID has been made local | 3 |
| `COPY_LOCAL` |  | The linked ID had other unrelated usages, so it has been duplicated into a local copy | 4 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property import_info

Various status info about an item after it has been imported

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `true`
- `is_animatable`: `true`
- `default_flag`: `["INDIRECT_USAGE"]`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `INDIRECT_USAGE` |  | That item was added for an indirectly imported ID, as a dependency of another data-block | 1 |
| `LIBOVERRIDE_DEPENDENCY` |  | That item represents an ID also used as liboverride dependency (either directly, as a liboverride reference, or indirectly, as data used by a liboverride reference). It should never be directly made local. Mutually exclusive with `LIBOVERRIDE_DEPENDENCY_ONLY` | 2 |
| `LIBOVERRIDE_DEPENDENCY_ONLY` |  | That item represents an ID only used as liboverride dependency (either directly or indirectly, see `LIBOVERRIDE_DEPENDENCY` for precisions). It should not be considered during the 'make local' (append) process, and remain purely linked data. Mutually exclusive with `LIBOVERRIDE_DEPENDENCY` | 4 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property id

The imported ID. None until it has been linked or appended. May be the same as ``reusable_local_id`` when appended

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [ID](ID.md)

### property source_library

Library ID representing the blendfile from which the ID was imported. None until the ID has been linked or appended

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Library](Library.md)

### property library_override_id

The library override of the linked ID. None until it has been created

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [ID](ID.md)

### property reusable_local_id

The already existing local ID that may be reused in append & reuse case. None until it has been found

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [ID](ID.md)

## Functions defined at this RNA level

No additional functions are defined at this RNA level. See inherited members below.

## Inherited member routes

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [BlendImportContext](BlendImportContext.md) — property `import_items`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of BlendImportContextItem](../../../Capability%20Library/Blender%20Members/Types/BlendImportContextItem/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
