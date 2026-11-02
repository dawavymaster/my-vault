---
title: "bpy.types.Operator"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.Operator.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.Operator

[Archive index](../INDEX.md) · [Subject route](../Subjects/Interface%20Editors%20and%20Input.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [Operator](https://docs.blender.org/api/4.4/bpy.types.Operator.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `Operator`
- Python name exposed in `bpy.types`: `Operator`
- RNA display name: Operator

Storage of an operator being executed, or registered after execution

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_wm.cc:2142](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_wm.cc#L2142) · [preserved source](../Sources/source/blender/makesrna/intern/rna_wm.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property name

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

### property properties

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [OperatorProperties](https://docs.blender.org/api/4.4/bpy.types.OperatorProperties.html) (not archived as a standalone type)

### property has_reports

Operator has a set of reports (warnings and errors) from last execution

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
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

### property bl_idname

_No description is exposed for this field in this RNA snapshot._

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

### property bl_label

_No description is exposed for this field in this RNA snapshot._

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

### property bl_translation_context

_No description is exposed for this field in this RNA snapshot._

- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"Operator"`

### property bl_description

_No description is exposed for this field in this RNA snapshot._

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

### property bl_undo_group

_No description is exposed for this field in this RNA snapshot._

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

### property bl_options

Options for this operator type

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `true`
- `is_animatable`: `true`
- `default_flag`: `["REGISTER"]`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `REGISTER` | Register | Display in the info window and support the redo toolbar panel | 1 |
| `UNDO` | Undo | Push an undo event when the operator returns `FINISHED` (needed for operator redo, mandatory if the operator modifies Blender data) | 2 |
| `UNDO_GROUPED` | Grouped Undo | Push a single undo event for repeated instances of this operator | 1024 |
| `BLOCKING` | Blocking | Block anything else from using the cursor | 4 |
| `MACRO` | Macro | Use to check if an operator is a macro | 8 |
| `GRAB_CURSOR` | Grab Pointer | Use so the operator grabs the mouse focus, enables wrapping when continuous grab is enabled | 16 |
| `GRAB_CURSOR_X` | Grab Pointer X | Grab, only warping the X axis | 32 |
| `GRAB_CURSOR_Y` | Grab Pointer Y | Grab, only warping the Y axis | 64 |
| `DEPENDS_ON_CURSOR` | Depends on Cursor | The initial cursor location is used, when running from a menus or buttons the user is prompted to place the cursor before beginning the operation | 2048 |
| `PRESET` | Preset | Display a preset button with the operators settings | 128 |
| `INTERNAL` | Internal | Removes the operator from search results | 256 |
| `MODAL_PRIORITY` | Modal Priority | Handle events before other modal operators without this option. Use with caution, do not modify data that other modal operators assume is unchanged during their operation. | 4096 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property bl_cursor_pending

Cursor to use when waiting for the user to select a location to activate the operator (when ``bl_options`` has ``DEPENDS_ON_CURSOR`` set)

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"DEFAULT"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `DEFAULT` | Default |  | 1 |
| `NONE` | None |  | 37 |
| `WAIT` | Wait |  | 3 |
| `CROSSHAIR` | Crosshair |  | 5 |
| `MOVE_X` | Move-X |  | 21 |
| `MOVE_Y` | Move-Y |  | 22 |
| `KNIFE` | Knife |  | 15 |
| `TEXT` | Text |  | 2 |
| `PAINT_BRUSH` | Paint Brush |  | 17 |
| `PAINT_CROSS` | Paint Cross |  | 12 |
| `DOT` | Dot Cursor |  | 13 |
| `ERASER` | Eraser |  | 18 |
| `HAND` | Open Hand |  | 8 |
| `HAND_POINT` | Pointing Hand |  | 10 |
| `HAND_CLOSED` | Closed Hand |  | 9 |
| `SCROLL_X` | Scroll-X |  | 34 |
| `SCROLL_Y` | Scroll-Y |  | 33 |
| `SCROLL_XY` | Scroll-XY |  | 32 |
| `EYEDROPPER` | Eyedropper |  | 19 |
| `PICK_AREA` | Pick Area |  | 39 |
| `STOP` | Stop |  | 4 |
| `COPY` | Copy |  | 6 |
| `CROSS` | Cross |  | 11 |
| `MUTE` | Mute |  | 38 |
| `ZOOM_IN` | Zoom In |  | 35 |
| `ZOOM_OUT` | Zoom Out |  | 36 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property layout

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
- Referenced RNA type: [UILayout](UILayout.md)

### property options

Runtime options

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [OperatorOptions](OperatorOptions.md)

### property macros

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
- Referenced RNA type: [Macro](Macro.md)

## Functions defined at this RNA level


### function report

report

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter type

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `true`
- `is_animatable`: `true`
- `default_flag`: `[]`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `DEBUG` | Debug |  | 1 |
| `INFO` | Info |  | 2 |
| `OPERATOR` | Operator |  | 4 |
| `PROPERTY` | Property |  | 8 |
| `WARNING` | Warning |  | 16 |
| `ERROR` | Error |  | 32 |
| `ERROR_INVALID_INPUT` | Invalid Input |  | 64 |
| `ERROR_INVALID_CONTEXT` | Invalid Context |  | 128 |
| `ERROR_OUT_OF_MEMORY` | Out of Memory |  | 256 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

#### parameter message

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
- `default`: `""`

### function is_repeat

is_repeat

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter result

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

### function poll

Test if the operator can be called or not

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
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Context](Context.md)

### function execute

Execute the operator

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=true`, `is_registered_optional=true`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter context

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Context](Context.md)

#### parameter result

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `true`
- `is_animatable`: `true`
- `default_flag`: `["FINISHED"]`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `RUNNING_MODAL` | Running Modal | Keep the operator running with blender | 1 |
| `CANCELLED` | Cancelled | The operator exited without doing anything, so no undo entry should be pushed | 2 |
| `FINISHED` | Finished | The operator exited after completing its action | 4 |
| `PASS_THROUGH` | Pass Through | Do nothing and pass the event on | 8 |
| `INTERFACE` | Interface | Handled but not executed (popup menus) | 32 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### function check

Check the operator settings, return True to signal a change to redraw

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=true`, `is_registered_optional=true`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter context

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Context](Context.md)

#### parameter result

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

### function invoke

Invoke the operator

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=true`, `is_registered_optional=true`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter context

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Context](Context.md)

#### parameter event

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Event](Event.md)

