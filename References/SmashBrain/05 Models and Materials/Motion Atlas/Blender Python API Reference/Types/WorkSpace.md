---
title: "bpy.types.WorkSpace"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.WorkSpace.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.WorkSpace

[Archive index](../INDEX.md) · [Subject route](../Subjects/Interface%20Editors%20and%20Input.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [WorkSpace](https://docs.blender.org/api/4.4/bpy.types.WorkSpace.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `WorkSpace`
- Python name exposed in `bpy.types`: `WorkSpace`
- RNA display name: Workspace

Workspace data-block, defining the working environment for the user

## Structural relationships

RNA base: [ID](ID.md).

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_workspace.cc:427](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_workspace.cc#L427) · [preserved source](../Sources/source/blender/makesrna/intern/rna_workspace.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property screens

Screen layouts of a workspace

- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Screen](Screen.md)

### property owner_ids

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
- Referenced RNA type: [wmOwnerID](wmOwnerID.md)
- Property collection/interface RNA (`srna`): [wmOwnerIDs](wmOwnerIDs.md)

### property tools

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
- Referenced RNA type: [WorkSpaceTool](WorkSpaceTool.md)
- Property collection/interface RNA (`srna`): [wmTools](wmTools.md)

### property object_mode

Switch to this object mode when activating the workspace

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"OBJECT"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `OBJECT` | Object Mode |  | 0 |
| `EDIT` | Edit Mode |  | 1 |
| `POSE` | Pose Mode |  | 64 |
| `SCULPT` | Sculpt Mode |  | 2 |
| `VERTEX_PAINT` | Vertex Paint |  | 4 |
| `WEIGHT_PAINT` | Weight Paint |  | 8 |
| `TEXTURE_PAINT` | Texture Paint |  | 16 |
| `PARTICLE_EDIT` | Particle Edit |  | 32 |
| `EDIT_GPENCIL` | Grease Pencil Edit Mode | Edit Grease Pencil Strokes | 128 |
| `SCULPT_GREASE_PENCIL` | Grease Pencil Sculpt Mode | Sculpt Grease Pencil Strokes | 512 |
| `PAINT_GREASE_PENCIL` | Grease Pencil Draw | Paint Grease Pencil Strokes | 256 |
| `VERTEX_GREASE_PENCIL` | Grease Pencil Vertex Paint | Grease Pencil Vertex Paint Strokes | 2048 |
| `WEIGHT_GREASE_PENCIL` | Grease Pencil Weight Paint | Grease Pencil Weight Paint Strokes | 1024 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property use_pin_scene

Remember the last used scene for the workspace and switch to it whenever this workspace is activated again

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

### property use_filter_by_owner

Filter the UI by tags

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property asset_library_reference

Active asset library to show in the UI, not used by the Asset Browser (which has its own active asset library)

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

### property active_addon

Active Add-on in the Workspace Add-ons filter

- `type`: `"INT"`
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
- `hard_min`: `-2147483648`
- `hard_max`: `2147483647`
- `soft_min`: `-2147483648`
- `soft_max`: `2147483647`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

## Functions defined at this RNA level


### function status_text_set_internal

Set the status bar text, typically key shortcuts for modal operators

RNA flags: `use_self=false`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter text

New string for the status bar, None clears the text

- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `""`

## Inherited member routes


Inherited properties:

- [ID](ID.md): `asset_data`, `id_type`, `is_editable`, `is_embedded_data`, `is_evaluated`, `is_library_indirect`, `is_missing`, `is_runtime_data`, `library`, `library_weak_reference`, `name`, `name_full`, `original`, `override_library`, `preview`, `session_uid`, `tag`, `use_extra_user`, `use_fake_user`, `users`.

Inherited functions:

- [ID](ID.md): `animation_data_clear`, `animation_data_create`, `asset_clear`, `asset_generate_preview`, `asset_mark`, `copy`, `evaluated_get`, `make_local`, `override_create`, `override_hierarchy_create`, `preview_ensure`, `rename`, `update_tag`, `user_clear`, `user_of_id`, `user_remap`.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [BlendData](BlendData.md) — property `workspaces`.
- [Context](Context.md) — property `workspace`.
- [Window](Window.md) — property `workspace`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of WorkSpace](../../../Capability%20Library/Blender%20Members/Types/WorkSpace/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
