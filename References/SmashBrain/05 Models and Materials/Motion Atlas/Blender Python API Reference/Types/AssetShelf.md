---
title: "bpy.types.AssetShelf"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.AssetShelf.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.AssetShelf

[Archive index](../INDEX.md) · [Subject route](../Subjects/Scene%20Objects%20and%20Data%20Management.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [AssetShelf](https://docs.blender.org/api/4.4/bpy.types.AssetShelf.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `AssetShelf`
- Python name exposed in `bpy.types`: `AssetShelf`
- RNA display name: Asset Shelf

Regions for quick access to assets

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_ui.cc:2314](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_ui.cc#L2314) · [preserved source](../Sources/source/blender/makesrna/intern/rna_ui.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property bl_idname

If this is set, the asset gets a custom ID, otherwise it takes the name of the class used to define the asset (for example, if the class name is "OBJECT_AST_hello", and bl_idname is not set by the script, then bl_idname = "OBJECT_AST_hello")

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

### property bl_space_type

The space where the asset shelf is going to be used in

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"EMPTY"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `EMPTY` | Empty |  | 0 |
| `VIEW_3D` | 3D Viewport | Manipulate objects in a 3D environment | 1 |
| `IMAGE_EDITOR` | UV/Image Editor | View and edit images and UV Maps | 6 |
| `NODE_EDITOR` | Node Editor | Editor for node-based shading and compositing tools | 16 |
| `SEQUENCE_EDITOR` | Video Sequencer | Video editing tools | 8 |
| `CLIP_EDITOR` | Movie Clip Editor | Motion tracking tools | 20 |
| `DOPESHEET_EDITOR` | Dope Sheet | Adjust timing of keyframes | 12 |
| `GRAPH_EDITOR` | Graph Editor | Edit drivers and keyframe interpolation | 2 |
| `NLA_EDITOR` | Nonlinear Animation | Combine and layer Actions | 13 |
| `TEXT_EDITOR` | Text Editor | Edit scripts and in-file documentation | 9 |
| `CONSOLE` | Python Console | Interactive programmatic console for advanced editing and script development | 18 |
| `INFO` | Info | Log of operations, warnings and error messages | 7 |
| `TOPBAR` | Top Bar | Global bar at the top of the screen for global per-window settings | 21 |
| `STATUSBAR` | Status Bar | Global bar at the bottom of the screen for general status information | 22 |
| `OUTLINER` | Outliner | Overview of scene graph and all available data-blocks | 3 |
| `PROPERTIES` | Properties | Edit properties of active object and related data-blocks | 4 |
| `FILE_BROWSER` | File Browser | Browse for files and assets | 5 |
| `SPREADSHEET` | Spreadsheet | Explore geometry data in a table | 23 |
| `PREFERENCES` | Preferences | Edit persistent configuration settings | 19 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property bl_options

Options for this asset shelf type

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `true`
- `is_animatable`: `true`
- `default_flag`: `["NO_ASSET_DRAG"]`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `NO_ASSET_DRAG` | No Asset Dragging | Disable the default asset dragging on drag events. Useful for implementing custom dragging via custom key-map items. | 1 |
| `DEFAULT_VISIBLE` | Visible by Default | Unhide the asset shelf when it's available for the first time, otherwise it will be hidden | 2 |
| `STORE_ENABLED_CATALOGS_IN_PREFERENCES` | Store Enabled Catalogs in Preferences | Store the shelf's enabled catalogs in the preferences rather than the local asset shelf settings | 4 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property bl_activate_operator

Operator to call when activating an item with asset reference properties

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

### property bl_default_preview_size

Default size of the asset preview thumbnails in pixels

- `type`: `"INT"`
- `subtype`: `"UNSIGNED"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `32`
- `hard_max`: `256`
- `soft_min`: `32`
- `soft_max`: `256`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

### property asset_library_reference

Choose the asset library to display assets from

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

### property show_names

Show the asset name together with the preview. Otherwise only the preview will be visible.

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property preview_size

Size of the asset preview thumbnails in pixels

- `type`: `"INT"`
- `subtype`: `"UNSIGNED"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `32`
- `hard_max`: `256`
- `soft_min`: `32`
- `soft_max`: `256`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

### property search_filter

Filter assets by name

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

## Functions defined at this RNA level


### function poll

If this method returns a non-null output, the asset shelf will be visible

RNA flags: `use_self=false`, `use_self_type=false`, `is_registered=true`, `is_registered_optional=true`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter visible

_No description is exposed for this field in this RNA snapshot._

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

#### parameter context

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Context](Context.md)

### function asset_poll

Determine if an asset should be visible in the asset shelf. If this method returns a non-null output, the asset will be visible.

RNA flags: `use_self=false`, `use_self_type=false`, `is_registered=true`, `is_registered_optional=true`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter visible

_No description is exposed for this field in this RNA snapshot._

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

#### parameter asset

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [AssetRepresentation](AssetRepresentation.md)

### function get_active_asset

Return a reference to the asset that should be highlighted as active in the asset shelf

RNA flags: `use_self=false`, `use_self_type=false`, `is_registered=true`, `is_registered_optional=true`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter asset_reference

The weak reference to the asset to be hightlighted as active, or None

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [AssetWeakReference](AssetWeakReference.md)

### function draw_context_menu

Draw UI elements into the context menu UI layout displayed on right click

RNA flags: `use_self=false`, `use_self_type=false`, `is_registered=true`, `is_registered_optional=true`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter context

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Context](Context.md)

#### parameter asset

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [AssetRepresentation](AssetRepresentation.md)

#### parameter layout

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [UILayout](UILayout.md)

## Inherited member routes

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of AssetShelf](../../../Capability%20Library/Blender%20Members/Types/AssetShelf/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