#### parameter result

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `true`
- `is_animatable`: `true`
- `default_flag`: `["FINISHED"]`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `RUNNING_MODAL` | Running Modal | Keep the operator running with blender | 1 |
| `CANCELLED` | Cancelled | The operator exited without doing anything, so no undo entry should be pushed | 2 |
| `FINISHED` | Finished | The operator exited after completing its action | 4 |
| `PASS_THROUGH` | Pass Through | Do nothing and pass the event on | 8 |
| `INTERFACE` | Interface | Handled but not executed (popup menus) | 32 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### function modal

Modal operator function

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=true`, `is_registered_optional=true`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter context

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Context](Context.md)

#### parameter event

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Event](Event.md)

#### parameter result

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `true`
- `is_animatable`: `true`
- `default_flag`: `["FINISHED"]`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `RUNNING_MODAL` | Running Modal | Keep the operator running with blender | 1 |
| `CANCELLED` | Cancelled | The operator exited without doing anything, so no undo entry should be pushed | 2 |
| `FINISHED` | Finished | The operator exited after completing its action | 4 |
| `PASS_THROUGH` | Pass Through | Do nothing and pass the event on | 8 |
| `INTERFACE` | Interface | Handled but not executed (popup menus) | 32 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### function draw

Draw function for the operator

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=true`, `is_registered_optional=true`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter context

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Context](Context.md)

### function cancel

Called when the operator is canceled

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=true`, `is_registered_optional=true`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter context

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Context](Context.md)

### function description

Compute a description string that depends on parameters

RNA flags: `use_self=false`, `use_self_type=false`, `is_registered=true`, `is_registered_optional=true`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter result

_No description is exposed for this field in this RNA snapshot._

- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `""`

#### parameter context

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Context](Context.md)

#### parameter properties

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [OperatorProperties](https://docs.blender.org/api/4.4/bpy.types.OperatorProperties.html) (not archived as a standalone type)

## Inherited member routes

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [SpaceFileBrowser](SpaceFileBrowser.md) — property `active_operator`.
- [SpaceFileBrowser](SpaceFileBrowser.md) — property `operator`.
- [Window](Window.md) — property `modal_operators`.
- [WindowManager](WindowManager.md) — function `fileselect_add`.
- [WindowManager](WindowManager.md) — function `invoke_confirm`.
- [WindowManager](WindowManager.md) — function `invoke_popup`.
- [WindowManager](WindowManager.md) — function `invoke_props_dialog`.
- [WindowManager](WindowManager.md) — function `invoke_props_popup`.
- [WindowManager](WindowManager.md) — function `invoke_search_popup`.
- [WindowManager](WindowManager.md) — function `modal_handler_add`.
- [WindowManager](WindowManager.md) — property `operators`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of Operator](../../../Capability%20Library/Blender%20Members/Types/Operator/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
