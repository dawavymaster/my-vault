---
title: "bpy.types.Context"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.Context.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.Context

[Archive index](../INDEX.md) · [Subject route](../Subjects/RNA%20Collections%20and%20Supporting%20Types.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [Context](https://docs.blender.org/api/4.4/bpy.types.Context.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `Context`
- Python name exposed in `bpy.types`: `Context`
- RNA display name: Context

Current windowmanager and data context

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_context.cc:243](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_context.cc#L243) · [preserved source](../Sources/source/blender/makesrna/intern/rna_context.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property window_manager

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [WindowManager](WindowManager.md)

### property window

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Window](Window.md)

### property workspace

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [WorkSpace](WorkSpace.md)

### property screen

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Screen](Screen.md)

### property area

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Area](Area.md)

### property space_data

The current space, may be None in background-mode, when the cursor is outside the window or when using menu-search

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Space](Space.md)

### property region

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Region](Region.md)

### property region_popup

The temporary region for pop-ups (including menus and pop-overs)

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Region](Region.md)

### property region_data

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [RegionView3D](RegionView3D.md)

### property gizmo_group

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [GizmoGroup](GizmoGroup.md)

### property asset

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [AssetRepresentation](AssetRepresentation.md)

### property blend_data

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [BlendData](BlendData.md)

### property scene

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Scene](Scene.md)

### property view_layer

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [ViewLayer](ViewLayer.md)

### property engine

_No description is exposed for this field in this RNA snapshot._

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

### property collection

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Collection](Collection.md)

### property layer_collection

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [LayerCollection](LayerCollection.md)

### property tool_settings

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [ToolSettings](ToolSettings.md)

### property preferences

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Preferences](Preferences.md)

### property mode

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"EDIT_MESH"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `EDIT_MESH` | Mesh Edit |  | 0 |
| `EDIT_CURVE` | Curve Edit |  | 1 |
| `EDIT_CURVES` | Curves Edit |  | 7 |
| `EDIT_SURFACE` | Surface Edit |  | 2 |
| `EDIT_TEXT` | Text Edit |  | 3 |
| `EDIT_ARMATURE` | Armature Edit |  | 4 |
| `EDIT_METABALL` | Metaball Edit |  | 5 |
| `EDIT_LATTICE` | Lattice Edit |  | 6 |
| `EDIT_GREASE_PENCIL` | Grease Pencil Edit |  | 8 |
| `EDIT_POINT_CLOUD` | Point Cloud Edit |  | 9 |
| `POSE` | Pose |  | 10 |
| `SCULPT` | Sculpt |  | 11 |
| `PAINT_WEIGHT` | Weight Paint |  | 12 |
| `PAINT_VERTEX` | Vertex Paint |  | 13 |
| `PAINT_TEXTURE` | Texture Paint |  | 14 |
| `PARTICLE` | Particle |  | 15 |
| `OBJECT` | Object |  | 16 |
| `PAINT_GPENCIL` | Grease Pencil Paint |  | 17 |
| `EDIT_GPENCIL` | Grease Pencil Edit |  | 18 |
| `SCULPT_GPENCIL` | Grease Pencil Sculpt |  | 19 |
| `WEIGHT_GPENCIL` | Grease Pencil Weight Paint |  | 20 |
| `VERTEX_GPENCIL` | Grease Pencil Vertex Paint |  | 21 |
| `SCULPT_CURVES` | Curves Sculpt |  | 22 |
| `PAINT_GREASE_PENCIL` | Grease Pencil Paint |  | 23 |
| `SCULPT_GREASE_PENCIL` | Grease Pencil Sculpt |  | 24 |
| `WEIGHT_GREASE_PENCIL` | Grease Pencil Weight Paint |  | 25 |
| `VERTEX_GREASE_PENCIL` | Grease Pencil Vertex Paint |  | 26 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

## Functions defined at this RNA level


### function evaluated_depsgraph_get

Get the dependency graph for the current scene and view layer, to access to data-blocks with animation and modifiers applied. If any data-blocks have been edited, the dependency graph will be updated. This invalidates all references to evaluated data-blocks from the dependency graph.

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter depsgraph

Evaluated dependency graph

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Depsgraph](Depsgraph.md)

## Inherited member routes

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [AssetShelf](AssetShelf.md) — function `draw_context_menu`.
- [AssetShelf](AssetShelf.md) — function `poll`.
- [FileHandler](FileHandler.md) — function `poll_drop`.
- [Gizmo](Gizmo.md) — function `draw`.
- [Gizmo](Gizmo.md) — function `draw_select`.
- [Gizmo](Gizmo.md) — function `exit`.
- [Gizmo](Gizmo.md) — function `invoke`.
- [Gizmo](Gizmo.md) — function `modal`.
- [Gizmo](Gizmo.md) — function `test_select`.
- [GizmoGroup](GizmoGroup.md) — function `draw_prepare`.
- [GizmoGroup](GizmoGroup.md) — function `invoke_prepare`.
- [GizmoGroup](GizmoGroup.md) — function `poll`.
- [GizmoGroup](GizmoGroup.md) — function `refresh`.
- [GizmoGroup](GizmoGroup.md) — function `setup`.
- [Header](Header.md) — function `draw`.
- [KeyingSetInfo](KeyingSetInfo.md) — function `generate`.
- [KeyingSetInfo](KeyingSetInfo.md) — function `iterator`.
- [KeyingSetInfo](KeyingSetInfo.md) — function `poll`.
- [Macro](Macro.md) — function `draw`.
- [Macro](Macro.md) — function `poll`.
- [Menu](Menu.md) — function `draw`.
- [Menu](Menu.md) — function `poll`.
- [Node](Node.md) — function `draw_buttons`.
- [Node](Node.md) — function `draw_buttons_ext`.
- [Node](Node.md) — function `init`.
- [Node](Node.md) — function `socket_value_update`.
- [NodeSocket](NodeSocket.md) — function `draw`.
- [NodeSocket](NodeSocket.md) — function `draw_color`.
- [NodeTree](NodeTree.md) — function `get_from_context`.
- [NodeTree](NodeTree.md) — function `interface_update`.
- [NodeTree](NodeTree.md) — function `poll`.
- [NodeTreeInterfaceSocket](NodeTreeInterfaceSocket.md) — function `draw`.
- [Operator](Operator.md) — function `cancel`.
- [Operator](Operator.md) — function `check`.
- [Operator](Operator.md) — function `description`.
- [Operator](Operator.md) — function `draw`.
- [Operator](Operator.md) — function `execute`.
- [Operator](Operator.md) — function `invoke`.
- [Operator](Operator.md) — function `modal`.
- [Operator](Operator.md) — function `poll`.
- [Panel](Panel.md) — function `draw`.
- [Panel](Panel.md) — function `draw_header`.
- [Panel](Panel.md) — function `draw_header_preset`.
- [Panel](Panel.md) — function `poll`.
- [RenderEngine](RenderEngine.md) — function `draw`.
- [RenderEngine](RenderEngine.md) — function `view_draw`.
- [RenderEngine](RenderEngine.md) — function `view_update`.
- [UIList](UIList.md) — function `draw_filter`.
- [UIList](UIList.md) — function `draw_item`.
- [UIList](UIList.md) — function `filter_items`.
- [XrSessionState](XrSessionState.md) — function `action_binding_create`.
- [XrSessionState](XrSessionState.md) — function `action_create`.
- [XrSessionState](XrSessionState.md) — function `action_set_create`.
- [XrSessionState](XrSessionState.md) — function `action_state_get`.
- [XrSessionState](XrSessionState.md) — function `active_action_set_set`.
- [XrSessionState](XrSessionState.md) — function `controller_aim_location_get`.
- [XrSessionState](XrSessionState.md) — function `controller_aim_rotation_get`.
- [XrSessionState](XrSessionState.md) — function `controller_grip_location_get`.
- [XrSessionState](XrSessionState.md) — function `controller_grip_rotation_get`.
- [XrSessionState](XrSessionState.md) — function `controller_pose_actions_set`.
- [XrSessionState](XrSessionState.md) — function `haptic_action_apply`.
- [XrSessionState](XrSessionState.md) — function `haptic_action_stop`.
- [XrSessionState](XrSessionState.md) — function `is_running`.
- [XrSessionState](XrSessionState.md) — function `reset_to_base_pose`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of Context](../../../Capability%20Library/Blender%20Members/Types/Context/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
