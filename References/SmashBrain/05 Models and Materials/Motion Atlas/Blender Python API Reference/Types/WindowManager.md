---
title: "bpy.types.WindowManager"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.WindowManager.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.WindowManager

[Archive index](../INDEX.md) · [Subject route](../Subjects/Interface%20Editors%20and%20Input.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [WindowManager](https://docs.blender.org/api/4.4/bpy.types.WindowManager.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `WindowManager`
- Python name exposed in `bpy.types`: `WindowManager`
- RNA display name: Window Manager

Window manager data-block defining open windows and other user interface data

## Structural relationships

RNA base: [ID](ID.md).

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_wm.cc:2684](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_wm.cc#L2684) · [preserved source](../Sources/source/blender/makesrna/intern/rna_wm.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property operators

Operator registry

- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Operator](Operator.md)

### property windows

Open windows

- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Window](Window.md)

### property keyconfigs

Registered key configurations

- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [KeyConfig](KeyConfig.md)
- Property collection/interface RNA (`srna`): [KeyConfigurations](KeyConfigurations.md)

### property xr_session_settings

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
- Referenced RNA type: [XrSessionSettings](XrSessionSettings.md)

### property xr_session_state

Runtime state information about the VR session

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [XrSessionState](XrSessionState.md)

### property extensions_updates

Number of extensions with available update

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
- `soft_min`: `-10000`
- `soft_max`: `10000`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

### property extensions_blocked

Number of installed extensions which are blocked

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
- `soft_min`: `-10000`
- `soft_max`: `10000`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

### property is_interface_locked

If true, the interface is currently locked by a running job and data shouldn't be modified from application timers. Otherwise, the running job might conflict with the handler causing unexpected results or even crashes.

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

### property preset_name

Name for new preset

- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"New Preset"`

### property asset_path_dummy

Full path to the Blender file containing the active asset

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

### property addon_search

Filter by add-on name, author & category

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

### property addon_filter

Filter add-ons by category

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `""` **Unmapped RNA value warning; do not treat this as a validated enum.**

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property addon_support

Display support level

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `true`
- `is_animatable`: `false`
- `default_flag`: `["COMMUNITY", "OFFICIAL"]`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `OFFICIAL` | Official | Officially supported | 1 |
| `COMMUNITY` | Community | Maintained by community developers | 2 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property poselib_previous_action

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Action](Action.md)

### property addon_tags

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
- Referenced RNA type: [BlExtDummyGroup](https://docs.blender.org/api/4.4/bpy.types.BlExtDummyGroup.html) (not archived as a standalone type)

### property extension_tags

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
- Referenced RNA type: [BlExtDummyGroup](https://docs.blender.org/api/4.4/bpy.types.BlExtDummyGroup.html) (not archived as a standalone type)

### property extension_search

Filter by extension name, author & category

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

### property extension_type

Show extensions by type

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"ADDON"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `ADDON` | Add-ons | Only show add-ons | 0 |
| `THEME` | Themes | Only show themes | 1 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property extension_show_panel_installed

Only show installed extensions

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
- `default`: `true`
- `default_array`: `[]`

### property extension_show_panel_available

Only show installed extensions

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
- `default`: `true`
- `default_array`: `[]`

## Functions defined at this RNA level


### function fileselect_add

Opens a file selector with an operator. The string properties 'filepath', 'filename', 'directory' and a 'files' collection are assigned when present in the operator. If 'filter_glob' property is present in the operator and it's not empty, it will be used as a file filter (example value: '*.zip;*.py;*.exe').

RNA flags: `use_self=false`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter operator

Operator to call

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Operator](Operator.md)

### function modal_handler_add

Add a modal handler to the window manager, for the given modal operator (called by invoke() with self, just before returning {'RUNNING_MODAL'})

RNA flags: `use_self=false`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter operator

Operator to call

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Operator](Operator.md)

#### parameter handle

Whether adding the handler was successful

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
- `default`: `true`
- `default_array`: `[]`

### function event_timer_add

Add a timer to the given window, to generate periodic 'TIMER' events

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter time_step

Interval in seconds between timer events

- `type`: `"FLOAT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0.0`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `0.0`
- `soft_max`: `3.4028234663852886e+38`
- `step`: `10.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

#### parameter window

Window to attach the timer to, or None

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

#### parameter result

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Timer](Timer.md)

### function event_timer_remove

event_timer_remove

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter timer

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
- Referenced RNA type: [Timer](Timer.md)

### function gizmo_group_type_ensure

Activate an existing widget group (when the persistent option isn't set)

RNA flags: `use_self=false`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter identifier

Gizmo group type name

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

### function gizmo_group_type_unlink_delayed

Unlink a widget group (when the persistent option is set)

RNA flags: `use_self=false`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter identifier

Gizmo group type name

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

### function progress_begin

Start progress report

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter min

any value in range [0,9999]

- `type`: `"FLOAT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `-3.4028234663852886e+38`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `-10000.0`
- `soft_max`: `10000.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

#### parameter max

any value in range [min+1,9998]

- `type`: `"FLOAT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `-3.4028234663852886e+38`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `-10000.0`
- `soft_max`: `10000.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

### function progress_update

Update the progress feedback

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter value

Any value between min and max as set in progress_begin()

- `type`: `"FLOAT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `-3.4028234663852886e+38`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `-10000.0`
- `soft_max`: `10000.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

### function progress_end

Terminate progress report

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

No parameters are exposed by RNA.

### function invoke_props_popup

Operator popup invoke (show operator properties and execute it automatically on changes)

RNA flags: `use_self=false`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter operator

Operator to call

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Operator](Operator.md)

#### parameter event

Event

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `false`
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

### function invoke_props_dialog

Operator dialog (non-autoexec popup) invoke (show operator properties and only execute it on click on OK button)

RNA flags: `use_self=false`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter operator

Operator to call

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Operator](Operator.md)

#### parameter width

Width of the popup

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
- `hard_min`: `0`
- `hard_max`: `2147483647`
- `soft_min`: `0`
- `soft_max`: `2147483647`
- `step`: `1`
- `default`: `300`
- `default_array`: `[]`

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

#### parameter title

Optional text to show as title of the popup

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

#### parameter confirm_text

Optional text to show instead to the default "OK" confirmation button text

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

#### parameter cancel_default

_No description is exposed for this field in this RNA snapshot._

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

#### parameter text_ctxt

Override automatic translation context of the given text

- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `""`

#### parameter translate

Translate the given text, when UI translation is enabled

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
- `default`: `true`
- `default_array`: `[]`

### function invoke_search_popup

Operator search popup invoke which searches values of the operator's :class:`bpy.types.Operator.bl_property` (which must be an EnumProperty), executing it on confirmation

RNA flags: `use_self=false`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter operator

Operator to call

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Operator](Operator.md)

### function invoke_popup

Operator popup invoke (only shows operator's properties, without executing it)

RNA flags: `use_self=false`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter operator

Operator to call

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Operator](Operator.md)

#### parameter width

Width of the popup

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
- `hard_min`: `0`
- `hard_max`: `2147483647`
- `soft_min`: `0`
- `soft_max`: `2147483647`
- `step`: `1`
- `default`: `300`
- `default_array`: `[]`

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

### function invoke_confirm

Operator confirmation popup (only to let user confirm the execution, no operator properties shown)

RNA flags: `use_self=false`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter operator

Operator to call

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Operator](Operator.md)

#### parameter event

Event

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `false`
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

#### parameter title

Optional text to show as title of the popup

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

#### parameter message

Optional first line of content text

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

#### parameter confirm_text

Optional text to show instead to the default "OK" confirmation button text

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

#### parameter icon

Optional icon displayed in the dialog

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"NONE"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `NONE` | None |  | -1 |
| `WARNING` | Warning |  | 0 |
| `QUESTION` | Question |  | 1 |
| `ERROR` | Error |  | 2 |
| `INFO` | Info |  | 3 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

#### parameter text_ctxt

Override automatic translation context of the given text

- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `""`

#### parameter translate

Translate the given text, when UI translation is enabled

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
- `default`: `true`
- `default_array`: `[]`

### function popmenu_begin__internal

popmenu_begin__internal

RNA flags: `use_self=false`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter title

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

#### parameter icon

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
- `default`: `"NONE"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `NONE` | NONE |  | 0 |
| `BLANK1` | BLANK1 |  | 1 |
| `AUTOMERGE_OFF` | AUTOMERGE_OFF |  | 2 |
| `AUTOMERGE_ON` | AUTOMERGE_ON |  | 3 |
| `CHECKBOX_DEHLT` | CHECKBOX_DEHLT |  | 4 |
| `CHECKBOX_HLT` | CHECKBOX_HLT |  | 5 |
| `CLIPUV_DEHLT` | CLIPUV_DEHLT |  | 6 |
| `CLIPUV_HLT` | CLIPUV_HLT |  | 7 |
| `DECORATE_UNLOCKED` | DECORATE_UNLOCKED |  | 8 |
| `DECORATE_LOCKED` | DECORATE_LOCKED |  | 9 |
| `FAKE_USER_OFF` | FAKE_USER_OFF |  | 10 |
| `FAKE_USER_ON` | FAKE_USER_ON |  | 11 |
| `HIDE_ON` | HIDE_ON |  | 12 |
| `HIDE_OFF` | HIDE_OFF |  | 13 |
| `INDIRECT_ONLY_OFF` | INDIRECT_ONLY_OFF |  | 14 |
| `INDIRECT_ONLY_ON` | INDIRECT_ONLY_ON |  | 15 |
| `ONIONSKIN_OFF` | ONIONSKIN_OFF |  | 16 |
| `ONIONSKIN_ON` | ONIONSKIN_ON |  | 17 |
| `UNPINNED` | UNPINNED |  | 18 |
| `PINNED` | PINNED |  | 19 |
| `RADIOBUT_OFF` | RADIOBUT_OFF |  | 20 |
| `RADIOBUT_ON` | RADIOBUT_ON |  | 21 |
| `RECORD_OFF` | RECORD_OFF |  | 22 |
| `RECORD_ON` | RECORD_ON |  | 23 |
| `RESTRICT_RENDER_ON` | RESTRICT_RENDER_ON |  | 24 |
| `RESTRICT_RENDER_OFF` | RESTRICT_RENDER_OFF |  | 25 |
| `RESTRICT_SELECT_ON` | RESTRICT_SELECT_ON |  | 26 |
| `RESTRICT_SELECT_OFF` | RESTRICT_SELECT_OFF |  | 27 |
| `RESTRICT_VIEW_ON` | RESTRICT_VIEW_ON |  | 28 |
| `RESTRICT_VIEW_OFF` | RESTRICT_VIEW_OFF |  | 29 |
| `RIGHTARROW` | RIGHTARROW |  | 30 |
| `DOWNARROW_HLT` | DOWNARROW_HLT |  | 31 |
| `SELECT_INTERSECT` | SELECT_INTERSECT |  | 32 |
| `SELECT_DIFFERENCE` | SELECT_DIFFERENCE |  | 33 |
| `SNAP_OFF` | SNAP_OFF |  | 34 |
| `SNAP_ON` | SNAP_ON |  | 35 |
| `UNLOCKED` | UNLOCKED |  | 36 |
| `LOCKED` | LOCKED |  | 37 |
| `VIS_SEL_11` | VIS_SEL_11 |  | 38 |
| `VIS_SEL_10` | VIS_SEL_10 |  | 39 |
| `VIS_SEL_01` | VIS_SEL_01 |  | 40 |
| `VIS_SEL_00` | VIS_SEL_00 |  | 41 |
| `CANCEL` | CANCEL |  | 42 |
| `ERROR` | ERROR |  | 43 |
| `QUESTION` | QUESTION |  | 44 |
| `ADD` | ADD |  | 45 |
| `ARROW_LEFTRIGHT` | ARROW_LEFTRIGHT |  | 46 |
| `AUTO` | AUTO |  | 47 |
| `BLENDER` | BLENDER |  | 48 |
| `BORDERMOVE` | BORDERMOVE |  | 49 |
| `BRUSHES_ALL` | BRUSHES_ALL |  | 50 |
| `CHECKMARK` | CHECKMARK |  | 51 |
| `COLLAPSEMENU` | COLLAPSEMENU |  | 52 |
| `COLLECTION_NEW` | COLLECTION_NEW |  | 53 |
| `COLOR` | COLOR |  | 54 |
| `COPY_ID` | COPY_ID |  | 55 |
| `DISCLOSURE_TRI_DOWN` | DISCLOSURE_TRI_DOWN |  | 56 |
| `DISCLOSURE_TRI_RIGHT` | DISCLOSURE_TRI_RIGHT |  | 57 |
| `DOT` | DOT |  | 58 |
| `DRIVER_DISTANCE` | DRIVER_DISTANCE |  | 59 |
| `DRIVER_ROTATIONAL_DIFFERENCE` | DRIVER_ROTATIONAL_DIFFERENCE |  | 60 |
| `DRIVER_TRANSFORM` | DRIVER_TRANSFORM |  | 61 |
| `DUPLICATE` | DUPLICATE |  | 62 |
| `EYEDROPPER` | EYEDROPPER |  | 63 |
| `FCURVE_SNAPSHOT` | FCURVE_SNAPSHOT |  | 64 |
| `FILE_NEW` | FILE_NEW |  | 65 |
| `FILE_TICK` | FILE_TICK |  | 66 |
| `FREEZE` | FREEZE |  | 67 |
| `FULLSCREEN_ENTER` | FULLSCREEN_ENTER |  | 68 |
| `FULLSCREEN_EXIT` | FULLSCREEN_EXIT |  | 69 |
| `GHOST_DISABLED` | GHOST_DISABLED |  | 70 |
| `GHOST_ENABLED` | GHOST_ENABLED |  | 71 |
| `GRIP` | GRIP |  | 72 |
| `HAND` | HAND |  | 73 |
| `HELP` | HELP |  | 74 |
| `LINKED` | LINKED |  | 75 |
| `MENU_PANEL` | MENU_PANEL |  | 76 |
| `NODE_SEL` | NODE_SEL |  | 77 |
| `NODE` | NODE |  | 78 |
| `OBJECT_HIDDEN` | OBJECT_HIDDEN |  | 79 |
| `OPTIONS` | OPTIONS |  | 80 |
| `PANEL_CLOSE` | PANEL_CLOSE |  | 81 |
| `PLUGIN` | PLUGIN |  | 82 |
| `PLUS` | PLUS |  | 83 |
| `PRESET_NEW` | PRESET_NEW |  | 84 |
| `QUIT` | QUIT |  | 85 |
| `RECOVER_LAST` | RECOVER_LAST |  | 86 |
| `REMOVE` | REMOVE |  | 87 |
| `RIGHTARROW_THIN` | RIGHTARROW_THIN |  | 88 |
| `SCREEN_BACK` | SCREEN_BACK |  | 89 |
| `STATUSBAR` | STATUSBAR |  | 90 |
| `STYLUS_PRESSURE` | STYLUS_PRESSURE |  | 91 |
| `THREE_DOTS` | THREE_DOTS |  | 92 |
| `TOPBAR` | TOPBAR |  | 93 |
| `TRASH` | TRASH |  | 94 |
| `TRIA_DOWN` | TRIA_DOWN |  | 95 |
| `TRIA_LEFT` | TRIA_LEFT |  | 96 |
| `TRIA_RIGHT` | TRIA_RIGHT |  | 97 |
| `TRIA_UP` | TRIA_UP |  | 98 |
| `UNLINKED` | UNLINKED |  | 99 |
| `URL` | URL |  | 100 |
| `VIEWZOOM` | VIEWZOOM |  | 101 |
| `WINDOW` | WINDOW |  | 102 |
| `WORKSPACE` | WORKSPACE |  | 103 |
| `X` | X |  | 104 |
| `ZOOM_ALL` | ZOOM_ALL |  | 105 |
| `ZOOM_IN` | ZOOM_IN |  | 106 |
| `ZOOM_OUT` | ZOOM_OUT |  | 107 |
| `ZOOM_PREVIOUS` | ZOOM_PREVIOUS |  | 108 |
| `ZOOM_SELECTED` | ZOOM_SELECTED |  | 109 |
| `MODIFIER` | MODIFIER |  | 110 |
| `PARTICLES` | PARTICLES |  | 111 |
| `PHYSICS` | PHYSICS |  | 112 |
| `SHADERFX` | SHADERFX |  | 113 |
| `SPEAKER` | SPEAKER |  | 114 |
| `OUTPUT` | OUTPUT |  | 115 |
| `SCENE` | SCENE |  | 116 |
| `TOOL_SETTINGS` | TOOL_SETTINGS |  | 117 |
| `LIGHT` | LIGHT |  | 118 |
| `MATERIAL` | MATERIAL |  | 119 |
| `TEXTURE` | TEXTURE |  | 120 |
| `WORLD` | WORLD |  | 121 |
| `ANIM` | ANIM |  | 122 |
| `SCRIPT` | SCRIPT |  | 123 |
| `GEOMETRY_NODES` | GEOMETRY_NODES |  | 124 |
| `TEXT` | TEXT |  | 125 |
| `ACTION` | ACTION |  | 126 |
| `ASSET_MANAGER` | ASSET_MANAGER |  | 127 |
| `CONSOLE` | CONSOLE |  | 128 |
| `FILEBROWSER` | FILEBROWSER |  | 129 |
| `GEOMETRY_SET` | GEOMETRY_SET |  | 130 |
| `GRAPH` | GRAPH |  | 131 |
| `IMAGE` | IMAGE |  | 132 |
| `INFO` | INFO |  | 133 |
| `NLA` | NLA |  | 134 |
| `NODE_COMPOSITING` | NODE_COMPOSITING |  | 135 |
| `NODE_MATERIAL` | NODE_MATERIAL |  | 136 |
| `NODE_TEXTURE` | NODE_TEXTURE |  | 137 |
| `NODETREE` | NODETREE |  | 138 |
| `OUTLINER` | OUTLINER |  | 139 |
| `PREFERENCES` | PREFERENCES |  | 140 |
| `PROPERTIES` | PROPERTIES |  | 141 |
| `SEQUENCE` | SEQUENCE |  | 142 |
| `SOUND` | SOUND |  | 143 |
| `SPREADSHEET` | SPREADSHEET |  | 144 |
| `TIME` | TIME |  | 145 |
| `TRACKER` | TRACKER |  | 146 |
| `UV` | UV |  | 147 |
| `VIEW3D` | VIEW3D |  | 148 |
| `EDITMODE_HLT` | EDITMODE_HLT |  | 149 |
| `OBJECT_DATAMODE` | OBJECT_DATAMODE |  | 150 |
| `PARTICLEMODE` | PARTICLEMODE |  | 151 |
| `POSE_HLT` | POSE_HLT |  | 152 |
| `SCULPTMODE_HLT` | SCULPTMODE_HLT |  | 153 |
| `TPAINT_HLT` | TPAINT_HLT |  | 154 |
| `UV_DATA` | UV_DATA |  | 155 |
| `VPAINT_HLT` | VPAINT_HLT |  | 156 |
| `WPAINT_HLT` | WPAINT_HLT |  | 157 |
| `TRACKER_DATA` | TRACKER_DATA |  | 158 |
| `TRACKING_BACKWARDS_SINGLE` | TRACKING_BACKWARDS_SINGLE |  | 159 |
| `TRACKING_BACKWARDS` | TRACKING_BACKWARDS |  | 160 |
| `TRACKING_CLEAR_BACKWARDS` | TRACKING_CLEAR_BACKWARDS |  | 161 |
| `TRACKING_CLEAR_FORWARDS` | TRACKING_CLEAR_FORWARDS |  | 162 |
| `TRACKING_FORWARDS_SINGLE` | TRACKING_FORWARDS_SINGLE |  | 163 |
| `TRACKING_FORWARDS` | TRACKING_FORWARDS |  | 164 |
| `TRACKING_REFINE_BACKWARDS` | TRACKING_REFINE_BACKWARDS |  | 165 |
| `TRACKING_REFINE_FORWARDS` | TRACKING_REFINE_FORWARDS |  | 166 |
| `TRACKING` | TRACKING |  | 167 |
| `GROUP` | GROUP |  | 168 |
| `CONSTRAINT_BONE` | CONSTRAINT_BONE |  | 169 |
| `CONSTRAINT` | CONSTRAINT |  | 170 |
| `ARMATURE_DATA` | ARMATURE_DATA |  | 171 |
| `BONE_DATA` | BONE_DATA |  | 172 |
| `CAMERA_DATA` | CAMERA_DATA |  | 173 |
| `CURVE_DATA` | CURVE_DATA |  | 174 |
| `EMPTY_DATA` | EMPTY_DATA |  | 175 |
| `FONT_DATA` | FONT_DATA |  | 176 |
| `LATTICE_DATA` | LATTICE_DATA |  | 177 |
| `LIGHT_DATA` | LIGHT_DATA |  | 178 |
| `MESH_DATA` | MESH_DATA |  | 179 |
| `META_DATA` | META_DATA |  | 180 |
| `PARTICLE_DATA` | PARTICLE_DATA |  | 181 |
| `SHAPEKEY_DATA` | SHAPEKEY_DATA |  | 182 |
| `SURFACE_DATA` | SURFACE_DATA |  | 183 |
| `OBJECT_DATA` | OBJECT_DATA |  | 184 |
| `RENDER_RESULT` | RENDER_RESULT |  | 185 |
| `RENDERLAYERS` | RENDERLAYERS |  | 186 |
| `SCENE_DATA` | SCENE_DATA |  | 187 |
| `BRUSH_DATA` | BRUSH_DATA |  | 188 |
| `IMAGE_DATA` | IMAGE_DATA |  | 189 |
| `LINE_DATA` | LINE_DATA |  | 190 |
| `MATERIAL_DATA` | MATERIAL_DATA |  | 191 |
| `TEXTURE_DATA` | TEXTURE_DATA |  | 192 |
| `WORLD_DATA` | WORLD_DATA |  | 193 |
| `ANIM_DATA` | ANIM_DATA |  | 194 |
| `BOIDS` | BOIDS |  | 195 |
| `CAMERA_STEREO` | CAMERA_STEREO |  | 196 |
| `COMMUNITY` | COMMUNITY |  | 197 |
| `FACE_MAPS` | FACE_MAPS |  | 198 |
| `FCURVE` | FCURVE |  | 199 |
| `FILE` | FILE |  | 200 |
| `GREASEPENCIL` | GREASEPENCIL |  | 201 |
| `GREASEPENCIL_LAYER_GROUP` | GREASEPENCIL_LAYER_GROUP |  | 202 |
| `GROUP_BONE` | GROUP_BONE |  | 203 |
| `GROUP_UVS` | GROUP_UVS |  | 204 |
| `GROUP_VCOL` | GROUP_VCOL |  | 205 |
| `GROUP_VERTEX` | GROUP_VERTEX |  | 206 |
| `LIBRARY_DATA_BROKEN` | LIBRARY_DATA_BROKEN |  | 207 |
| `LIBRARY_DATA_DIRECT` | LIBRARY_DATA_DIRECT |  | 208 |
| `LIBRARY_DATA_OVERRIDE` | LIBRARY_DATA_OVERRIDE |  | 209 |
| `ORPHAN_DATA` | ORPHAN_DATA |  | 210 |
| `PACKAGE` | PACKAGE |  | 211 |
| `PRESET` | PRESET |  | 212 |
| `RENDER_ANIMATION` | RENDER_ANIMATION |  | 213 |
| `RENDER_STILL` | RENDER_STILL |  | 214 |
| `RNA_ADD` | RNA_ADD |  | 215 |
| `RNA` | RNA |  | 216 |
| `STRANDS` | STRANDS |  | 217 |
| `UGLYPACKAGE` | UGLYPACKAGE |  | 218 |
| `MOUSE_LMB` | MOUSE_LMB |  | 219 |
| `MOUSE_MMB` | MOUSE_MMB |  | 220 |
| `MOUSE_RMB` | MOUSE_RMB |  | 221 |
| `MOUSE_MMB_SCROLL` | MOUSE_MMB_SCROLL |  | 222 |
| `MOUSE_LMB_2X` | MOUSE_LMB_2X |  | 223 |
| `MOUSE_MOVE` | MOUSE_MOVE |  | 224 |
| `MOUSE_LMB_DRAG` | MOUSE_LMB_DRAG |  | 225 |
| `MOUSE_MMB_DRAG` | MOUSE_MMB_DRAG |  | 226 |
| `MOUSE_RMB_DRAG` | MOUSE_RMB_DRAG |  | 227 |
| `DECORATE_ANIMATE` | DECORATE_ANIMATE |  | 228 |
| `DECORATE_DRIVER` | DECORATE_DRIVER |  | 229 |
| `DECORATE_KEYFRAME` | DECORATE_KEYFRAME |  | 230 |
| `DECORATE_LIBRARY_OVERRIDE` | DECORATE_LIBRARY_OVERRIDE |  | 231 |
| `DECORATE_LINKED` | DECORATE_LINKED |  | 232 |
| `DECORATE_OVERRIDE` | DECORATE_OVERRIDE |  | 233 |
| `DECORATE` | DECORATE |  | 234 |
| `OUTLINER_COLLECTION` | OUTLINER_COLLECTION |  | 235 |
| `CURVES_DATA` | CURVES_DATA |  | 236 |
| `OUTLINER_DATA_ARMATURE` | OUTLINER_DATA_ARMATURE |  | 237 |
| `OUTLINER_DATA_CAMERA` | OUTLINER_DATA_CAMERA |  | 238 |
| `OUTLINER_DATA_CURVE` | OUTLINER_DATA_CURVE |  | 239 |
| `OUTLINER_DATA_CURVES` | OUTLINER_DATA_CURVES |  | 240 |
| `OUTLINER_DATA_EMPTY` | OUTLINER_DATA_EMPTY |  | 241 |
| `OUTLINER_DATA_FONT` | OUTLINER_DATA_FONT |  | 242 |
| `OUTLINER_DATA_GP_LAYER` | OUTLINER_DATA_GP_LAYER |  | 243 |
| `OUTLINER_DATA_GREASEPENCIL` | OUTLINER_DATA_GREASEPENCIL |  | 244 |
| `OUTLINER_DATA_LATTICE` | OUTLINER_DATA_LATTICE |  | 245 |
| `OUTLINER_DATA_LIGHT` | OUTLINER_DATA_LIGHT |  | 246 |
| `OUTLINER_DATA_LIGHTPROBE` | OUTLINER_DATA_LIGHTPROBE |  | 247 |
| `OUTLINER_DATA_MESH` | OUTLINER_DATA_MESH |  | 248 |
| `OUTLINER_DATA_META` | OUTLINER_DATA_META |  | 249 |
| `OUTLINER_DATA_POINTCLOUD` | OUTLINER_DATA_POINTCLOUD |  | 250 |
| `OUTLINER_DATA_SPEAKER` | OUTLINER_DATA_SPEAKER |  | 251 |
| `OUTLINER_DATA_SURFACE` | OUTLINER_DATA_SURFACE |  | 252 |
| `OUTLINER_DATA_VOLUME` | OUTLINER_DATA_VOLUME |  | 253 |
| `POINTCLOUD_DATA` | POINTCLOUD_DATA |  | 254 |
| `POINTCLOUD_POINT` | POINTCLOUD_POINT |  | 255 |
| `VOLUME_DATA` | VOLUME_DATA |  | 256 |
| `OUTLINER_OB_ARMATURE` | OUTLINER_OB_ARMATURE |  | 257 |
| `OUTLINER_OB_CAMERA` | OUTLINER_OB_CAMERA |  | 258 |
| `OUTLINER_OB_CURVE` | OUTLINER_OB_CURVE |  | 259 |
| `OUTLINER_OB_CURVES` | OUTLINER_OB_CURVES |  | 260 |
| `OUTLINER_OB_EMPTY` | OUTLINER_OB_EMPTY |  | 261 |
| `OUTLINER_OB_FONT` | OUTLINER_OB_FONT |  | 262 |
| `OUTLINER_OB_FORCE_FIELD` | OUTLINER_OB_FORCE_FIELD |  | 263 |
| `OUTLINER_OB_GREASEPENCIL` | OUTLINER_OB_GREASEPENCIL |  | 264 |
| `OUTLINER_OB_GROUP_INSTANCE` | OUTLINER_OB_GROUP_INSTANCE |  | 265 |
| `OUTLINER_OB_IMAGE` | OUTLINER_OB_IMAGE |  | 266 |
| `OUTLINER_OB_LATTICE` | OUTLINER_OB_LATTICE |  | 267 |
| `OUTLINER_OB_LIGHT` | OUTLINER_OB_LIGHT |  | 268 |
| `OUTLINER_OB_LIGHTPROBE` | OUTLINER_OB_LIGHTPROBE |  | 269 |
| `OUTLINER_OB_MESH` | OUTLINER_OB_MESH |  | 270 |
| `OUTLINER_OB_META` | OUTLINER_OB_META |  | 271 |
| `OUTLINER_OB_POINTCLOUD` | OUTLINER_OB_POINTCLOUD |  | 272 |
| `OUTLINER_OB_SPEAKER` | OUTLINER_OB_SPEAKER |  | 273 |
| `OUTLINER_OB_SURFACE` | OUTLINER_OB_SURFACE |  | 274 |
| `OUTLINER_OB_VOLUME` | OUTLINER_OB_VOLUME |  | 275 |
| `GP_MULTIFRAME_EDITING` | GP_MULTIFRAME_EDITING |  | 276 |
| `GP_ONLY_SELECTED` | GP_ONLY_SELECTED |  | 277 |
| `GP_SELECT_BETWEEN_STROKES` | GP_SELECT_BETWEEN_STROKES |  | 278 |
| `GP_SELECT_POINTS` | GP_SELECT_POINTS |  | 279 |
| `GP_SELECT_STROKES` | GP_SELECT_STROKES |  | 280 |
| `HOLDOUT_OFF` | HOLDOUT_OFF |  | 281 |
| `HOLDOUT_ON` | HOLDOUT_ON |  | 282 |
| `MODIFIER_OFF` | MODIFIER_OFF |  | 283 |
| `MODIFIER_ON` | MODIFIER_ON |  | 284 |
| `RESTRICT_COLOR_OFF` | RESTRICT_COLOR_OFF |  | 285 |
| `RESTRICT_COLOR_ON` | RESTRICT_COLOR_ON |  | 286 |
| `RESTRICT_INSTANCED_OFF` | RESTRICT_INSTANCED_OFF |  | 287 |
| `RESTRICT_INSTANCED_ON` | RESTRICT_INSTANCED_ON |  | 288 |
| `LIGHT_AREA` | LIGHT_AREA |  | 289 |
| `LIGHT_HEMI` | LIGHT_HEMI |  | 290 |
| `LIGHT_POINT` | LIGHT_POINT |  | 291 |
| `LIGHT_SPOT` | LIGHT_SPOT |  | 292 |
| `LIGHT_SUN` | LIGHT_SUN |  | 293 |
| `LIGHTPROBE_PLANE` | LIGHTPROBE_PLANE |  | 294 |
| `LIGHTPROBE_SPHERE` | LIGHTPROBE_SPHERE |  | 295 |
| `LIGHTPROBE_VOLUME` | LIGHTPROBE_VOLUME |  | 296 |
| `COLOR_BLUE` | COLOR_BLUE |  | 297 |
| `COLOR_GREEN` | COLOR_GREEN |  | 298 |
| `COLOR_RED` | COLOR_RED |  | 299 |
| `CONE` | CONE |  | 300 |
| `CUBE` | CUBE |  | 301 |
| `CURVE_BEZCIRCLE` | CURVE_BEZCIRCLE |  | 302 |
| `CURVE_BEZCURVE` | CURVE_BEZCURVE |  | 303 |
| `CURVE_NCIRCLE` | CURVE_NCIRCLE |  | 304 |
| `CURVE_NCURVE` | CURVE_NCURVE |  | 305 |
| `CURVE_PATH` | CURVE_PATH |  | 306 |
| `CURVES` | CURVES |  | 307 |
| `EMPTY_ARROWS` | EMPTY_ARROWS |  | 308 |
| `EMPTY_AXIS` | EMPTY_AXIS |  | 309 |
| `EMPTY_SINGLE_ARROW` | EMPTY_SINGLE_ARROW |  | 310 |
| `MESH_CAPSULE` | MESH_CAPSULE |  | 311 |
| `MESH_CIRCLE` | MESH_CIRCLE |  | 312 |
| `MESH_CONE` | MESH_CONE |  | 313 |
| `MESH_CUBE` | MESH_CUBE |  | 314 |
| `MESH_CYLINDER` | MESH_CYLINDER |  | 315 |
| `MESH_GRID` | MESH_GRID |  | 316 |
| `MESH_ICOSPHERE` | MESH_ICOSPHERE |  | 317 |
| `MESH_MONKEY` | MESH_MONKEY |  | 318 |
| `MESH_PLANE` | MESH_PLANE |  | 319 |
| `MESH_TORUS` | MESH_TORUS |  | 320 |
| `MESH_UVSPHERE` | MESH_UVSPHERE |  | 321 |
| `META_BALL` | META_BALL |  | 322 |
| `META_CAPSULE` | META_CAPSULE |  | 323 |
| `META_CUBE` | META_CUBE |  | 324 |
| `META_ELLIPSOID` | META_ELLIPSOID |  | 325 |
| `META_PLANE` | META_PLANE |  | 326 |
| `MONKEY` | MONKEY |  | 327 |
| `SPHERE` | SPHERE |  | 328 |
| `STROKE` | STROKE |  | 329 |
| `SURFACE_NCIRCLE` | SURFACE_NCIRCLE |  | 330 |
| `SURFACE_NCURVE` | SURFACE_NCURVE |  | 331 |
| `SURFACE_NCYLINDER` | SURFACE_NCYLINDER |  | 332 |
| `SURFACE_NSPHERE` | SURFACE_NSPHERE |  | 333 |
| `SURFACE_NSURFACE` | SURFACE_NSURFACE |  | 334 |
| `SURFACE_NTORUS` | SURFACE_NTORUS |  | 335 |
| `TRIA_DOWN_BAR` | TRIA_DOWN_BAR |  | 336 |
| `TRIA_LEFT_BAR` | TRIA_LEFT_BAR |  | 337 |
| `TRIA_RIGHT_BAR` | TRIA_RIGHT_BAR |  | 338 |
| `TRIA_UP_BAR` | TRIA_UP_BAR |  | 339 |
| `AREA_DOCK` | AREA_DOCK |  | 340 |
| `AREA_JOIN_DOWN` | AREA_JOIN_DOWN |  | 341 |
| `AREA_JOIN_LEFT` | AREA_JOIN_LEFT |  | 342 |
| `AREA_JOIN_UP` | AREA_JOIN_UP |  | 343 |
| `AREA_JOIN` | AREA_JOIN |  | 344 |
| `AREA_SWAP` | AREA_SWAP |  | 345 |
| `FORCE_BOID` | FORCE_BOID |  | 346 |
| `FORCE_CHARGE` | FORCE_CHARGE |  | 347 |
| `FORCE_CURVE` | FORCE_CURVE |  | 348 |
| `FORCE_DRAG` | FORCE_DRAG |  | 349 |
| `FORCE_FLUIDFLOW` | FORCE_FLUIDFLOW |  | 350 |
| `FORCE_FORCE` | FORCE_FORCE |  | 351 |
| `FORCE_HARMONIC` | FORCE_HARMONIC |  | 352 |
| `FORCE_LENNARDJONES` | FORCE_LENNARDJONES |  | 353 |
| `FORCE_MAGNETIC` | FORCE_MAGNETIC |  | 354 |
| `FORCE_TEXTURE` | FORCE_TEXTURE |  | 355 |
| `FORCE_TURBULENCE` | FORCE_TURBULENCE |  | 356 |
| `FORCE_VORTEX` | FORCE_VORTEX |  | 357 |
| `FORCE_WIND` | FORCE_WIND |  | 358 |
| `IMAGE_BACKGROUND` | IMAGE_BACKGROUND |  | 359 |
| `IMAGE_PLANE` | IMAGE_PLANE |  | 360 |
| `IMAGE_REFERENCE` | IMAGE_REFERENCE |  | 361 |
| `RIGID_BODY_CONSTRAINT` | RIGID_BODY_CONSTRAINT |  | 362 |
| `RIGID_BODY` | RIGID_BODY |  | 363 |
| `SPLIT_HORIZONTAL` | SPLIT_HORIZONTAL |  | 364 |
| `SPLIT_VERTICAL` | SPLIT_VERTICAL |  | 365 |
| `ANCHOR_BOTTOM` | ANCHOR_BOTTOM |  | 366 |
| `ANCHOR_CENTER` | ANCHOR_CENTER |  | 367 |
| `ANCHOR_LEFT` | ANCHOR_LEFT |  | 368 |
| `ANCHOR_RIGHT` | ANCHOR_RIGHT |  | 369 |
| `ANCHOR_TOP` | ANCHOR_TOP |  | 370 |
| `NODE_CORNER` | NODE_CORNER |  | 371 |
| `NODE_INSERT_OFF` | NODE_INSERT_OFF |  | 372 |
| `NODE_INSERT_ON` | NODE_INSERT_ON |  | 373 |
| `NODE_SIDE` | NODE_SIDE |  | 374 |
| `NODE_TOP` | NODE_TOP |  | 375 |
| `SELECT_EXTEND` | SELECT_EXTEND |  | 376 |
| `SELECT_SET` | SELECT_SET |  | 377 |
| `SELECT_SUBTRACT` | SELECT_SUBTRACT |  | 378 |
| `ALIGN_BOTTOM` | ALIGN_BOTTOM |  | 379 |
| `ALIGN_CENTER` | ALIGN_CENTER |  | 380 |
| `ALIGN_FLUSH` | ALIGN_FLUSH |  | 381 |
| `ALIGN_JUSTIFY` | ALIGN_JUSTIFY |  | 382 |
| `ALIGN_LEFT` | ALIGN_LEFT |  | 383 |
| `ALIGN_MIDDLE` | ALIGN_MIDDLE |  | 384 |
| `ALIGN_RIGHT` | ALIGN_RIGHT |  | 385 |
| `ALIGN_TOP` | ALIGN_TOP |  | 386 |
| `BOLD` | BOLD |  | 387 |
| `ITALIC` | ITALIC |  | 388 |
| `LINENUMBERS_OFF` | LINENUMBERS_OFF |  | 389 |
| `LINENUMBERS_ON` | LINENUMBERS_ON |  | 390 |
| `SCRIPTPLUGINS` | SCRIPTPLUGINS |  | 391 |
| `SMALL_CAPS` | SMALL_CAPS |  | 392 |
| `SYNTAX_OFF` | SYNTAX_OFF |  | 393 |
| `SYNTAX_ON` | SYNTAX_ON |  | 394 |
| `UNDERLINE` | UNDERLINE |  | 395 |
| `WORDWRAP_OFF` | WORDWRAP_OFF |  | 396 |
| `WORDWRAP_ON` | WORDWRAP_ON |  | 397 |
| `CON_ACTION` | CON_ACTION |  | 398 |
| `CON_ARMATURE` | CON_ARMATURE |  | 399 |
| `CON_CAMERASOLVER` | CON_CAMERASOLVER |  | 400 |
| `CON_CHILDOF` | CON_CHILDOF |  | 401 |
| `CON_CLAMPTO` | CON_CLAMPTO |  | 402 |
| `CON_DISTLIMIT` | CON_DISTLIMIT |  | 403 |
| `CON_FLOOR` | CON_FLOOR |  | 404 |
| `CON_FOLLOWPATH` | CON_FOLLOWPATH |  | 405 |
| `CON_FOLLOWTRACK` | CON_FOLLOWTRACK |  | 406 |
| `CON_KINEMATIC` | CON_KINEMATIC |  | 407 |
| `CON_LOCKTRACK` | CON_LOCKTRACK |  | 408 |
| `CON_LOCLIKE` | CON_LOCLIKE |  | 409 |
| `CON_LOCLIMIT` | CON_LOCLIMIT |  | 410 |
| `CON_OBJECTSOLVER` | CON_OBJECTSOLVER |  | 411 |
| `CON_PIVOT` | CON_PIVOT |  | 412 |
| `CON_ROTLIKE` | CON_ROTLIKE |  | 413 |
| `CON_ROTLIMIT` | CON_ROTLIMIT |  | 414 |
| `CON_SAMEVOL` | CON_SAMEVOL |  | 415 |
| `CON_SHRINKWRAP` | CON_SHRINKWRAP |  | 416 |
| `CON_SIZELIKE` | CON_SIZELIKE |  | 417 |
| `CON_SIZELIMIT` | CON_SIZELIMIT |  | 418 |
| `CON_SPLINEIK` | CON_SPLINEIK |  | 419 |
| `CON_STRETCHTO` | CON_STRETCHTO |  | 420 |
| `CON_TRACKTO` | CON_TRACKTO |  | 421 |
| `CON_TRANSFORM_CACHE` | CON_TRANSFORM_CACHE |  | 422 |
| `CON_TRANSFORM` | CON_TRANSFORM |  | 423 |
| `CON_TRANSLIKE` | CON_TRANSLIKE |  | 424 |
| `HOOK` | HOOK |  | 425 |
| `MOD_ARMATURE` | MOD_ARMATURE |  | 426 |
| `MOD_ARRAY` | MOD_ARRAY |  | 427 |
| `MOD_BEVEL` | MOD_BEVEL |  | 428 |
| `MOD_BOOLEAN` | MOD_BOOLEAN |  | 429 |
| `MOD_BUILD` | MOD_BUILD |  | 430 |
| `MOD_CAST` | MOD_CAST |  | 431 |
| `MOD_CLOTH` | MOD_CLOTH |  | 432 |
| `MOD_CURVE` | MOD_CURVE |  | 433 |
| `MOD_DASH` | MOD_DASH |  | 434 |
| `MOD_DATA_TRANSFER` | MOD_DATA_TRANSFER |  | 435 |
| `MOD_DECIM` | MOD_DECIM |  | 436 |
| `MOD_DISPLACE` | MOD_DISPLACE |  | 437 |
| `MOD_DYNAMICPAINT` | MOD_DYNAMICPAINT |  | 438 |
| `MOD_EDGESPLIT` | MOD_EDGESPLIT |  | 439 |
| `MOD_ENVELOPE` | MOD_ENVELOPE |  | 440 |
| `MOD_EXPLODE` | MOD_EXPLODE |  | 441 |
| `MOD_FLUID` | MOD_FLUID |  | 442 |
| `MOD_FLUIDSIM` | MOD_FLUIDSIM |  | 443 |
| `MOD_HUE_SATURATION` | MOD_HUE_SATURATION |  | 444 |
| `MOD_INSTANCE` | MOD_INSTANCE |  | 445 |
| `MOD_LATTICE` | MOD_LATTICE |  | 446 |
| `MOD_LENGTH` | MOD_LENGTH |  | 447 |
| `MOD_LINEART` | MOD_LINEART |  | 448 |
| `MOD_MASK` | MOD_MASK |  | 449 |
| `MOD_MESHDEFORM` | MOD_MESHDEFORM |  | 450 |
| `MOD_MIRROR` | MOD_MIRROR |  | 451 |
| `MOD_MULTIRES` | MOD_MULTIRES |  | 452 |
| `MOD_NOISE` | MOD_NOISE |  | 453 |
| `MOD_NORMALEDIT` | MOD_NORMALEDIT |  | 454 |
| `MOD_OCEAN` | MOD_OCEAN |  | 455 |
| `MOD_OFFSET` | MOD_OFFSET |  | 456 |
| `MOD_OPACITY` | MOD_OPACITY |  | 457 |
| `MOD_OUTLINE` | MOD_OUTLINE |  | 458 |
| `MOD_PARTICLE_INSTANCE` | MOD_PARTICLE_INSTANCE |  | 459 |
| `MOD_PARTICLES` | MOD_PARTICLES |  | 460 |
| `MOD_PHYSICS` | MOD_PHYSICS |  | 461 |
| `MOD_REMESH` | MOD_REMESH |  | 462 |
| `MOD_SCREW` | MOD_SCREW |  | 463 |
| `MOD_SHRINKWRAP` | MOD_SHRINKWRAP |  | 464 |
| `MOD_SIMPLEDEFORM` | MOD_SIMPLEDEFORM |  | 465 |
| `MOD_SIMPLIFY` | MOD_SIMPLIFY |  | 466 |
| `MOD_SKIN` | MOD_SKIN |  | 467 |
| `MOD_SMOOTH` | MOD_SMOOTH |  | 468 |
| `MOD_SOFT` | MOD_SOFT |  | 469 |
| `MOD_SOLIDIFY` | MOD_SOLIDIFY |  | 470 |
| `MOD_SUBSURF` | MOD_SUBSURF |  | 471 |
| `MOD_THICKNESS` | MOD_THICKNESS |  | 472 |
| `MOD_TIME` | MOD_TIME |  | 473 |
| `MOD_TINT` | MOD_TINT |  | 474 |
| `MOD_TRIANGULATE` | MOD_TRIANGULATE |  | 475 |
| `MOD_UVPROJECT` | MOD_UVPROJECT |  | 476 |
| `MOD_VERTEX_WEIGHT` | MOD_VERTEX_WEIGHT |  | 477 |
| `MOD_WARP` | MOD_WARP |  | 478 |
| `MOD_WAVE` | MOD_WAVE |  | 479 |
| `MOD_WIREFRAME` | MOD_WIREFRAME |  | 480 |
| `MODIFIER_DATA` | MODIFIER_DATA |  | 481 |
| `ACTION_SLOT` | ACTION_SLOT |  | 482 |
| `ACTION_TWEAK` | ACTION_TWEAK |  | 483 |
| `DRIVER` | DRIVER |  | 484 |
| `FF` | FF |  | 485 |
| `FRAME_NEXT` | FRAME_NEXT |  | 486 |
| `FRAME_PREV` | FRAME_PREV |  | 487 |
| `HANDLE_ALIGNED` | HANDLE_ALIGNED |  | 488 |
| `HANDLE_AUTO` | HANDLE_AUTO |  | 489 |
| `HANDLE_AUTOCLAMPED` | HANDLE_AUTOCLAMPED |  | 490 |
| `HANDLE_FREE` | HANDLE_FREE |  | 491 |
| `HANDLE_VECTOR` | HANDLE_VECTOR |  | 492 |
| `IPO_BACK` | IPO_BACK |  | 493 |
| `IPO_BEZIER` | IPO_BEZIER |  | 494 |
| `IPO_BOUNCE` | IPO_BOUNCE |  | 495 |
| `IPO_CIRC` | IPO_CIRC |  | 496 |
| `IPO_CONSTANT` | IPO_CONSTANT |  | 497 |
| `IPO_CUBIC` | IPO_CUBIC |  | 498 |
| `IPO_EASE_IN_OUT` | IPO_EASE_IN_OUT |  | 499 |
| `IPO_EASE_IN` | IPO_EASE_IN |  | 500 |
| `IPO_EASE_OUT` | IPO_EASE_OUT |  | 501 |
| `IPO_ELASTIC` | IPO_ELASTIC |  | 502 |
| `IPO_EXPO` | IPO_EXPO |  | 503 |
| `IPO_LINEAR` | IPO_LINEAR |  | 504 |
| `IPO_QUAD` | IPO_QUAD |  | 505 |
| `IPO_QUART` | IPO_QUART |  | 506 |
| `IPO_QUINT` | IPO_QUINT |  | 507 |
| `IPO_SINE` | IPO_SINE |  | 508 |
| `KEY_DEHLT` | KEY_DEHLT |  | 509 |
| `KEY_HLT` | KEY_HLT |  | 510 |
| `KEYFRAME_HLT` | KEYFRAME_HLT |  | 511 |
| `KEYFRAME` | KEYFRAME |  | 512 |
| `KEYINGSET` | KEYINGSET |  | 513 |
| `MARKER_HLT` | MARKER_HLT |  | 514 |
| `MARKER` | MARKER |  | 515 |
| `MUTE_IPO_OFF` | MUTE_IPO_OFF |  | 516 |
| `MUTE_IPO_ON` | MUTE_IPO_ON |  | 517 |
| `NEXT_KEYFRAME` | NEXT_KEYFRAME |  | 518 |
| `NLA_PUSHDOWN` | NLA_PUSHDOWN |  | 519 |
| `NORMALIZE_FCURVES` | NORMALIZE_FCURVES |  | 520 |
| `ORIENTATION_PARENT` | ORIENTATION_PARENT |  | 521 |
| `PAUSE` | PAUSE |  | 522 |
| `PLAY_REVERSE` | PLAY_REVERSE |  | 523 |
| `PLAY_SOUND` | PLAY_SOUND |  | 524 |
| `PLAY` | PLAY |  | 525 |
| `PMARKER_ACT` | PMARKER_ACT |  | 526 |
| `PMARKER_SEL` | PMARKER_SEL |  | 527 |
| `PMARKER` | PMARKER |  | 528 |
| `PREV_KEYFRAME` | PREV_KEYFRAME |  | 529 |
| `PREVIEW_RANGE` | PREVIEW_RANGE |  | 530 |
| `REC` | REC |  | 531 |
| `REW` | REW |  | 532 |
| `SOLO_OFF` | SOLO_OFF |  | 533 |
| `SOLO_ON` | SOLO_ON |  | 534 |
| `CENTER_ONLY` | CENTER_ONLY |  | 535 |
| `CURSOR` | CURSOR |  | 536 |
| `EDGESEL` | EDGESEL |  | 537 |
| `FACE_CORNER` | FACE_CORNER |  | 538 |
| `FACESEL` | FACESEL |  | 539 |
| `INVERSESQUARECURVE` | INVERSESQUARECURVE |  | 540 |
| `LINCURVE` | LINCURVE |  | 541 |
| `NOCURVE` | NOCURVE |  | 542 |
| `PARTICLE_PATH` | PARTICLE_PATH |  | 543 |
| `PARTICLE_POINT` | PARTICLE_POINT |  | 544 |
| `PARTICLE_TIP` | PARTICLE_TIP |  | 545 |
| `PIVOT_ACTIVE` | PIVOT_ACTIVE |  | 546 |
| `PIVOT_BOUNDBOX` | PIVOT_BOUNDBOX |  | 547 |
| `PIVOT_CURSOR` | PIVOT_CURSOR |  | 548 |
| `PIVOT_INDIVIDUAL` | PIVOT_INDIVIDUAL |  | 549 |
| `PIVOT_MEDIAN` | PIVOT_MEDIAN |  | 550 |
| `PROP_CON` | PROP_CON |  | 551 |
| `PROP_OFF` | PROP_OFF |  | 552 |
| `PROP_ON` | PROP_ON |  | 553 |
| `PROP_PROJECTED` | PROP_PROJECTED |  | 554 |
| `RNDCURVE` | RNDCURVE |  | 555 |
| `ROOTCURVE` | ROOTCURVE |  | 556 |
| `SHARPCURVE` | SHARPCURVE |  | 557 |
| `SMOOTHCURVE` | SMOOTHCURVE |  | 558 |
| `SPHERECURVE` | SPHERECURVE |  | 559 |
| `VERTEXSEL` | VERTEXSEL |  | 560 |
| `SNAP_EDGE` | SNAP_EDGE |  | 561 |
| `SNAP_FACE_CENTER` | SNAP_FACE_CENTER |  | 562 |
| `SNAP_FACE_NEAREST` | SNAP_FACE_NEAREST |  | 563 |
| `SNAP_FACE` | SNAP_FACE |  | 564 |
| `SNAP_GRID` | SNAP_GRID |  | 565 |
| `SNAP_INCREMENT` | SNAP_INCREMENT |  | 566 |
| `SNAP_MIDPOINT` | SNAP_MIDPOINT |  | 567 |
| `SNAP_NORMAL` | SNAP_NORMAL |  | 568 |
| `SNAP_PEEL_OBJECT` | SNAP_PEEL_OBJECT |  | 569 |
| `SNAP_PERPENDICULAR` | SNAP_PERPENDICULAR |  | 570 |
| `SNAP_VERTEX` | SNAP_VERTEX |  | 571 |
| `SNAP_VOLUME` | SNAP_VOLUME |  | 572 |
| `STICKY_UVS_DISABLE` | STICKY_UVS_DISABLE |  | 573 |
| `STICKY_UVS_LOC` | STICKY_UVS_LOC |  | 574 |
| `STICKY_UVS_VERT` | STICKY_UVS_VERT |  | 575 |
| `ORIENTATION_GIMBAL` | ORIENTATION_GIMBAL |  | 576 |
| `ORIENTATION_GLOBAL` | ORIENTATION_GLOBAL |  | 577 |
| `ORIENTATION_LOCAL` | ORIENTATION_LOCAL |  | 578 |
| `ORIENTATION_NORMAL` | ORIENTATION_NORMAL |  | 579 |
| `ORIENTATION_VIEW` | ORIENTATION_VIEW |  | 580 |
| `COPYDOWN` | COPYDOWN |  | 581 |
| `FIXED_SIZE` | FIXED_SIZE |  | 582 |
| `GIZMO` | GIZMO |  | 583 |
| `GP_CAPS_FLAT` | GP_CAPS_FLAT |  | 584 |
| `GP_CAPS_ROUND` | GP_CAPS_ROUND |  | 585 |
| `NORMALS_FACE` | NORMALS_FACE |  | 586 |
| `NORMALS_VERTEX_FACE` | NORMALS_VERTEX_FACE |  | 587 |
| `NORMALS_VERTEX` | NORMALS_VERTEX |  | 588 |
| `OBJECT_ORIGIN` | OBJECT_ORIGIN |  | 589 |
| `ORIENTATION_CURSOR` | ORIENTATION_CURSOR |  | 590 |
| `PASTEDOWN` | PASTEDOWN |  | 591 |
| `PASTEFLIPDOWN` | PASTEFLIPDOWN |  | 592 |
| `PASTEFLIPUP` | PASTEFLIPUP |  | 593 |
| `TRANSFORM_ORIGINS` | TRANSFORM_ORIGINS |  | 594 |
| `UV_EDGESEL` | UV_EDGESEL |  | 595 |
| `UV_FACESEL` | UV_FACESEL |  | 596 |
| `UV_ISLANDSEL` | UV_ISLANDSEL |  | 597 |
| `UV_SYNC_SELECT` | UV_SYNC_SELECT |  | 598 |
| `UV_VERTEXSEL` | UV_VERTEXSEL |  | 599 |
| `AXIS_FRONT` | AXIS_FRONT |  | 600 |
| `AXIS_SIDE` | AXIS_SIDE |  | 601 |
| `AXIS_TOP` | AXIS_TOP |  | 602 |
| `GRID` | GRID |  | 603 |
| `LAYER_ACTIVE` | LAYER_ACTIVE |  | 604 |
| `LAYER_USED` | LAYER_USED |  | 605 |
| `LOCKVIEW_OFF` | LOCKVIEW_OFF |  | 606 |
| `LOCKVIEW_ON` | LOCKVIEW_ON |  | 607 |
| `OVERLAY` | OVERLAY |  | 608 |
| `SHADING_BBOX` | SHADING_BBOX |  | 609 |
| `SHADING_RENDERED` | SHADING_RENDERED |  | 610 |
| `SHADING_SOLID` | SHADING_SOLID |  | 611 |
| `SHADING_TEXTURE` | SHADING_TEXTURE |  | 612 |
| `SHADING_WIRE` | SHADING_WIRE |  | 613 |
| `XRAY` | XRAY |  | 614 |
| `VIEW_CAMERA_UNSELECTED` | VIEW_CAMERA_UNSELECTED |  | 615 |
| `VIEW_CAMERA` | VIEW_CAMERA |  | 616 |
| `VIEW_LOCKED` | VIEW_LOCKED |  | 617 |
| `VIEW_ORTHO` | VIEW_ORTHO |  | 618 |
| `VIEW_PAN` | VIEW_PAN |  | 619 |
| `VIEW_PERSPECTIVE` | VIEW_PERSPECTIVE |  | 620 |
| `VIEW_UNLOCKED` | VIEW_UNLOCKED |  | 621 |
| `VIEW_ZOOM` | VIEW_ZOOM |  | 622 |
| `FILE_ALIAS` | FILE_ALIAS |  | 623 |
| `FILE_FOLDER` | FILE_FOLDER |  | 624 |
| `FOLDER_REDIRECT` | FOLDER_REDIRECT |  | 625 |
| `APPEND_BLEND` | APPEND_BLEND |  | 626 |
| `BACK` | BACK |  | 627 |
| `BOOKMARKS` | BOOKMARKS |  | 628 |
| `CURRENT_FILE` | CURRENT_FILE |  | 629 |
| `DESKTOP` | DESKTOP |  | 630 |
| `DISC` | DISC |  | 631 |
| `DISK_DRIVE` | DISK_DRIVE |  | 632 |
| `DOCUMENTS` | DOCUMENTS |  | 633 |
| `EXPORT` | EXPORT |  | 634 |
| `EXTERNAL_DRIVE` | EXTERNAL_DRIVE |  | 635 |
| `FILE_3D` | FILE_3D |  | 636 |
| `FILE_ARCHIVE` | FILE_ARCHIVE |  | 637 |
| `FILE_BACKUP` | FILE_BACKUP |  | 638 |
| `FILE_BLANK` | FILE_BLANK |  | 639 |
| `FILE_BLEND` | FILE_BLEND |  | 640 |
| `FILE_CACHE` | FILE_CACHE |  | 641 |
| `FILE_FONT` | FILE_FONT |  | 642 |
| `FILE_HIDDEN` | FILE_HIDDEN |  | 643 |
| `FILE_IMAGE` | FILE_IMAGE |  | 644 |
| `FILE_MOVIE` | FILE_MOVIE |  | 645 |
| `FILE_PARENT` | FILE_PARENT |  | 646 |
| `FILE_REFRESH` | FILE_REFRESH |  | 647 |
| `FILE_SCRIPT` | FILE_SCRIPT |  | 648 |
| `FILE_SOUND` | FILE_SOUND |  | 649 |
| `FILE_TEXT` | FILE_TEXT |  | 650 |
| `FILE_VOLUME` | FILE_VOLUME |  | 651 |
| `FILTER` | FILTER |  | 652 |
| `FONTPREVIEW` | FONTPREVIEW |  | 653 |
| `FORWARD` | FORWARD |  | 654 |
| `HOME` | HOME |  | 655 |
| `IMGDISPLAY` | IMGDISPLAY |  | 656 |
| `IMPORT` | IMPORT |  | 657 |
| `LINK_BLEND` | LINK_BLEND |  | 658 |
| `LONGDISPLAY` | LONGDISPLAY |  | 659 |
| `LOOP_BACK` | LOOP_BACK |  | 660 |
| `LOOP_FORWARDS` | LOOP_FORWARDS |  | 661 |
| `NETWORK_DRIVE` | NETWORK_DRIVE |  | 662 |
| `NEWFOLDER` | NEWFOLDER |  | 663 |
| `SETTINGS` | SETTINGS |  | 664 |
| `SHORTDISPLAY` | SHORTDISPLAY |  | 665 |
| `SORT_ASC` | SORT_ASC |  | 666 |
| `SORT_DESC` | SORT_DESC |  | 667 |
| `SORTALPHA` | SORTALPHA |  | 668 |
| `SORTBYEXT` | SORTBYEXT |  | 669 |
| `SORTSIZE` | SORTSIZE |  | 670 |
| `SORTTIME` | SORTTIME |  | 671 |
| `SYSTEM` | SYSTEM |  | 672 |
| `TAG` | TAG |  | 673 |
| `TEMP` | TEMP |  | 674 |
| `ALIASED` | ALIASED |  | 675 |
| `ANTIALIASED` | ANTIALIASED |  | 676 |
| `MAT_SPHERE_SKY` | MAT_SPHERE_SKY |  | 677 |
| `MATCLOTH` | MATCLOTH |  | 678 |
| `MATCUBE` | MATCUBE |  | 679 |
| `MATFLUID` | MATFLUID |  | 680 |
| `MATPLANE` | MATPLANE |  | 681 |
| `MATSHADERBALL` | MATSHADERBALL |  | 682 |
| `MATSPHERE` | MATSPHERE |  | 683 |
| `SEQ_CHROMA_SCOPE` | SEQ_CHROMA_SCOPE |  | 684 |
| `SEQ_HISTOGRAM` | SEQ_HISTOGRAM |  | 685 |
| `SEQ_LUMA_WAVEFORM` | SEQ_LUMA_WAVEFORM |  | 686 |
| `SEQ_PREVIEW` | SEQ_PREVIEW |  | 687 |
| `SEQ_SEQUENCER` | SEQ_SEQUENCER |  | 688 |
| `SEQ_SPLITVIEW` | SEQ_SPLITVIEW |  | 689 |
| `SEQ_STRIP_DUPLICATE` | SEQ_STRIP_DUPLICATE |  | 690 |
| `SEQ_STRIP_META` | SEQ_STRIP_META |  | 691 |
| `IMAGE_ALPHA` | IMAGE_ALPHA |  | 692 |
| `IMAGE_RGB_ALPHA` | IMAGE_RGB_ALPHA |  | 693 |
| `IMAGE_RGB` | IMAGE_RGB |  | 694 |
| `IMAGE_ZDEPTH` | IMAGE_ZDEPTH |  | 695 |
| `BLENDER_LOGO_LARGE` | BLENDER_LOGO_LARGE |  | 696 |
| `CANCEL_LARGE` | CANCEL_LARGE |  | 697 |
| `DISC_LARGE` | DISC_LARGE |  | 698 |
| `DISK_DRIVE_LARGE` | DISK_DRIVE_LARGE |  | 699 |
| `EXTERNAL_DRIVE_LARGE` | EXTERNAL_DRIVE_LARGE |  | 700 |
| `FILE_FOLDER_LARGE` | FILE_FOLDER_LARGE |  | 701 |
| `FILE_LARGE` | FILE_LARGE |  | 702 |
| `FILE_PARENT_LARGE` | FILE_PARENT_LARGE |  | 703 |
| `INFO_LARGE` | INFO_LARGE |  | 704 |
| `NETWORK_DRIVE_LARGE` | NETWORK_DRIVE_LARGE |  | 705 |
| `QUESTION_LARGE` | QUESTION_LARGE |  | 706 |
| `WARNING_LARGE` | WARNING_LARGE |  | 707 |
| `KEY_BACKSPACE_FILLED` | KEY_BACKSPACE_FILLED |  | 708 |
| `KEY_BACKSPACE` | KEY_BACKSPACE |  | 709 |
| `KEY_COMMAND_FILLED` | KEY_COMMAND_FILLED |  | 710 |
| `KEY_COMMAND` | KEY_COMMAND |  | 711 |
| `KEY_CONTROL_FILLED` | KEY_CONTROL_FILLED |  | 712 |
| `KEY_CONTROL` | KEY_CONTROL |  | 713 |
| `KEY_EMPTY1_FILLED` | KEY_EMPTY1_FILLED |  | 714 |
| `KEY_EMPTY1` | KEY_EMPTY1 |  | 715 |
| `KEY_EMPTY2_FILLED` | KEY_EMPTY2_FILLED |  | 716 |
| `KEY_EMPTY2` | KEY_EMPTY2 |  | 717 |
| `KEY_EMPTY3_FILLED` | KEY_EMPTY3_FILLED |  | 718 |
| `KEY_EMPTY3` | KEY_EMPTY3 |  | 719 |
| `KEY_MENU_FILLED` | KEY_MENU_FILLED |  | 720 |
| `KEY_MENU` | KEY_MENU |  | 721 |
| `KEY_OPTION_FILLED` | KEY_OPTION_FILLED |  | 722 |
| `KEY_OPTION` | KEY_OPTION |  | 723 |
| `KEY_RETURN_FILLED` | KEY_RETURN_FILLED |  | 724 |
| `KEY_RETURN` | KEY_RETURN |  | 725 |
| `KEY_RING_FILLED` | KEY_RING_FILLED |  | 726 |
| `KEY_RING` | KEY_RING |  | 727 |
| `KEY_SHIFT_FILLED` | KEY_SHIFT_FILLED |  | 728 |
| `KEY_SHIFT` | KEY_SHIFT |  | 729 |
| `KEY_TAB_FILLED` | KEY_TAB_FILLED |  | 730 |
| `KEY_TAB` | KEY_TAB |  | 731 |
| `KEY_WINDOWS_FILLED` | KEY_WINDOWS_FILLED |  | 732 |
| `KEY_WINDOWS` | KEY_WINDOWS |  | 733 |
| `FUND` | FUND |  | 734 |
| `HEART` | HEART |  | 735 |
| `INTERNET_OFFLINE` | INTERNET_OFFLINE |  | 736 |
| `INTERNET` | INTERNET |  | 737 |
| `USER` | USER |  | 738 |
| `EXPERIMENTAL` | EXPERIMENTAL |  | 739 |
| `MEMORY` | MEMORY |  | 740 |
| `KEYTYPE_KEYFRAME_VEC` | KEYTYPE_KEYFRAME_VEC |  | 742 |
| `KEYTYPE_BREAKDOWN_VEC` | KEYTYPE_BREAKDOWN_VEC |  | 743 |
| `KEYTYPE_EXTREME_VEC` | KEYTYPE_EXTREME_VEC |  | 744 |
| `KEYTYPE_JITTER_VEC` | KEYTYPE_JITTER_VEC |  | 745 |
| `KEYTYPE_MOVING_HOLD_VEC` | KEYTYPE_MOVING_HOLD_VEC |  | 746 |
| `KEYTYPE_GENERATED_VEC` | KEYTYPE_GENERATED_VEC |  | 747 |
| `HANDLETYPE_FREE_VEC` | HANDLETYPE_FREE_VEC |  | 748 |
| `HANDLETYPE_ALIGNED_VEC` | HANDLETYPE_ALIGNED_VEC |  | 749 |
| `HANDLETYPE_VECTOR_VEC` | HANDLETYPE_VECTOR_VEC |  | 750 |
| `HANDLETYPE_AUTO_VEC` | HANDLETYPE_AUTO_VEC |  | 751 |
| `HANDLETYPE_AUTO_CLAMP_VEC` | HANDLETYPE_AUTO_CLAMP_VEC |  | 752 |
| `COLORSET_01_VEC` | COLORSET_01_VEC |  | 753 |
| `COLORSET_02_VEC` | COLORSET_02_VEC |  | 754 |
| `COLORSET_03_VEC` | COLORSET_03_VEC |  | 755 |
| `COLORSET_04_VEC` | COLORSET_04_VEC |  | 756 |
| `COLORSET_05_VEC` | COLORSET_05_VEC |  | 757 |
| `COLORSET_06_VEC` | COLORSET_06_VEC |  | 758 |
| `COLORSET_07_VEC` | COLORSET_07_VEC |  | 759 |
| `COLORSET_08_VEC` | COLORSET_08_VEC |  | 760 |
| `COLORSET_09_VEC` | COLORSET_09_VEC |  | 761 |
| `COLORSET_10_VEC` | COLORSET_10_VEC |  | 762 |
| `COLORSET_11_VEC` | COLORSET_11_VEC |  | 763 |
| `COLORSET_12_VEC` | COLORSET_12_VEC |  | 764 |
| `COLORSET_13_VEC` | COLORSET_13_VEC |  | 765 |
| `COLORSET_14_VEC` | COLORSET_14_VEC |  | 766 |
| `COLORSET_15_VEC` | COLORSET_15_VEC |  | 767 |
| `COLORSET_16_VEC` | COLORSET_16_VEC |  | 768 |
| `COLORSET_17_VEC` | COLORSET_17_VEC |  | 769 |
| `COLORSET_18_VEC` | COLORSET_18_VEC |  | 770 |
| `COLORSET_19_VEC` | COLORSET_19_VEC |  | 771 |
| `COLORSET_20_VEC` | COLORSET_20_VEC |  | 772 |
| `COLLECTION_COLOR_01` | COLLECTION_COLOR_01 |  | 773 |
| `COLLECTION_COLOR_02` | COLLECTION_COLOR_02 |  | 774 |
| `COLLECTION_COLOR_03` | COLLECTION_COLOR_03 |  | 775 |
| `COLLECTION_COLOR_04` | COLLECTION_COLOR_04 |  | 776 |
| `COLLECTION_COLOR_05` | COLLECTION_COLOR_05 |  | 777 |
| `COLLECTION_COLOR_06` | COLLECTION_COLOR_06 |  | 778 |
| `COLLECTION_COLOR_07` | COLLECTION_COLOR_07 |  | 779 |
| `COLLECTION_COLOR_08` | COLLECTION_COLOR_08 |  | 780 |
| `STRIP_COLOR_01` | STRIP_COLOR_01 |  | 781 |
| `STRIP_COLOR_02` | STRIP_COLOR_02 |  | 782 |
| `STRIP_COLOR_03` | STRIP_COLOR_03 |  | 783 |
| `STRIP_COLOR_04` | STRIP_COLOR_04 |  | 784 |
| `STRIP_COLOR_05` | STRIP_COLOR_05 |  | 785 |
| `STRIP_COLOR_06` | STRIP_COLOR_06 |  | 786 |
| `STRIP_COLOR_07` | STRIP_COLOR_07 |  | 787 |
| `STRIP_COLOR_08` | STRIP_COLOR_08 |  | 788 |
| `STRIP_COLOR_09` | STRIP_COLOR_09 |  | 789 |
| `LIBRARY_DATA_INDIRECT` | LIBRARY_DATA_INDIRECT |  | 790 |
| `LIBRARY_DATA_OVERRIDE_NONEDITABLE` | LIBRARY_DATA_OVERRIDE_NONEDITABLE |  | 791 |
| `LAYERGROUP_COLOR_01` | LAYERGROUP_COLOR_01 |  | 792 |
| `LAYERGROUP_COLOR_02` | LAYERGROUP_COLOR_02 |  | 793 |
| `LAYERGROUP_COLOR_03` | LAYERGROUP_COLOR_03 |  | 794 |
| `LAYERGROUP_COLOR_04` | LAYERGROUP_COLOR_04 |  | 795 |
| `LAYERGROUP_COLOR_05` | LAYERGROUP_COLOR_05 |  | 796 |
| `LAYERGROUP_COLOR_06` | LAYERGROUP_COLOR_06 |  | 797 |
| `LAYERGROUP_COLOR_07` | LAYERGROUP_COLOR_07 |  | 798 |
| `LAYERGROUP_COLOR_08` | LAYERGROUP_COLOR_08 |  | 799 |
| `EVENT_A` | EVENT_A |  | 800 |
| `EVENT_B` | EVENT_B |  | 801 |
| `EVENT_C` | EVENT_C |  | 802 |
| `EVENT_D` | EVENT_D |  | 803 |
| `EVENT_E` | EVENT_E |  | 804 |
| `EVENT_F` | EVENT_F |  | 805 |
| `EVENT_G` | EVENT_G |  | 806 |
| `EVENT_H` | EVENT_H |  | 807 |
| `EVENT_I` | EVENT_I |  | 808 |
| `EVENT_J` | EVENT_J |  | 809 |
| `EVENT_K` | EVENT_K |  | 810 |
| `EVENT_L` | EVENT_L |  | 811 |
| `EVENT_M` | EVENT_M |  | 812 |
| `EVENT_N` | EVENT_N |  | 813 |
| `EVENT_O` | EVENT_O |  | 814 |
| `EVENT_P` | EVENT_P |  | 815 |
| `EVENT_Q` | EVENT_Q |  | 816 |
| `EVENT_R` | EVENT_R |  | 817 |
| `EVENT_S` | EVENT_S |  | 818 |
| `EVENT_T` | EVENT_T |  | 819 |
| `EVENT_U` | EVENT_U |  | 820 |
| `EVENT_V` | EVENT_V |  | 821 |
| `EVENT_W` | EVENT_W |  | 822 |
| `EVENT_X` | EVENT_X |  | 823 |
| `EVENT_Y` | EVENT_Y |  | 824 |
| `EVENT_Z` | EVENT_Z |  | 825 |
| `EVENT_SHIFT` | EVENT_SHIFT |  | 826 |
| `EVENT_CTRL` | EVENT_CTRL |  | 827 |
| `EVENT_ALT` | EVENT_ALT |  | 828 |
| `EVENT_OS` | EVENT_OS |  | 829 |
| `EVENT_F1` | EVENT_F1 |  | 830 |
| `EVENT_F2` | EVENT_F2 |  | 831 |
| `EVENT_F3` | EVENT_F3 |  | 832 |
| `EVENT_F4` | EVENT_F4 |  | 833 |
| `EVENT_F5` | EVENT_F5 |  | 834 |
| `EVENT_F6` | EVENT_F6 |  | 835 |
| `EVENT_F7` | EVENT_F7 |  | 836 |
| `EVENT_F8` | EVENT_F8 |  | 837 |
| `EVENT_F9` | EVENT_F9 |  | 838 |
| `EVENT_F10` | EVENT_F10 |  | 839 |
| `EVENT_F11` | EVENT_F11 |  | 840 |
| `EVENT_F12` | EVENT_F12 |  | 841 |
| `EVENT_F13` | EVENT_F13 |  | 842 |
| `EVENT_F14` | EVENT_F14 |  | 843 |
| `EVENT_F15` | EVENT_F15 |  | 844 |
| `EVENT_F16` | EVENT_F16 |  | 845 |
| `EVENT_F17` | EVENT_F17 |  | 846 |
| `EVENT_F18` | EVENT_F18 |  | 847 |
| `EVENT_F19` | EVENT_F19 |  | 848 |
| `EVENT_F20` | EVENT_F20 |  | 849 |
| `EVENT_F21` | EVENT_F21 |  | 850 |
| `EVENT_F22` | EVENT_F22 |  | 851 |
| `EVENT_F23` | EVENT_F23 |  | 852 |
| `EVENT_F24` | EVENT_F24 |  | 853 |
| `EVENT_ESC` | EVENT_ESC |  | 854 |
| `EVENT_TAB` | EVENT_TAB |  | 855 |
| `EVENT_PAGEUP` | EVENT_PAGEUP |  | 856 |
| `EVENT_PAGEDOWN` | EVENT_PAGEDOWN |  | 857 |
| `EVENT_RETURN` | EVENT_RETURN |  | 858 |
| `EVENT_SPACEKEY` | EVENT_SPACEKEY |  | 859 |
| `EVENT_ZEROKEY` | EVENT_ZEROKEY |  | 860 |
| `EVENT_ONEKEY` | EVENT_ONEKEY |  | 861 |
| `EVENT_TWOKEY` | EVENT_TWOKEY |  | 862 |
| `EVENT_THREEKEY` | EVENT_THREEKEY |  | 863 |
| `EVENT_FOURKEY` | EVENT_FOURKEY |  | 864 |
| `EVENT_FIVEKEY` | EVENT_FIVEKEY |  | 865 |
| `EVENT_SIXKEY` | EVENT_SIXKEY |  | 866 |
| `EVENT_SEVENKEY` | EVENT_SEVENKEY |  | 867 |
| `EVENT_EIGHTKEY` | EVENT_EIGHTKEY |  | 868 |
| `EVENT_NINEKEY` | EVENT_NINEKEY |  | 869 |
| `EVENT_PAD0` | EVENT_PAD0 |  | 870 |
| `EVENT_PAD1` | EVENT_PAD1 |  | 871 |
| `EVENT_PAD2` | EVENT_PAD2 |  | 872 |
| `EVENT_PAD3` | EVENT_PAD3 |  | 873 |
| `EVENT_PAD4` | EVENT_PAD4 |  | 874 |
| `EVENT_PAD5` | EVENT_PAD5 |  | 875 |
| `EVENT_PAD6` | EVENT_PAD6 |  | 876 |
| `EVENT_PAD7` | EVENT_PAD7 |  | 877 |
| `EVENT_PAD8` | EVENT_PAD8 |  | 878 |
| `EVENT_PAD9` | EVENT_PAD9 |  | 879 |
| `EVENT_PADASTER` | EVENT_PADASTER |  | 880 |
| `EVENT_PADSLASH` | EVENT_PADSLASH |  | 881 |
| `EVENT_PADMINUS` | EVENT_PADMINUS |  | 882 |
| `EVENT_PADENTER` | EVENT_PADENTER |  | 883 |
| `EVENT_PADPLUS` | EVENT_PADPLUS |  | 884 |
| `EVENT_PADPERIOD` | EVENT_PADPERIOD |  | 885 |
| `EVENT_MOUSE_4` | EVENT_MOUSE_4 |  | 886 |
| `EVENT_MOUSE_5` | EVENT_MOUSE_5 |  | 887 |
| `EVENT_MOUSE_6` | EVENT_MOUSE_6 |  | 888 |
| `EVENT_MOUSE_7` | EVENT_MOUSE_7 |  | 889 |
| `EVENT_TABLET_STYLUS` | EVENT_TABLET_STYLUS |  | 890 |
| `EVENT_TABLET_ERASER` | EVENT_TABLET_ERASER |  | 891 |
| `EVENT_LEFT_ARROW` | EVENT_LEFT_ARROW |  | 892 |
| `EVENT_DOWN_ARROW` | EVENT_DOWN_ARROW |  | 893 |
| `EVENT_RIGHT_ARROW` | EVENT_RIGHT_ARROW |  | 894 |
| `EVENT_UP_ARROW` | EVENT_UP_ARROW |  | 895 |
| `EVENT_PAUSE` | EVENT_PAUSE |  | 896 |
| `EVENT_INSERT` | EVENT_INSERT |  | 897 |
| `EVENT_HOME` | EVENT_HOME |  | 898 |
| `EVENT_END` | EVENT_END |  | 899 |
| `EVENT_UNKNOWN` | EVENT_UNKNOWN |  | 900 |
| `EVENT_GRLESS` | EVENT_GRLESS |  | 901 |
| `EVENT_MEDIAPLAY` | EVENT_MEDIAPLAY |  | 902 |
| `EVENT_MEDIASTOP` | EVENT_MEDIASTOP |  | 903 |
| `EVENT_MEDIAFIRST` | EVENT_MEDIAFIRST |  | 904 |
| `EVENT_MEDIALAST` | EVENT_MEDIALAST |  | 905 |
| `EVENT_APP` | EVENT_APP |  | 906 |
| `EVENT_CAPSLOCK` | EVENT_CAPSLOCK |  | 907 |
| `EVENT_BACKSPACE` | EVENT_BACKSPACE |  | 908 |
| `EVENT_DEL` | EVENT_DEL |  | 909 |
| `EVENT_SEMICOLON` | EVENT_SEMICOLON |  | 910 |
| `EVENT_PERIOD` | EVENT_PERIOD |  | 911 |
| `EVENT_COMMA` | EVENT_COMMA |  | 912 |
| `EVENT_QUOTE` | EVENT_QUOTE |  | 913 |
| `EVENT_ACCENTGRAVE` | EVENT_ACCENTGRAVE |  | 914 |
| `EVENT_MINUS` | EVENT_MINUS |  | 915 |
| `EVENT_PLUS` | EVENT_PLUS |  | 916 |
| `EVENT_SLASH` | EVENT_SLASH |  | 917 |
| `EVENT_BACKSLASH` | EVENT_BACKSLASH |  | 918 |
| `EVENT_EQUAL` | EVENT_EQUAL |  | 919 |
| `EVENT_LEFTBRACKET` | EVENT_LEFTBRACKET |  | 920 |
| `EVENT_RIGHTBRACKET` | EVENT_RIGHTBRACKET |  | 921 |
| `EVENT_NDOF_BUTTON_V1` | EVENT_NDOF_BUTTON_V1 |  | 922 |
| `EVENT_NDOF_BUTTON_V2` | EVENT_NDOF_BUTTON_V2 |  | 923 |
| `EVENT_NDOF_BUTTON_V3` | EVENT_NDOF_BUTTON_V3 |  | 924 |
| `EVENT_NDOF_BUTTON_SAVE_V1` | EVENT_NDOF_BUTTON_SAVE_V1 |  | 925 |
| `EVENT_NDOF_BUTTON_SAVE_V2` | EVENT_NDOF_BUTTON_SAVE_V2 |  | 926 |
| `EVENT_NDOF_BUTTON_SAVE_V3` | EVENT_NDOF_BUTTON_SAVE_V3 |  | 927 |
| `EVENT_NDOF_BUTTON_1` | EVENT_NDOF_BUTTON_1 |  | 928 |
| `EVENT_NDOF_BUTTON_2` | EVENT_NDOF_BUTTON_2 |  | 929 |
| `EVENT_NDOF_BUTTON_3` | EVENT_NDOF_BUTTON_3 |  | 930 |
| `EVENT_NDOF_BUTTON_4` | EVENT_NDOF_BUTTON_4 |  | 931 |
| `EVENT_NDOF_BUTTON_5` | EVENT_NDOF_BUTTON_5 |  | 932 |
| `EVENT_NDOF_BUTTON_6` | EVENT_NDOF_BUTTON_6 |  | 933 |
| `EVENT_NDOF_BUTTON_7` | EVENT_NDOF_BUTTON_7 |  | 934 |
| `EVENT_NDOF_BUTTON_8` | EVENT_NDOF_BUTTON_8 |  | 935 |
| `EVENT_NDOF_BUTTON_9` | EVENT_NDOF_BUTTON_9 |  | 936 |
| `EVENT_NDOF_BUTTON_10` | EVENT_NDOF_BUTTON_10 |  | 937 |
| `EVENT_NDOF_BUTTON_11` | EVENT_NDOF_BUTTON_11 |  | 938 |
| `EVENT_NDOF_BUTTON_12` | EVENT_NDOF_BUTTON_12 |  | 939 |
| `EVENT_NDOF_BUTTON_MENU` | EVENT_NDOF_BUTTON_MENU |  | 940 |
| `EVENT_NDOF_BUTTON_FIT` | EVENT_NDOF_BUTTON_FIT |  | 941 |
| `EVENT_NDOF_BUTTON_TOP` | EVENT_NDOF_BUTTON_TOP |  | 942 |
| `EVENT_NDOF_BUTTON_BOTTOM` | EVENT_NDOF_BUTTON_BOTTOM |  | 943 |
| `EVENT_NDOF_BUTTON_LEFT` | EVENT_NDOF_BUTTON_LEFT |  | 944 |
| `EVENT_NDOF_BUTTON_RIGHT` | EVENT_NDOF_BUTTON_RIGHT |  | 945 |
| `EVENT_NDOF_BUTTON_FRONT` | EVENT_NDOF_BUTTON_FRONT |  | 946 |
| `EVENT_NDOF_BUTTON_BACK` | EVENT_NDOF_BUTTON_BACK |  | 947 |
| `EVENT_NDOF_BUTTON_ISO1` | EVENT_NDOF_BUTTON_ISO1 |  | 948 |
| `EVENT_NDOF_BUTTON_ISO2` | EVENT_NDOF_BUTTON_ISO2 |  | 949 |
| `EVENT_NDOF_BUTTON_ROLL_CW` | EVENT_NDOF_BUTTON_ROLL_CW |  | 950 |
| `EVENT_NDOF_BUTTON_ROLL_CCW` | EVENT_NDOF_BUTTON_ROLL_CCW |  | 951 |
| `EVENT_NDOF_BUTTON_SPIN_CW` | EVENT_NDOF_BUTTON_SPIN_CW |  | 952 |
| `EVENT_NDOF_BUTTON_SPIN_CCW` | EVENT_NDOF_BUTTON_SPIN_CCW |  | 953 |
| `EVENT_NDOF_BUTTON_TILT_CW` | EVENT_NDOF_BUTTON_TILT_CW |  | 954 |
| `EVENT_NDOF_BUTTON_TILT_CCW` | EVENT_NDOF_BUTTON_TILT_CCW |  | 955 |
| `EVENT_NDOF_BUTTON_ROTATE` | EVENT_NDOF_BUTTON_ROTATE |  | 956 |
| `EVENT_NDOF_BUTTON_PANZOOM` | EVENT_NDOF_BUTTON_PANZOOM |  | 957 |
| `EVENT_NDOF_BUTTON_DOMINANT` | EVENT_NDOF_BUTTON_DOMINANT |  | 958 |
| `EVENT_NDOF_BUTTON_PLUS` | EVENT_NDOF_BUTTON_PLUS |  | 959 |
| `EVENT_NDOF_BUTTON_MINUS` | EVENT_NDOF_BUTTON_MINUS |  | 960 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

#### parameter menu

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [UIPopupMenu](UIPopupMenu.md)

### function popmenu_end__internal

popmenu_end__internal

RNA flags: `use_self=false`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter menu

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
- Referenced RNA type: [UIPopupMenu](UIPopupMenu.md)

### function popover_begin__internal

popover_begin__internal

RNA flags: `use_self=false`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter ui_units_x

_No description is exposed for this field in this RNA snapshot._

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
- `hard_min`: `0`
- `hard_max`: `2147483647`
- `soft_min`: `0`
- `soft_max`: `10000`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

#### parameter menu

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [UIPopover](UIPopover.md)

#### parameter from_active_button

Use the active button for positioning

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

### function popover_end__internal

popover_end__internal

RNA flags: `use_self=false`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter menu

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
- Referenced RNA type: [UIPopover](UIPopover.md)

#### parameter keymap

Active key map

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [KeyMap](KeyMap.md)

### function piemenu_begin__internal

piemenu_begin__internal

RNA flags: `use_self=false`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter title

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

#### parameter icon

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
- `default`: `"NONE"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `NONE` | NONE |  | 0 |
| `BLANK1` | BLANK1 |  | 1 |
| `AUTOMERGE_OFF` | AUTOMERGE_OFF |  | 2 |
| `AUTOMERGE_ON` | AUTOMERGE_ON |  | 3 |
| `CHECKBOX_DEHLT` | CHECKBOX_DEHLT |  | 4 |
| `CHECKBOX_HLT` | CHECKBOX_HLT |  | 5 |
| `CLIPUV_DEHLT` | CLIPUV_DEHLT |  | 6 |
| `CLIPUV_HLT` | CLIPUV_HLT |  | 7 |
| `DECORATE_UNLOCKED` | DECORATE_UNLOCKED |  | 8 |
| `DECORATE_LOCKED` | DECORATE_LOCKED |  | 9 |
| `FAKE_USER_OFF` | FAKE_USER_OFF |  | 10 |
| `FAKE_USER_ON` | FAKE_USER_ON |  | 11 |
| `HIDE_ON` | HIDE_ON |  | 12 |
| `HIDE_OFF` | HIDE_OFF |  | 13 |
| `INDIRECT_ONLY_OFF` | INDIRECT_ONLY_OFF |  | 14 |
| `INDIRECT_ONLY_ON` | INDIRECT_ONLY_ON |  | 15 |
| `ONIONSKIN_OFF` | ONIONSKIN_OFF |  | 16 |
| `ONIONSKIN_ON` | ONIONSKIN_ON |  | 17 |
| `UNPINNED` | UNPINNED |  | 18 |
| `PINNED` | PINNED |  | 19 |
| `RADIOBUT_OFF` | RADIOBUT_OFF |  | 20 |
| `RADIOBUT_ON` | RADIOBUT_ON |  | 21 |
| `RECORD_OFF` | RECORD_OFF |  | 22 |
| `RECORD_ON` | RECORD_ON |  | 23 |
| `RESTRICT_RENDER_ON` | RESTRICT_RENDER_ON |  | 24 |
| `RESTRICT_RENDER_OFF` | RESTRICT_RENDER_OFF |  | 25 |
| `RESTRICT_SELECT_ON` | RESTRICT_SELECT_ON |  | 26 |
| `RESTRICT_SELECT_OFF` | RESTRICT_SELECT_OFF |  | 27 |
| `RESTRICT_VIEW_ON` | RESTRICT_VIEW_ON |  | 28 |
| `RESTRICT_VIEW_OFF` | RESTRICT_VIEW_OFF |  | 29 |
| `RIGHTARROW` | RIGHTARROW |  | 30 |
| `DOWNARROW_HLT` | DOWNARROW_HLT |  | 31 |
| `SELECT_INTERSECT` | SELECT_INTERSECT |  | 32 |
| `SELECT_DIFFERENCE` | SELECT_DIFFERENCE |  | 33 |
| `SNAP_OFF` | SNAP_OFF |  | 34 |
| `SNAP_ON` | SNAP_ON |  | 35 |
| `UNLOCKED` | UNLOCKED |  | 36 |
| `LOCKED` | LOCKED |  | 37 |
| `VIS_SEL_11` | VIS_SEL_11 |  | 38 |
| `VIS_SEL_10` | VIS_SEL_10 |  | 39 |
| `VIS_SEL_01` | VIS_SEL_01 |  | 40 |
| `VIS_SEL_00` | VIS_SEL_00 |  | 41 |
| `CANCEL` | CANCEL |  | 42 |
| `ERROR` | ERROR |  | 43 |
| `QUESTION` | QUESTION |  | 44 |
| `ADD` | ADD |  | 45 |
| `ARROW_LEFTRIGHT` | ARROW_LEFTRIGHT |  | 46 |
| `AUTO` | AUTO |  | 47 |
| `BLENDER` | BLENDER |  | 48 |
| `BORDERMOVE` | BORDERMOVE |  | 49 |
| `BRUSHES_ALL` | BRUSHES_ALL |  | 50 |
| `CHECKMARK` | CHECKMARK |  | 51 |
| `COLLAPSEMENU` | COLLAPSEMENU |  | 52 |
| `COLLECTION_NEW` | COLLECTION_NEW |  | 53 |
| `COLOR` | COLOR |  | 54 |
| `COPY_ID` | COPY_ID |  | 55 |
| `DISCLOSURE_TRI_DOWN` | DISCLOSURE_TRI_DOWN |  | 56 |
| `DISCLOSURE_TRI_RIGHT` | DISCLOSURE_TRI_RIGHT |  | 57 |
| `DOT` | DOT |  | 58 |
| `DRIVER_DISTANCE` | DRIVER_DISTANCE |  | 59 |
| `DRIVER_ROTATIONAL_DIFFERENCE` | DRIVER_ROTATIONAL_DIFFERENCE |  | 60 |
| `DRIVER_TRANSFORM` | DRIVER_TRANSFORM |  | 61 |
| `DUPLICATE` | DUPLICATE |  | 62 |
| `EYEDROPPER` | EYEDROPPER |  | 63 |
| `FCURVE_SNAPSHOT` | FCURVE_SNAPSHOT |  | 64 |
| `FILE_NEW` | FILE_NEW |  | 65 |
| `FILE_TICK` | FILE_TICK |  | 66 |
| `FREEZE` | FREEZE |  | 67 |
| `FULLSCREEN_ENTER` | FULLSCREEN_ENTER |  | 68 |
| `FULLSCREEN_EXIT` | FULLSCREEN_EXIT |  | 69 |
| `GHOST_DISABLED` | GHOST_DISABLED |  | 70 |
| `GHOST_ENABLED` | GHOST_ENABLED |  | 71 |
| `GRIP` | GRIP |  | 72 |
| `HAND` | HAND |  | 73 |
| `HELP` | HELP |  | 74 |
| `LINKED` | LINKED |  | 75 |
| `MENU_PANEL` | MENU_PANEL |  | 76 |
| `NODE_SEL` | NODE_SEL |  | 77 |
| `NODE` | NODE |  | 78 |
| `OBJECT_HIDDEN` | OBJECT_HIDDEN |  | 79 |
| `OPTIONS` | OPTIONS |  | 80 |
| `PANEL_CLOSE` | PANEL_CLOSE |  | 81 |
| `PLUGIN` | PLUGIN |  | 82 |
| `PLUS` | PLUS |  | 83 |
| `PRESET_NEW` | PRESET_NEW |  | 84 |
| `QUIT` | QUIT |  | 85 |
| `RECOVER_LAST` | RECOVER_LAST |  | 86 |
| `REMOVE` | REMOVE |  | 87 |
| `RIGHTARROW_THIN` | RIGHTARROW_THIN |  | 88 |
| `SCREEN_BACK` | SCREEN_BACK |  | 89 |
| `STATUSBAR` | STATUSBAR |  | 90 |
| `STYLUS_PRESSURE` | STYLUS_PRESSURE |  | 91 |
| `THREE_DOTS` | THREE_DOTS |  | 92 |
| `TOPBAR` | TOPBAR |  | 93 |
| `TRASH` | TRASH |  | 94 |
| `TRIA_DOWN` | TRIA_DOWN |  | 95 |
| `TRIA_LEFT` | TRIA_LEFT |  | 96 |
| `TRIA_RIGHT` | TRIA_RIGHT |  | 97 |
| `TRIA_UP` | TRIA_UP |  | 98 |
| `UNLINKED` | UNLINKED |  | 99 |
| `URL` | URL |  | 100 |
| `VIEWZOOM` | VIEWZOOM |  | 101 |
| `WINDOW` | WINDOW |  | 102 |
| `WORKSPACE` | WORKSPACE |  | 103 |
| `X` | X |  | 104 |
| `ZOOM_ALL` | ZOOM_ALL |  | 105 |
| `ZOOM_IN` | ZOOM_IN |  | 106 |
| `ZOOM_OUT` | ZOOM_OUT |  | 107 |
| `ZOOM_PREVIOUS` | ZOOM_PREVIOUS |  | 108 |
| `ZOOM_SELECTED` | ZOOM_SELECTED |  | 109 |
| `MODIFIER` | MODIFIER |  | 110 |
| `PARTICLES` | PARTICLES |  | 111 |
| `PHYSICS` | PHYSICS |  | 112 |
| `SHADERFX` | SHADERFX |  | 113 |
| `SPEAKER` | SPEAKER |  | 114 |
| `OUTPUT` | OUTPUT |  | 115 |
| `SCENE` | SCENE |  | 116 |
| `TOOL_SETTINGS` | TOOL_SETTINGS |  | 117 |
| `LIGHT` | LIGHT |  | 118 |
| `MATERIAL` | MATERIAL |  | 119 |
| `TEXTURE` | TEXTURE |  | 120 |
| `WORLD` | WORLD |  | 121 |
| `ANIM` | ANIM |  | 122 |
| `SCRIPT` | SCRIPT |  | 123 |
| `GEOMETRY_NODES` | GEOMETRY_NODES |  | 124 |
| `TEXT` | TEXT |  | 125 |
| `ACTION` | ACTION |  | 126 |
| `ASSET_MANAGER` | ASSET_MANAGER |  | 127 |
| `CONSOLE` | CONSOLE |  | 128 |
| `FILEBROWSER` | FILEBROWSER |  | 129 |
| `GEOMETRY_SET` | GEOMETRY_SET |  | 130 |
| `GRAPH` | GRAPH |  | 131 |
| `IMAGE` | IMAGE |  | 132 |
| `INFO` | INFO |  | 133 |
| `NLA` | NLA |  | 134 |
| `NODE_COMPOSITING` | NODE_COMPOSITING |  | 135 |
| `NODE_MATERIAL` | NODE_MATERIAL |  | 136 |
| `NODE_TEXTURE` | NODE_TEXTURE |  | 137 |
| `NODETREE` | NODETREE |  | 138 |
| `OUTLINER` | OUTLINER |  | 139 |
| `PREFERENCES` | PREFERENCES |  | 140 |
| `PROPERTIES` | PROPERTIES |  | 141 |
| `SEQUENCE` | SEQUENCE |  | 142 |
| `SOUND` | SOUND |  | 143 |
| `SPREADSHEET` | SPREADSHEET |  | 144 |
| `TIME` | TIME |  | 145 |
| `TRACKER` | TRACKER |  | 146 |
| `UV` | UV |  | 147 |
| `VIEW3D` | VIEW3D |  | 148 |
| `EDITMODE_HLT` | EDITMODE_HLT |  | 149 |
| `OBJECT_DATAMODE` | OBJECT_DATAMODE |  | 150 |
| `PARTICLEMODE` | PARTICLEMODE |  | 151 |
| `POSE_HLT` | POSE_HLT |  | 152 |
| `SCULPTMODE_HLT` | SCULPTMODE_HLT |  | 153 |
| `TPAINT_HLT` | TPAINT_HLT |  | 154 |
| `UV_DATA` | UV_DATA |  | 155 |
| `VPAINT_HLT` | VPAINT_HLT |  | 156 |
| `WPAINT_HLT` | WPAINT_HLT |  | 157 |
| `TRACKER_DATA` | TRACKER_DATA |  | 158 |
| `TRACKING_BACKWARDS_SINGLE` | TRACKING_BACKWARDS_SINGLE |  | 159 |
| `TRACKING_BACKWARDS` | TRACKING_BACKWARDS |  | 160 |
| `TRACKING_CLEAR_BACKWARDS` | TRACKING_CLEAR_BACKWARDS |  | 161 |
| `TRACKING_CLEAR_FORWARDS` | TRACKING_CLEAR_FORWARDS |  | 162 |
| `TRACKING_FORWARDS_SINGLE` | TRACKING_FORWARDS_SINGLE |  | 163 |
| `TRACKING_FORWARDS` | TRACKING_FORWARDS |  | 164 |
| `TRACKING_REFINE_BACKWARDS` | TRACKING_REFINE_BACKWARDS |  | 165 |
| `TRACKING_REFINE_FORWARDS` | TRACKING_REFINE_FORWARDS |  | 166 |
| `TRACKING` | TRACKING |  | 167 |
| `GROUP` | GROUP |  | 168 |
| `CONSTRAINT_BONE` | CONSTRAINT_BONE |  | 169 |
| `CONSTRAINT` | CONSTRAINT |  | 170 |
| `ARMATURE_DATA` | ARMATURE_DATA |  | 171 |
| `BONE_DATA` | BONE_DATA |  | 172 |
| `CAMERA_DATA` | CAMERA_DATA |  | 173 |
| `CURVE_DATA` | CURVE_DATA |  | 174 |
| `EMPTY_DATA` | EMPTY_DATA |  | 175 |
| `FONT_DATA` | FONT_DATA |  | 176 |
| `LATTICE_DATA` | LATTICE_DATA |  | 177 |
| `LIGHT_DATA` | LIGHT_DATA |  | 178 |
| `MESH_DATA` | MESH_DATA |  | 179 |
| `META_DATA` | META_DATA |  | 180 |
| `PARTICLE_DATA` | PARTICLE_DATA |  | 181 |
| `SHAPEKEY_DATA` | SHAPEKEY_DATA |  | 182 |
| `SURFACE_DATA` | SURFACE_DATA |  | 183 |
| `OBJECT_DATA` | OBJECT_DATA |  | 184 |
| `RENDER_RESULT` | RENDER_RESULT |  | 185 |
| `RENDERLAYERS` | RENDERLAYERS |  | 186 |
| `SCENE_DATA` | SCENE_DATA |  | 187 |
| `BRUSH_DATA` | BRUSH_DATA |  | 188 |
| `IMAGE_DATA` | IMAGE_DATA |  | 189 |
| `LINE_DATA` | LINE_DATA |  | 190 |
| `MATERIAL_DATA` | MATERIAL_DATA |  | 191 |
| `TEXTURE_DATA` | TEXTURE_DATA |  | 192 |
| `WORLD_DATA` | WORLD_DATA |  | 193 |
| `ANIM_DATA` | ANIM_DATA |  | 194 |
| `BOIDS` | BOIDS |  | 195 |
| `CAMERA_STEREO` | CAMERA_STEREO |  | 196 |
| `COMMUNITY` | COMMUNITY |  | 197 |
| `FACE_MAPS` | FACE_MAPS |  | 198 |
| `FCURVE` | FCURVE |  | 199 |
| `FILE` | FILE |  | 200 |
| `GREASEPENCIL` | GREASEPENCIL |  | 201 |
| `GREASEPENCIL_LAYER_GROUP` | GREASEPENCIL_LAYER_GROUP |  | 202 |
| `GROUP_BONE` | GROUP_BONE |  | 203 |
| `GROUP_UVS` | GROUP_UVS |  | 204 |
| `GROUP_VCOL` | GROUP_VCOL |  | 205 |
| `GROUP_VERTEX` | GROUP_VERTEX |  | 206 |
| `LIBRARY_DATA_BROKEN` | LIBRARY_DATA_BROKEN |  | 207 |
| `LIBRARY_DATA_DIRECT` | LIBRARY_DATA_DIRECT |  | 208 |
| `LIBRARY_DATA_OVERRIDE` | LIBRARY_DATA_OVERRIDE |  | 209 |
| `ORPHAN_DATA` | ORPHAN_DATA |  | 210 |
| `PACKAGE` | PACKAGE |  | 211 |
| `PRESET` | PRESET |  | 212 |
| `RENDER_ANIMATION` | RENDER_ANIMATION |  | 213 |
| `RENDER_STILL` | RENDER_STILL |  | 214 |
| `RNA_ADD` | RNA_ADD |  | 215 |
| `RNA` | RNA |  | 216 |
| `STRANDS` | STRANDS |  | 217 |
| `UGLYPACKAGE` | UGLYPACKAGE |  | 218 |
| `MOUSE_LMB` | MOUSE_LMB |  | 219 |
| `MOUSE_MMB` | MOUSE_MMB |  | 220 |
| `MOUSE_RMB` | MOUSE_RMB |  | 221 |
| `MOUSE_MMB_SCROLL` | MOUSE_MMB_SCROLL |  | 222 |
| `MOUSE_LMB_2X` | MOUSE_LMB_2X |  | 223 |
| `MOUSE_MOVE` | MOUSE_MOVE |  | 224 |
| `MOUSE_LMB_DRAG` | MOUSE_LMB_DRAG |  | 225 |
| `MOUSE_MMB_DRAG` | MOUSE_MMB_DRAG |  | 226 |
| `MOUSE_RMB_DRAG` | MOUSE_RMB_DRAG |  | 227 |
| `DECORATE_ANIMATE` | DECORATE_ANIMATE |  | 228 |
| `DECORATE_DRIVER` | DECORATE_DRIVER |  | 229 |
| `DECORATE_KEYFRAME` | DECORATE_KEYFRAME |  | 230 |
| `DECORATE_LIBRARY_OVERRIDE` | DECORATE_LIBRARY_OVERRIDE |  | 231 |
| `DECORATE_LINKED` | DECORATE_LINKED |  | 232 |
| `DECORATE_OVERRIDE` | DECORATE_OVERRIDE |  | 233 |
| `DECORATE` | DECORATE |  | 234 |
| `OUTLINER_COLLECTION` | OUTLINER_COLLECTION |  | 235 |
| `CURVES_DATA` | CURVES_DATA |  | 236 |
| `OUTLINER_DATA_ARMATURE` | OUTLINER_DATA_ARMATURE |  | 237 |
| `OUTLINER_DATA_CAMERA` | OUTLINER_DATA_CAMERA |  | 238 |
| `OUTLINER_DATA_CURVE` | OUTLINER_DATA_CURVE |  | 239 |
| `OUTLINER_DATA_CURVES` | OUTLINER_DATA_CURVES |  | 240 |
| `OUTLINER_DATA_EMPTY` | OUTLINER_DATA_EMPTY |  | 241 |
| `OUTLINER_DATA_FONT` | OUTLINER_DATA_FONT |  | 242 |
| `OUTLINER_DATA_GP_LAYER` | OUTLINER_DATA_GP_LAYER |  | 243 |
| `OUTLINER_DATA_GREASEPENCIL` | OUTLINER_DATA_GREASEPENCIL |  | 244 |
| `OUTLINER_DATA_LATTICE` | OUTLINER_DATA_LATTICE |  | 245 |
| `OUTLINER_DATA_LIGHT` | OUTLINER_DATA_LIGHT |  | 246 |
| `OUTLINER_DATA_LIGHTPROBE` | OUTLINER_DATA_LIGHTPROBE |  | 247 |
| `OUTLINER_DATA_MESH` | OUTLINER_DATA_MESH |  | 248 |
| `OUTLINER_DATA_META` | OUTLINER_DATA_META |  | 249 |
| `OUTLINER_DATA_POINTCLOUD` | OUTLINER_DATA_POINTCLOUD |  | 250 |
| `OUTLINER_DATA_SPEAKER` | OUTLINER_DATA_SPEAKER |  | 251 |
| `OUTLINER_DATA_SURFACE` | OUTLINER_DATA_SURFACE |  | 252 |
| `OUTLINER_DATA_VOLUME` | OUTLINER_DATA_VOLUME |  | 253 |
| `POINTCLOUD_DATA` | POINTCLOUD_DATA |  | 254 |
| `POINTCLOUD_POINT` | POINTCLOUD_POINT |  | 255 |
| `VOLUME_DATA` | VOLUME_DATA |  | 256 |
| `OUTLINER_OB_ARMATURE` | OUTLINER_OB_ARMATURE |  | 257 |
| `OUTLINER_OB_CAMERA` | OUTLINER_OB_CAMERA |  | 258 |
| `OUTLINER_OB_CURVE` | OUTLINER_OB_CURVE |  | 259 |
| `OUTLINER_OB_CURVES` | OUTLINER_OB_CURVES |  | 260 |
| `OUTLINER_OB_EMPTY` | OUTLINER_OB_EMPTY |  | 261 |
| `OUTLINER_OB_FONT` | OUTLINER_OB_FONT |  | 262 |
| `OUTLINER_OB_FORCE_FIELD` | OUTLINER_OB_FORCE_FIELD |  | 263 |
| `OUTLINER_OB_GREASEPENCIL` | OUTLINER_OB_GREASEPENCIL |  | 264 |
| `OUTLINER_OB_GROUP_INSTANCE` | OUTLINER_OB_GROUP_INSTANCE |  | 265 |
| `OUTLINER_OB_IMAGE` | OUTLINER_OB_IMAGE |  | 266 |
| `OUTLINER_OB_LATTICE` | OUTLINER_OB_LATTICE |  | 267 |
| `OUTLINER_OB_LIGHT` | OUTLINER_OB_LIGHT |  | 268 |
| `OUTLINER_OB_LIGHTPROBE` | OUTLINER_OB_LIGHTPROBE |  | 269 |
| `OUTLINER_OB_MESH` | OUTLINER_OB_MESH |  | 270 |
| `OUTLINER_OB_META` | OUTLINER_OB_META |  | 271 |
| `OUTLINER_OB_POINTCLOUD` | OUTLINER_OB_POINTCLOUD |  | 272 |
| `OUTLINER_OB_SPEAKER` | OUTLINER_OB_SPEAKER |  | 273 |
| `OUTLINER_OB_SURFACE` | OUTLINER_OB_SURFACE |  | 274 |
| `OUTLINER_OB_VOLUME` | OUTLINER_OB_VOLUME |  | 275 |
| `GP_MULTIFRAME_EDITING` | GP_MULTIFRAME_EDITING |  | 276 |
| `GP_ONLY_SELECTED` | GP_ONLY_SELECTED |  | 277 |
| `GP_SELECT_BETWEEN_STROKES` | GP_SELECT_BETWEEN_STROKES |  | 278 |
| `GP_SELECT_POINTS` | GP_SELECT_POINTS |  | 279 |
| `GP_SELECT_STROKES` | GP_SELECT_STROKES |  | 280 |
| `HOLDOUT_OFF` | HOLDOUT_OFF |  | 281 |
| `HOLDOUT_ON` | HOLDOUT_ON |  | 282 |
| `MODIFIER_OFF` | MODIFIER_OFF |  | 283 |
| `MODIFIER_ON` | MODIFIER_ON |  | 284 |
| `RESTRICT_COLOR_OFF` | RESTRICT_COLOR_OFF |  | 285 |
| `RESTRICT_COLOR_ON` | RESTRICT_COLOR_ON |  | 286 |
| `RESTRICT_INSTANCED_OFF` | RESTRICT_INSTANCED_OFF |  | 287 |
| `RESTRICT_INSTANCED_ON` | RESTRICT_INSTANCED_ON |  | 288 |
| `LIGHT_AREA` | LIGHT_AREA |  | 289 |
| `LIGHT_HEMI` | LIGHT_HEMI |  | 290 |
| `LIGHT_POINT` | LIGHT_POINT |  | 291 |
| `LIGHT_SPOT` | LIGHT_SPOT |  | 292 |
| `LIGHT_SUN` | LIGHT_SUN |  | 293 |
| `LIGHTPROBE_PLANE` | LIGHTPROBE_PLANE |  | 294 |
| `LIGHTPROBE_SPHERE` | LIGHTPROBE_SPHERE |  | 295 |
| `LIGHTPROBE_VOLUME` | LIGHTPROBE_VOLUME |  | 296 |
| `COLOR_BLUE` | COLOR_BLUE |  | 297 |
| `COLOR_GREEN` | COLOR_GREEN |  | 298 |
| `COLOR_RED` | COLOR_RED |  | 299 |
| `CONE` | CONE |  | 300 |
| `CUBE` | CUBE |  | 301 |
| `CURVE_BEZCIRCLE` | CURVE_BEZCIRCLE |  | 302 |
| `CURVE_BEZCURVE` | CURVE_BEZCURVE |  | 303 |
| `CURVE_NCIRCLE` | CURVE_NCIRCLE |  | 304 |
| `CURVE_NCURVE` | CURVE_NCURVE |  | 305 |
| `CURVE_PATH` | CURVE_PATH |  | 306 |
| `CURVES` | CURVES |  | 307 |
| `EMPTY_ARROWS` | EMPTY_ARROWS |  | 308 |
| `EMPTY_AXIS` | EMPTY_AXIS |  | 309 |
| `EMPTY_SINGLE_ARROW` | EMPTY_SINGLE_ARROW |  | 310 |
| `MESH_CAPSULE` | MESH_CAPSULE |  | 311 |
| `MESH_CIRCLE` | MESH_CIRCLE |  | 312 |
| `MESH_CONE` | MESH_CONE |  | 313 |
| `MESH_CUBE` | MESH_CUBE |  | 314 |
| `MESH_CYLINDER` | MESH_CYLINDER |  | 315 |
| `MESH_GRID` | MESH_GRID |  | 316 |
| `MESH_ICOSPHERE` | MESH_ICOSPHERE |  | 317 |
| `MESH_MONKEY` | MESH_MONKEY |  | 318 |
| `MESH_PLANE` | MESH_PLANE |  | 319 |
| `MESH_TORUS` | MESH_TORUS |  | 320 |
| `MESH_UVSPHERE` | MESH_UVSPHERE |  | 321 |
| `META_BALL` | META_BALL |  | 322 |
| `META_CAPSULE` | META_CAPSULE |  | 323 |
| `META_CUBE` | META_CUBE |  | 324 |
| `META_ELLIPSOID` | META_ELLIPSOID |  | 325 |
| `META_PLANE` | META_PLANE |  | 326 |
| `MONKEY` | MONKEY |  | 327 |
| `SPHERE` | SPHERE |  | 328 |
| `STROKE` | STROKE |  | 329 |
| `SURFACE_NCIRCLE` | SURFACE_NCIRCLE |  | 330 |
| `SURFACE_NCURVE` | SURFACE_NCURVE |  | 331 |
| `SURFACE_NCYLINDER` | SURFACE_NCYLINDER |  | 332 |
| `SURFACE_NSPHERE` | SURFACE_NSPHERE |  | 333 |
| `SURFACE_NSURFACE` | SURFACE_NSURFACE |  | 334 |
| `SURFACE_NTORUS` | SURFACE_NTORUS |  | 335 |
| `TRIA_DOWN_BAR` | TRIA_DOWN_BAR |  | 336 |
| `TRIA_LEFT_BAR` | TRIA_LEFT_BAR |  | 337 |
| `TRIA_RIGHT_BAR` | TRIA_RIGHT_BAR |  | 338 |
| `TRIA_UP_BAR` | TRIA_UP_BAR |  | 339 |
| `AREA_DOCK` | AREA_DOCK |  | 340 |
| `AREA_JOIN_DOWN` | AREA_JOIN_DOWN |  | 341 |
| `AREA_JOIN_LEFT` | AREA_JOIN_LEFT |  | 342 |
| `AREA_JOIN_UP` | AREA_JOIN_UP |  | 343 |
| `AREA_JOIN` | AREA_JOIN |  | 344 |
| `AREA_SWAP` | AREA_SWAP |  | 345 |
| `FORCE_BOID` | FORCE_BOID |  | 346 |
| `FORCE_CHARGE` | FORCE_CHARGE |  | 347 |
| `FORCE_CURVE` | FORCE_CURVE |  | 348 |
| `FORCE_DRAG` | FORCE_DRAG |  | 349 |
| `FORCE_FLUIDFLOW` | FORCE_FLUIDFLOW |  | 350 |
| `FORCE_FORCE` | FORCE_FORCE |  | 351 |
| `FORCE_HARMONIC` | FORCE_HARMONIC |  | 352 |
| `FORCE_LENNARDJONES` | FORCE_LENNARDJONES |  | 353 |
| `FORCE_MAGNETIC` | FORCE_MAGNETIC |  | 354 |
| `FORCE_TEXTURE` | FORCE_TEXTURE |  | 355 |
| `FORCE_TURBULENCE` | FORCE_TURBULENCE |  | 356 |
| `FORCE_VORTEX` | FORCE_VORTEX |  | 357 |
| `FORCE_WIND` | FORCE_WIND |  | 358 |
| `IMAGE_BACKGROUND` | IMAGE_BACKGROUND |  | 359 |
| `IMAGE_PLANE` | IMAGE_PLANE |  | 360 |
| `IMAGE_REFERENCE` | IMAGE_REFERENCE |  | 361 |
| `RIGID_BODY_CONSTRAINT` | RIGID_BODY_CONSTRAINT |  | 362 |
| `RIGID_BODY` | RIGID_BODY |  | 363 |
| `SPLIT_HORIZONTAL` | SPLIT_HORIZONTAL |  | 364 |
| `SPLIT_VERTICAL` | SPLIT_VERTICAL |  | 365 |
| `ANCHOR_BOTTOM` | ANCHOR_BOTTOM |  | 366 |
| `ANCHOR_CENTER` | ANCHOR_CENTER |  | 367 |
| `ANCHOR_LEFT` | ANCHOR_LEFT |  | 368 |
| `ANCHOR_RIGHT` | ANCHOR_RIGHT |  | 369 |
| `ANCHOR_TOP` | ANCHOR_TOP |  | 370 |
| `NODE_CORNER` | NODE_CORNER |  | 371 |
| `NODE_INSERT_OFF` | NODE_INSERT_OFF |  | 372 |
| `NODE_INSERT_ON` | NODE_INSERT_ON |  | 373 |
| `NODE_SIDE` | NODE_SIDE |  | 374 |
| `NODE_TOP` | NODE_TOP |  | 375 |
| `SELECT_EXTEND` | SELECT_EXTEND |  | 376 |
| `SELECT_SET` | SELECT_SET |  | 377 |
| `SELECT_SUBTRACT` | SELECT_SUBTRACT |  | 378 |
| `ALIGN_BOTTOM` | ALIGN_BOTTOM |  | 379 |
| `ALIGN_CENTER` | ALIGN_CENTER |  | 380 |
| `ALIGN_FLUSH` | ALIGN_FLUSH |  | 381 |
| `ALIGN_JUSTIFY` | ALIGN_JUSTIFY |  | 382 |
| `ALIGN_LEFT` | ALIGN_LEFT |  | 383 |
| `ALIGN_MIDDLE` | ALIGN_MIDDLE |  | 384 |
| `ALIGN_RIGHT` | ALIGN_RIGHT |  | 385 |
| `ALIGN_TOP` | ALIGN_TOP |  | 386 |
| `BOLD` | BOLD |  | 387 |
| `ITALIC` | ITALIC |  | 388 |
| `LINENUMBERS_OFF` | LINENUMBERS_OFF |  | 389 |
| `LINENUMBERS_ON` | LINENUMBERS_ON |  | 390 |
| `SCRIPTPLUGINS` | SCRIPTPLUGINS |  | 391 |
| `SMALL_CAPS` | SMALL_CAPS |  | 392 |
| `SYNTAX_OFF` | SYNTAX_OFF |  | 393 |
| `SYNTAX_ON` | SYNTAX_ON |  | 394 |
| `UNDERLINE` | UNDERLINE |  | 395 |
| `WORDWRAP_OFF` | WORDWRAP_OFF |  | 396 |
| `WORDWRAP_ON` | WORDWRAP_ON |  | 397 |
| `CON_ACTION` | CON_ACTION |  | 398 |
| `CON_ARMATURE` | CON_ARMATURE |  | 399 |
| `CON_CAMERASOLVER` | CON_CAMERASOLVER |  | 400 |
| `CON_CHILDOF` | CON_CHILDOF |  | 401 |
| `CON_CLAMPTO` | CON_CLAMPTO |  | 402 |
| `CON_DISTLIMIT` | CON_DISTLIMIT |  | 403 |
| `CON_FLOOR` | CON_FLOOR |  | 404 |
| `CON_FOLLOWPATH` | CON_FOLLOWPATH |  | 405 |
| `CON_FOLLOWTRACK` | CON_FOLLOWTRACK |  | 406 |
| `CON_KINEMATIC` | CON_KINEMATIC |  | 407 |
| `CON_LOCKTRACK` | CON_LOCKTRACK |  | 408 |
| `CON_LOCLIKE` | CON_LOCLIKE |  | 409 |
| `CON_LOCLIMIT` | CON_LOCLIMIT |  | 410 |
| `CON_OBJECTSOLVER` | CON_OBJECTSOLVER |  | 411 |
| `CON_PIVOT` | CON_PIVOT |  | 412 |
| `CON_ROTLIKE` | CON_ROTLIKE |  | 413 |
| `CON_ROTLIMIT` | CON_ROTLIMIT |  | 414 |
| `CON_SAMEVOL` | CON_SAMEVOL |  | 415 |
| `CON_SHRINKWRAP` | CON_SHRINKWRAP |  | 416 |
| `CON_SIZELIKE` | CON_SIZELIKE |  | 417 |
| `CON_SIZELIMIT` | CON_SIZELIMIT |  | 418 |
| `CON_SPLINEIK` | CON_SPLINEIK |  | 419 |
| `CON_STRETCHTO` | CON_STRETCHTO |  | 420 |
| `CON_TRACKTO` | CON_TRACKTO |  | 421 |
| `CON_TRANSFORM_CACHE` | CON_TRANSFORM_CACHE |  | 422 |
| `CON_TRANSFORM` | CON_TRANSFORM |  | 423 |
| `CON_TRANSLIKE` | CON_TRANSLIKE |  | 424 |
| `HOOK` | HOOK |  | 425 |
| `MOD_ARMATURE` | MOD_ARMATURE |  | 426 |
| `MOD_ARRAY` | MOD_ARRAY |  | 427 |
| `MOD_BEVEL` | MOD_BEVEL |  | 428 |
| `MOD_BOOLEAN` | MOD_BOOLEAN |  | 429 |
| `MOD_BUILD` | MOD_BUILD |  | 430 |
| `MOD_CAST` | MOD_CAST |  | 431 |
| `MOD_CLOTH` | MOD_CLOTH |  | 432 |
| `MOD_CURVE` | MOD_CURVE |  | 433 |
| `MOD_DASH` | MOD_DASH |  | 434 |
| `MOD_DATA_TRANSFER` | MOD_DATA_TRANSFER |  | 435 |
| `MOD_DECIM` | MOD_DECIM |  | 436 |
| `MOD_DISPLACE` | MOD_DISPLACE |  | 437 |
| `MOD_DYNAMICPAINT` | MOD_DYNAMICPAINT |  | 438 |
| `MOD_EDGESPLIT` | MOD_EDGESPLIT |  | 439 |
| `MOD_ENVELOPE` | MOD_ENVELOPE |  | 440 |
| `MOD_EXPLODE` | MOD_EXPLODE |  | 441 |
| `MOD_FLUID` | MOD_FLUID |  | 442 |
| `MOD_FLUIDSIM` | MOD_FLUIDSIM |  | 443 |
| `MOD_HUE_SATURATION` | MOD_HUE_SATURATION |  | 444 |
| `MOD_INSTANCE` | MOD_INSTANCE |  | 445 |
| `MOD_LATTICE` | MOD_LATTICE |  | 446 |
| `MOD_LENGTH` | MOD_LENGTH |  | 447 |
| `MOD_LINEART` | MOD_LINEART |  | 448 |
| `MOD_MASK` | MOD_MASK |  | 449 |
| `MOD_MESHDEFORM` | MOD_MESHDEFORM |  | 450 |
| `MOD_MIRROR` | MOD_MIRROR |  | 451 |
| `MOD_MULTIRES` | MOD_MULTIRES |  | 452 |
| `MOD_NOISE` | MOD_NOISE |  | 453 |
| `MOD_NORMALEDIT` | MOD_NORMALEDIT |  | 454 |
| `MOD_OCEAN` | MOD_OCEAN |  | 455 |
| `MOD_OFFSET` | MOD_OFFSET |  | 456 |
| `MOD_OPACITY` | MOD_OPACITY |  | 457 |
| `MOD_OUTLINE` | MOD_OUTLINE |  | 458 |
| `MOD_PARTICLE_INSTANCE` | MOD_PARTICLE_INSTANCE |  | 459 |
| `MOD_PARTICLES` | MOD_PARTICLES |  | 460 |
| `MOD_PHYSICS` | MOD_PHYSICS |  | 461 |
| `MOD_REMESH` | MOD_REMESH |  | 462 |
| `MOD_SCREW` | MOD_SCREW |  | 463 |
| `MOD_SHRINKWRAP` | MOD_SHRINKWRAP |  | 464 |
| `MOD_SIMPLEDEFORM` | MOD_SIMPLEDEFORM |  | 465 |
| `MOD_SIMPLIFY` | MOD_SIMPLIFY |  | 466 |
| `MOD_SKIN` | MOD_SKIN |  | 467 |
| `MOD_SMOOTH` | MOD_SMOOTH |  | 468 |
| `MOD_SOFT` | MOD_SOFT |  | 469 |
| `MOD_SOLIDIFY` | MOD_SOLIDIFY |  | 470 |
| `MOD_SUBSURF` | MOD_SUBSURF |  | 471 |
| `MOD_THICKNESS` | MOD_THICKNESS |  | 472 |
| `MOD_TIME` | MOD_TIME |  | 473 |
| `MOD_TINT` | MOD_TINT |  | 474 |
| `MOD_TRIANGULATE` | MOD_TRIANGULATE |  | 475 |
| `MOD_UVPROJECT` | MOD_UVPROJECT |  | 476 |
| `MOD_VERTEX_WEIGHT` | MOD_VERTEX_WEIGHT |  | 477 |
| `MOD_WARP` | MOD_WARP |  | 478 |
| `MOD_WAVE` | MOD_WAVE |  | 479 |
| `MOD_WIREFRAME` | MOD_WIREFRAME |  | 480 |
| `MODIFIER_DATA` | MODIFIER_DATA |  | 481 |
| `ACTION_SLOT` | ACTION_SLOT |  | 482 |
| `ACTION_TWEAK` | ACTION_TWEAK |  | 483 |
| `DRIVER` | DRIVER |  | 484 |
| `FF` | FF |  | 485 |
| `FRAME_NEXT` | FRAME_NEXT |  | 486 |
| `FRAME_PREV` | FRAME_PREV |  | 487 |
| `HANDLE_ALIGNED` | HANDLE_ALIGNED |  | 488 |
| `HANDLE_AUTO` | HANDLE_AUTO |  | 489 |
| `HANDLE_AUTOCLAMPED` | HANDLE_AUTOCLAMPED |  | 490 |
| `HANDLE_FREE` | HANDLE_FREE |  | 491 |
| `HANDLE_VECTOR` | HANDLE_VECTOR |  | 492 |
| `IPO_BACK` | IPO_BACK |  | 493 |
| `IPO_BEZIER` | IPO_BEZIER |  | 494 |
| `IPO_BOUNCE` | IPO_BOUNCE |  | 495 |
| `IPO_CIRC` | IPO_CIRC |  | 496 |
| `IPO_CONSTANT` | IPO_CONSTANT |  | 497 |
| `IPO_CUBIC` | IPO_CUBIC |  | 498 |
| `IPO_EASE_IN_OUT` | IPO_EASE_IN_OUT |  | 499 |
| `IPO_EASE_IN` | IPO_EASE_IN |  | 500 |
| `IPO_EASE_OUT` | IPO_EASE_OUT |  | 501 |
| `IPO_ELASTIC` | IPO_ELASTIC |  | 502 |
| `IPO_EXPO` | IPO_EXPO |  | 503 |
| `IPO_LINEAR` | IPO_LINEAR |  | 504 |
| `IPO_QUAD` | IPO_QUAD |  | 505 |
| `IPO_QUART` | IPO_QUART |  | 506 |
| `IPO_QUINT` | IPO_QUINT |  | 507 |
| `IPO_SINE` | IPO_SINE |  | 508 |
| `KEY_DEHLT` | KEY_DEHLT |  | 509 |
| `KEY_HLT` | KEY_HLT |  | 510 |
| `KEYFRAME_HLT` | KEYFRAME_HLT |  | 511 |
| `KEYFRAME` | KEYFRAME |  | 512 |
| `KEYINGSET` | KEYINGSET |  | 513 |
| `MARKER_HLT` | MARKER_HLT |  | 514 |
| `MARKER` | MARKER |  | 515 |
| `MUTE_IPO_OFF` | MUTE_IPO_OFF |  | 516 |
| `MUTE_IPO_ON` | MUTE_IPO_ON |  | 517 |
| `NEXT_KEYFRAME` | NEXT_KEYFRAME |  | 518 |
| `NLA_PUSHDOWN` | NLA_PUSHDOWN |  | 519 |
| `NORMALIZE_FCURVES` | NORMALIZE_FCURVES |  | 520 |
| `ORIENTATION_PARENT` | ORIENTATION_PARENT |  | 521 |
| `PAUSE` | PAUSE |  | 522 |
| `PLAY_REVERSE` | PLAY_REVERSE |  | 523 |
| `PLAY_SOUND` | PLAY_SOUND |  | 524 |
| `PLAY` | PLAY |  | 525 |
| `PMARKER_ACT` | PMARKER_ACT |  | 526 |
| `PMARKER_SEL` | PMARKER_SEL |  | 527 |
| `PMARKER` | PMARKER |  | 528 |
| `PREV_KEYFRAME` | PREV_KEYFRAME |  | 529 |
| `PREVIEW_RANGE` | PREVIEW_RANGE |  | 530 |
| `REC` | REC |  | 531 |
| `REW` | REW |  | 532 |
| `SOLO_OFF` | SOLO_OFF |  | 533 |
| `SOLO_ON` | SOLO_ON |  | 534 |
| `CENTER_ONLY` | CENTER_ONLY |  | 535 |
| `CURSOR` | CURSOR |  | 536 |
| `EDGESEL` | EDGESEL |  | 537 |
| `FACE_CORNER` | FACE_CORNER |  | 538 |
| `FACESEL` | FACESEL |  | 539 |
| `INVERSESQUARECURVE` | INVERSESQUARECURVE |  | 540 |
| `LINCURVE` | LINCURVE |  | 541 |
| `NOCURVE` | NOCURVE |  | 542 |
| `PARTICLE_PATH` | PARTICLE_PATH |  | 543 |
| `PARTICLE_POINT` | PARTICLE_POINT |  | 544 |
| `PARTICLE_TIP` | PARTICLE_TIP |  | 545 |
| `PIVOT_ACTIVE` | PIVOT_ACTIVE |  | 546 |
| `PIVOT_BOUNDBOX` | PIVOT_BOUNDBOX |  | 547 |
| `PIVOT_CURSOR` | PIVOT_CURSOR |  | 548 |
| `PIVOT_INDIVIDUAL` | PIVOT_INDIVIDUAL |  | 549 |
| `PIVOT_MEDIAN` | PIVOT_MEDIAN |  | 550 |
| `PROP_CON` | PROP_CON |  | 551 |
| `PROP_OFF` | PROP_OFF |  | 552 |
| `PROP_ON` | PROP_ON |  | 553 |
| `PROP_PROJECTED` | PROP_PROJECTED |  | 554 |
| `RNDCURVE` | RNDCURVE |  | 555 |
| `ROOTCURVE` | ROOTCURVE |  | 556 |
| `SHARPCURVE` | SHARPCURVE |  | 557 |
| `SMOOTHCURVE` | SMOOTHCURVE |  | 558 |
| `SPHERECURVE` | SPHERECURVE |  | 559 |
| `VERTEXSEL` | VERTEXSEL |  | 560 |
| `SNAP_EDGE` | SNAP_EDGE |  | 561 |
| `SNAP_FACE_CENTER` | SNAP_FACE_CENTER |  | 562 |
| `SNAP_FACE_NEAREST` | SNAP_FACE_NEAREST |  | 563 |
| `SNAP_FACE` | SNAP_FACE |  | 564 |
| `SNAP_GRID` | SNAP_GRID |  | 565 |
| `SNAP_INCREMENT` | SNAP_INCREMENT |  | 566 |
| `SNAP_MIDPOINT` | SNAP_MIDPOINT |  | 567 |
| `SNAP_NORMAL` | SNAP_NORMAL |  | 568 |
| `SNAP_PEEL_OBJECT` | SNAP_PEEL_OBJECT |  | 569 |
| `SNAP_PERPENDICULAR` | SNAP_PERPENDICULAR |  | 570 |
| `SNAP_VERTEX` | SNAP_VERTEX |  | 571 |
| `SNAP_VOLUME` | SNAP_VOLUME |  | 572 |
| `STICKY_UVS_DISABLE` | STICKY_UVS_DISABLE |  | 573 |
| `STICKY_UVS_LOC` | STICKY_UVS_LOC |  | 574 |
| `STICKY_UVS_VERT` | STICKY_UVS_VERT |  | 575 |
| `ORIENTATION_GIMBAL` | ORIENTATION_GIMBAL |  | 576 |
| `ORIENTATION_GLOBAL` | ORIENTATION_GLOBAL |  | 577 |
| `ORIENTATION_LOCAL` | ORIENTATION_LOCAL |  | 578 |
| `ORIENTATION_NORMAL` | ORIENTATION_NORMAL |  | 579 |
| `ORIENTATION_VIEW` | ORIENTATION_VIEW |  | 580 |
| `COPYDOWN` | COPYDOWN |  | 581 |
| `FIXED_SIZE` | FIXED_SIZE |  | 582 |
| `GIZMO` | GIZMO |  | 583 |
| `GP_CAPS_FLAT` | GP_CAPS_FLAT |  | 584 |
| `GP_CAPS_ROUND` | GP_CAPS_ROUND |  | 585 |
| `NORMALS_FACE` | NORMALS_FACE |  | 586 |
| `NORMALS_VERTEX_FACE` | NORMALS_VERTEX_FACE |  | 587 |
| `NORMALS_VERTEX` | NORMALS_VERTEX |  | 588 |
| `OBJECT_ORIGIN` | OBJECT_ORIGIN |  | 589 |
| `ORIENTATION_CURSOR` | ORIENTATION_CURSOR |  | 590 |
| `PASTEDOWN` | PASTEDOWN |  | 591 |
| `PASTEFLIPDOWN` | PASTEFLIPDOWN |  | 592 |
| `PASTEFLIPUP` | PASTEFLIPUP |  | 593 |
| `TRANSFORM_ORIGINS` | TRANSFORM_ORIGINS |  | 594 |
| `UV_EDGESEL` | UV_EDGESEL |  | 595 |
| `UV_FACESEL` | UV_FACESEL |  | 596 |
| `UV_ISLANDSEL` | UV_ISLANDSEL |  | 597 |
| `UV_SYNC_SELECT` | UV_SYNC_SELECT |  | 598 |
| `UV_VERTEXSEL` | UV_VERTEXSEL |  | 599 |
| `AXIS_FRONT` | AXIS_FRONT |  | 600 |
| `AXIS_SIDE` | AXIS_SIDE |  | 601 |
| `AXIS_TOP` | AXIS_TOP |  | 602 |
| `GRID` | GRID |  | 603 |
| `LAYER_ACTIVE` | LAYER_ACTIVE |  | 604 |
| `LAYER_USED` | LAYER_USED |  | 605 |
| `LOCKVIEW_OFF` | LOCKVIEW_OFF |  | 606 |
| `LOCKVIEW_ON` | LOCKVIEW_ON |  | 607 |
| `OVERLAY` | OVERLAY |  | 608 |
| `SHADING_BBOX` | SHADING_BBOX |  | 609 |
| `SHADING_RENDERED` | SHADING_RENDERED |  | 610 |
| `SHADING_SOLID` | SHADING_SOLID |  | 611 |
| `SHADING_TEXTURE` | SHADING_TEXTURE |  | 612 |
| `SHADING_WIRE` | SHADING_WIRE |  | 613 |
| `XRAY` | XRAY |  | 614 |
| `VIEW_CAMERA_UNSELECTED` | VIEW_CAMERA_UNSELECTED |  | 615 |
| `VIEW_CAMERA` | VIEW_CAMERA |  | 616 |
| `VIEW_LOCKED` | VIEW_LOCKED |  | 617 |
| `VIEW_ORTHO` | VIEW_ORTHO |  | 618 |
| `VIEW_PAN` | VIEW_PAN |  | 619 |
| `VIEW_PERSPECTIVE` | VIEW_PERSPECTIVE |  | 620 |
| `VIEW_UNLOCKED` | VIEW_UNLOCKED |  | 621 |
| `VIEW_ZOOM` | VIEW_ZOOM |  | 622 |
| `FILE_ALIAS` | FILE_ALIAS |  | 623 |
| `FILE_FOLDER` | FILE_FOLDER |  | 624 |
| `FOLDER_REDIRECT` | FOLDER_REDIRECT |  | 625 |
| `APPEND_BLEND` | APPEND_BLEND |  | 626 |
| `BACK` | BACK |  | 627 |
| `BOOKMARKS` | BOOKMARKS |  | 628 |
| `CURRENT_FILE` | CURRENT_FILE |  | 629 |
| `DESKTOP` | DESKTOP |  | 630 |
| `DISC` | DISC |  | 631 |
| `DISK_DRIVE` | DISK_DRIVE |  | 632 |
| `DOCUMENTS` | DOCUMENTS |  | 633 |
| `EXPORT` | EXPORT |  | 634 |
| `EXTERNAL_DRIVE` | EXTERNAL_DRIVE |  | 635 |
| `FILE_3D` | FILE_3D |  | 636 |
| `FILE_ARCHIVE` | FILE_ARCHIVE |  | 637 |
| `FILE_BACKUP` | FILE_BACKUP |  | 638 |
| `FILE_BLANK` | FILE_BLANK |  | 639 |
| `FILE_BLEND` | FILE_BLEND |  | 640 |
| `FILE_CACHE` | FILE_CACHE |  | 641 |
| `FILE_FONT` | FILE_FONT |  | 642 |
| `FILE_HIDDEN` | FILE_HIDDEN |  | 643 |
| `FILE_IMAGE` | FILE_IMAGE |  | 644 |
| `FILE_MOVIE` | FILE_MOVIE |  | 645 |
| `FILE_PARENT` | FILE_PARENT |  | 646 |
| `FILE_REFRESH` | FILE_REFRESH |  | 647 |
| `FILE_SCRIPT` | FILE_SCRIPT |  | 648 |
| `FILE_SOUND` | FILE_SOUND |  | 649 |
| `FILE_TEXT` | FILE_TEXT |  | 650 |
| `FILE_VOLUME` | FILE_VOLUME |  | 651 |
| `FILTER` | FILTER |  | 652 |
| `FONTPREVIEW` | FONTPREVIEW |  | 653 |
| `FORWARD` | FORWARD |  | 654 |
| `HOME` | HOME |  | 655 |
| `IMGDISPLAY` | IMGDISPLAY |  | 656 |
| `IMPORT` | IMPORT |  | 657 |
| `LINK_BLEND` | LINK_BLEND |  | 658 |
| `LONGDISPLAY` | LONGDISPLAY |  | 659 |
| `LOOP_BACK` | LOOP_BACK |  | 660 |
| `LOOP_FORWARDS` | LOOP_FORWARDS |  | 661 |
| `NETWORK_DRIVE` | NETWORK_DRIVE |  | 662 |
| `NEWFOLDER` | NEWFOLDER |  | 663 |
| `SETTINGS` | SETTINGS |  | 664 |
| `SHORTDISPLAY` | SHORTDISPLAY |  | 665 |
| `SORT_ASC` | SORT_ASC |  | 666 |
| `SORT_DESC` | SORT_DESC |  | 667 |
| `SORTALPHA` | SORTALPHA |  | 668 |
| `SORTBYEXT` | SORTBYEXT |  | 669 |
| `SORTSIZE` | SORTSIZE |  | 670 |
| `SORTTIME` | SORTTIME |  | 671 |
| `SYSTEM` | SYSTEM |  | 672 |
| `TAG` | TAG |  | 673 |
| `TEMP` | TEMP |  | 674 |
| `ALIASED` | ALIASED |  | 675 |
| `ANTIALIASED` | ANTIALIASED |  | 676 |
| `MAT_SPHERE_SKY` | MAT_SPHERE_SKY |  | 677 |
| `MATCLOTH` | MATCLOTH |  | 678 |
| `MATCUBE` | MATCUBE |  | 679 |
| `MATFLUID` | MATFLUID |  | 680 |
| `MATPLANE` | MATPLANE |  | 681 |
| `MATSHADERBALL` | MATSHADERBALL |  | 682 |
| `MATSPHERE` | MATSPHERE |  | 683 |
| `SEQ_CHROMA_SCOPE` | SEQ_CHROMA_SCOPE |  | 684 |
| `SEQ_HISTOGRAM` | SEQ_HISTOGRAM |  | 685 |
| `SEQ_LUMA_WAVEFORM` | SEQ_LUMA_WAVEFORM |  | 686 |
| `SEQ_PREVIEW` | SEQ_PREVIEW |  | 687 |
| `SEQ_SEQUENCER` | SEQ_SEQUENCER |  | 688 |
| `SEQ_SPLITVIEW` | SEQ_SPLITVIEW |  | 689 |
| `SEQ_STRIP_DUPLICATE` | SEQ_STRIP_DUPLICATE |  | 690 |
| `SEQ_STRIP_META` | SEQ_STRIP_META |  | 691 |
| `IMAGE_ALPHA` | IMAGE_ALPHA |  | 692 |
| `IMAGE_RGB_ALPHA` | IMAGE_RGB_ALPHA |  | 693 |
| `IMAGE_RGB` | IMAGE_RGB |  | 694 |
| `IMAGE_ZDEPTH` | IMAGE_ZDEPTH |  | 695 |
| `BLENDER_LOGO_LARGE` | BLENDER_LOGO_LARGE |  | 696 |
| `CANCEL_LARGE` | CANCEL_LARGE |  | 697 |
| `DISC_LARGE` | DISC_LARGE |  | 698 |
| `DISK_DRIVE_LARGE` | DISK_DRIVE_LARGE |  | 699 |
| `EXTERNAL_DRIVE_LARGE` | EXTERNAL_DRIVE_LARGE |  | 700 |
| `FILE_FOLDER_LARGE` | FILE_FOLDER_LARGE |  | 701 |
| `FILE_LARGE` | FILE_LARGE |  | 702 |
| `FILE_PARENT_LARGE` | FILE_PARENT_LARGE |  | 703 |
| `INFO_LARGE` | INFO_LARGE |  | 704 |
| `NETWORK_DRIVE_LARGE` | NETWORK_DRIVE_LARGE |  | 705 |
| `QUESTION_LARGE` | QUESTION_LARGE |  | 706 |
| `WARNING_LARGE` | WARNING_LARGE |  | 707 |
| `KEY_BACKSPACE_FILLED` | KEY_BACKSPACE_FILLED |  | 708 |
| `KEY_BACKSPACE` | KEY_BACKSPACE |  | 709 |
| `KEY_COMMAND_FILLED` | KEY_COMMAND_FILLED |  | 710 |
| `KEY_COMMAND` | KEY_COMMAND |  | 711 |
| `KEY_CONTROL_FILLED` | KEY_CONTROL_FILLED |  | 712 |
| `KEY_CONTROL` | KEY_CONTROL |  | 713 |
| `KEY_EMPTY1_FILLED` | KEY_EMPTY1_FILLED |  | 714 |
| `KEY_EMPTY1` | KEY_EMPTY1 |  | 715 |
| `KEY_EMPTY2_FILLED` | KEY_EMPTY2_FILLED |  | 716 |
| `KEY_EMPTY2` | KEY_EMPTY2 |  | 717 |
| `KEY_EMPTY3_FILLED` | KEY_EMPTY3_FILLED |  | 718 |
| `KEY_EMPTY3` | KEY_EMPTY3 |  | 719 |
| `KEY_MENU_FILLED` | KEY_MENU_FILLED |  | 720 |
| `KEY_MENU` | KEY_MENU |  | 721 |
| `KEY_OPTION_FILLED` | KEY_OPTION_FILLED |  | 722 |
| `KEY_OPTION` | KEY_OPTION |  | 723 |
| `KEY_RETURN_FILLED` | KEY_RETURN_FILLED |  | 724 |
| `KEY_RETURN` | KEY_RETURN |  | 725 |
| `KEY_RING_FILLED` | KEY_RING_FILLED |  | 726 |
| `KEY_RING` | KEY_RING |  | 727 |
| `KEY_SHIFT_FILLED` | KEY_SHIFT_FILLED |  | 728 |
| `KEY_SHIFT` | KEY_SHIFT |  | 729 |
| `KEY_TAB_FILLED` | KEY_TAB_FILLED |  | 730 |
| `KEY_TAB` | KEY_TAB |  | 731 |
| `KEY_WINDOWS_FILLED` | KEY_WINDOWS_FILLED |  | 732 |
| `KEY_WINDOWS` | KEY_WINDOWS |  | 733 |
| `FUND` | FUND |  | 734 |
| `HEART` | HEART |  | 735 |
| `INTERNET_OFFLINE` | INTERNET_OFFLINE |  | 736 |
| `INTERNET` | INTERNET |  | 737 |
| `USER` | USER |  | 738 |
| `EXPERIMENTAL` | EXPERIMENTAL |  | 739 |
| `MEMORY` | MEMORY |  | 740 |
| `KEYTYPE_KEYFRAME_VEC` | KEYTYPE_KEYFRAME_VEC |  | 742 |
| `KEYTYPE_BREAKDOWN_VEC` | KEYTYPE_BREAKDOWN_VEC |  | 743 |
| `KEYTYPE_EXTREME_VEC` | KEYTYPE_EXTREME_VEC |  | 744 |
| `KEYTYPE_JITTER_VEC` | KEYTYPE_JITTER_VEC |  | 745 |
| `KEYTYPE_MOVING_HOLD_VEC` | KEYTYPE_MOVING_HOLD_VEC |  | 746 |
| `KEYTYPE_GENERATED_VEC` | KEYTYPE_GENERATED_VEC |  | 747 |
| `HANDLETYPE_FREE_VEC` | HANDLETYPE_FREE_VEC |  | 748 |
| `HANDLETYPE_ALIGNED_VEC` | HANDLETYPE_ALIGNED_VEC |  | 749 |
| `HANDLETYPE_VECTOR_VEC` | HANDLETYPE_VECTOR_VEC |  | 750 |
| `HANDLETYPE_AUTO_VEC` | HANDLETYPE_AUTO_VEC |  | 751 |
| `HANDLETYPE_AUTO_CLAMP_VEC` | HANDLETYPE_AUTO_CLAMP_VEC |  | 752 |
| `COLORSET_01_VEC` | COLORSET_01_VEC |  | 753 |
| `COLORSET_02_VEC` | COLORSET_02_VEC |  | 754 |
| `COLORSET_03_VEC` | COLORSET_03_VEC |  | 755 |
| `COLORSET_04_VEC` | COLORSET_04_VEC |  | 756 |
| `COLORSET_05_VEC` | COLORSET_05_VEC |  | 757 |
| `COLORSET_06_VEC` | COLORSET_06_VEC |  | 758 |
| `COLORSET_07_VEC` | COLORSET_07_VEC |  | 759 |
| `COLORSET_08_VEC` | COLORSET_08_VEC |  | 760 |
| `COLORSET_09_VEC` | COLORSET_09_VEC |  | 761 |
| `COLORSET_10_VEC` | COLORSET_10_VEC |  | 762 |
| `COLORSET_11_VEC` | COLORSET_11_VEC |  | 763 |
| `COLORSET_12_VEC` | COLORSET_12_VEC |  | 764 |
| `COLORSET_13_VEC` | COLORSET_13_VEC |  | 765 |
| `COLORSET_14_VEC` | COLORSET_14_VEC |  | 766 |
| `COLORSET_15_VEC` | COLORSET_15_VEC |  | 767 |
| `COLORSET_16_VEC` | COLORSET_16_VEC |  | 768 |
| `COLORSET_17_VEC` | COLORSET_17_VEC |  | 769 |
| `COLORSET_18_VEC` | COLORSET_18_VEC |  | 770 |
| `COLORSET_19_VEC` | COLORSET_19_VEC |  | 771 |
| `COLORSET_20_VEC` | COLORSET_20_VEC |  | 772 |
| `COLLECTION_COLOR_01` | COLLECTION_COLOR_01 |  | 773 |
| `COLLECTION_COLOR_02` | COLLECTION_COLOR_02 |  | 774 |
| `COLLECTION_COLOR_03` | COLLECTION_COLOR_03 |  | 775 |
| `COLLECTION_COLOR_04` | COLLECTION_COLOR_04 |  | 776 |
| `COLLECTION_COLOR_05` | COLLECTION_COLOR_05 |  | 777 |
| `COLLECTION_COLOR_06` | COLLECTION_COLOR_06 |  | 778 |
| `COLLECTION_COLOR_07` | COLLECTION_COLOR_07 |  | 779 |
| `COLLECTION_COLOR_08` | COLLECTION_COLOR_08 |  | 780 |
| `STRIP_COLOR_01` | STRIP_COLOR_01 |  | 781 |
| `STRIP_COLOR_02` | STRIP_COLOR_02 |  | 782 |
| `STRIP_COLOR_03` | STRIP_COLOR_03 |  | 783 |
| `STRIP_COLOR_04` | STRIP_COLOR_04 |  | 784 |
| `STRIP_COLOR_05` | STRIP_COLOR_05 |  | 785 |
| `STRIP_COLOR_06` | STRIP_COLOR_06 |  | 786 |
| `STRIP_COLOR_07` | STRIP_COLOR_07 |  | 787 |
| `STRIP_COLOR_08` | STRIP_COLOR_08 |  | 788 |
| `STRIP_COLOR_09` | STRIP_COLOR_09 |  | 789 |
| `LIBRARY_DATA_INDIRECT` | LIBRARY_DATA_INDIRECT |  | 790 |
| `LIBRARY_DATA_OVERRIDE_NONEDITABLE` | LIBRARY_DATA_OVERRIDE_NONEDITABLE |  | 791 |
| `LAYERGROUP_COLOR_01` | LAYERGROUP_COLOR_01 |  | 792 |
| `LAYERGROUP_COLOR_02` | LAYERGROUP_COLOR_02 |  | 793 |
| `LAYERGROUP_COLOR_03` | LAYERGROUP_COLOR_03 |  | 794 |
| `LAYERGROUP_COLOR_04` | LAYERGROUP_COLOR_04 |  | 795 |
| `LAYERGROUP_COLOR_05` | LAYERGROUP_COLOR_05 |  | 796 |
| `LAYERGROUP_COLOR_06` | LAYERGROUP_COLOR_06 |  | 797 |
| `LAYERGROUP_COLOR_07` | LAYERGROUP_COLOR_07 |  | 798 |
| `LAYERGROUP_COLOR_08` | LAYERGROUP_COLOR_08 |  | 799 |
| `EVENT_A` | EVENT_A |  | 800 |
| `EVENT_B` | EVENT_B |  | 801 |
| `EVENT_C` | EVENT_C |  | 802 |
| `EVENT_D` | EVENT_D |  | 803 |
| `EVENT_E` | EVENT_E |  | 804 |
| `EVENT_F` | EVENT_F |  | 805 |
| `EVENT_G` | EVENT_G |  | 806 |
| `EVENT_H` | EVENT_H |  | 807 |
| `EVENT_I` | EVENT_I |  | 808 |
| `EVENT_J` | EVENT_J |  | 809 |
| `EVENT_K` | EVENT_K |  | 810 |
| `EVENT_L` | EVENT_L |  | 811 |
| `EVENT_M` | EVENT_M |  | 812 |
| `EVENT_N` | EVENT_N |  | 813 |
| `EVENT_O` | EVENT_O |  | 814 |
| `EVENT_P` | EVENT_P |  | 815 |
| `EVENT_Q` | EVENT_Q |  | 816 |
| `EVENT_R` | EVENT_R |  | 817 |
| `EVENT_S` | EVENT_S |  | 818 |
| `EVENT_T` | EVENT_T |  | 819 |
| `EVENT_U` | EVENT_U |  | 820 |
| `EVENT_V` | EVENT_V |  | 821 |
| `EVENT_W` | EVENT_W |  | 822 |
| `EVENT_X` | EVENT_X |  | 823 |
| `EVENT_Y` | EVENT_Y |  | 824 |
| `EVENT_Z` | EVENT_Z |  | 825 |
| `EVENT_SHIFT` | EVENT_SHIFT |  | 826 |
| `EVENT_CTRL` | EVENT_CTRL |  | 827 |
| `EVENT_ALT` | EVENT_ALT |  | 828 |
| `EVENT_OS` | EVENT_OS |  | 829 |
| `EVENT_F1` | EVENT_F1 |  | 830 |
| `EVENT_F2` | EVENT_F2 |  | 831 |
| `EVENT_F3` | EVENT_F3 |  | 832 |
| `EVENT_F4` | EVENT_F4 |  | 833 |
| `EVENT_F5` | EVENT_F5 |  | 834 |
| `EVENT_F6` | EVENT_F6 |  | 835 |
| `EVENT_F7` | EVENT_F7 |  | 836 |
| `EVENT_F8` | EVENT_F8 |  | 837 |
| `EVENT_F9` | EVENT_F9 |  | 838 |
| `EVENT_F10` | EVENT_F10 |  | 839 |
| `EVENT_F11` | EVENT_F11 |  | 840 |
| `EVENT_F12` | EVENT_F12 |  | 841 |
| `EVENT_F13` | EVENT_F13 |  | 842 |
| `EVENT_F14` | EVENT_F14 |  | 843 |
| `EVENT_F15` | EVENT_F15 |  | 844 |
| `EVENT_F16` | EVENT_F16 |  | 845 |
| `EVENT_F17` | EVENT_F17 |  | 846 |
| `EVENT_F18` | EVENT_F18 |  | 847 |
| `EVENT_F19` | EVENT_F19 |  | 848 |
| `EVENT_F20` | EVENT_F20 |  | 849 |
| `EVENT_F21` | EVENT_F21 |  | 850 |
| `EVENT_F22` | EVENT_F22 |  | 851 |
| `EVENT_F23` | EVENT_F23 |  | 852 |
| `EVENT_F24` | EVENT_F24 |  | 853 |
| `EVENT_ESC` | EVENT_ESC |  | 854 |
| `EVENT_TAB` | EVENT_TAB |  | 855 |
| `EVENT_PAGEUP` | EVENT_PAGEUP |  | 856 |
| `EVENT_PAGEDOWN` | EVENT_PAGEDOWN |  | 857 |
| `EVENT_RETURN` | EVENT_RETURN |  | 858 |
| `EVENT_SPACEKEY` | EVENT_SPACEKEY |  | 859 |
| `EVENT_ZEROKEY` | EVENT_ZEROKEY |  | 860 |
| `EVENT_ONEKEY` | EVENT_ONEKEY |  | 861 |
| `EVENT_TWOKEY` | EVENT_TWOKEY |  | 862 |
| `EVENT_THREEKEY` | EVENT_THREEKEY |  | 863 |
| `EVENT_FOURKEY` | EVENT_FOURKEY |  | 864 |
| `EVENT_FIVEKEY` | EVENT_FIVEKEY |  | 865 |
| `EVENT_SIXKEY` | EVENT_SIXKEY |  | 866 |
| `EVENT_SEVENKEY` | EVENT_SEVENKEY |  | 867 |
| `EVENT_EIGHTKEY` | EVENT_EIGHTKEY |  | 868 |
| `EVENT_NINEKEY` | EVENT_NINEKEY |  | 869 |
| `EVENT_PAD0` | EVENT_PAD0 |  | 870 |
| `EVENT_PAD1` | EVENT_PAD1 |  | 871 |
| `EVENT_PAD2` | EVENT_PAD2 |  | 872 |
| `EVENT_PAD3` | EVENT_PAD3 |  | 873 |
| `EVENT_PAD4` | EVENT_PAD4 |  | 874 |
| `EVENT_PAD5` | EVENT_PAD5 |  | 875 |
| `EVENT_PAD6` | EVENT_PAD6 |  | 876 |
| `EVENT_PAD7` | EVENT_PAD7 |  | 877 |
| `EVENT_PAD8` | EVENT_PAD8 |  | 878 |
| `EVENT_PAD9` | EVENT_PAD9 |  | 879 |
| `EVENT_PADASTER` | EVENT_PADASTER |  | 880 |
| `EVENT_PADSLASH` | EVENT_PADSLASH |  | 881 |
| `EVENT_PADMINUS` | EVENT_PADMINUS |  | 882 |
| `EVENT_PADENTER` | EVENT_PADENTER |  | 883 |
| `EVENT_PADPLUS` | EVENT_PADPLUS |  | 884 |
| `EVENT_PADPERIOD` | EVENT_PADPERIOD |  | 885 |
| `EVENT_MOUSE_4` | EVENT_MOUSE_4 |  | 886 |
| `EVENT_MOUSE_5` | EVENT_MOUSE_5 |  | 887 |
| `EVENT_MOUSE_6` | EVENT_MOUSE_6 |  | 888 |
| `EVENT_MOUSE_7` | EVENT_MOUSE_7 |  | 889 |
| `EVENT_TABLET_STYLUS` | EVENT_TABLET_STYLUS |  | 890 |
| `EVENT_TABLET_ERASER` | EVENT_TABLET_ERASER |  | 891 |
| `EVENT_LEFT_ARROW` | EVENT_LEFT_ARROW |  | 892 |
| `EVENT_DOWN_ARROW` | EVENT_DOWN_ARROW |  | 893 |
| `EVENT_RIGHT_ARROW` | EVENT_RIGHT_ARROW |  | 894 |
| `EVENT_UP_ARROW` | EVENT_UP_ARROW |  | 895 |
| `EVENT_PAUSE` | EVENT_PAUSE |  | 896 |
| `EVENT_INSERT` | EVENT_INSERT |  | 897 |
| `EVENT_HOME` | EVENT_HOME |  | 898 |
| `EVENT_END` | EVENT_END |  | 899 |
| `EVENT_UNKNOWN` | EVENT_UNKNOWN |  | 900 |
| `EVENT_GRLESS` | EVENT_GRLESS |  | 901 |
| `EVENT_MEDIAPLAY` | EVENT_MEDIAPLAY |  | 902 |
| `EVENT_MEDIASTOP` | EVENT_MEDIASTOP |  | 903 |
| `EVENT_MEDIAFIRST` | EVENT_MEDIAFIRST |  | 904 |
| `EVENT_MEDIALAST` | EVENT_MEDIALAST |  | 905 |
| `EVENT_APP` | EVENT_APP |  | 906 |
| `EVENT_CAPSLOCK` | EVENT_CAPSLOCK |  | 907 |
| `EVENT_BACKSPACE` | EVENT_BACKSPACE |  | 908 |
| `EVENT_DEL` | EVENT_DEL |  | 909 |
| `EVENT_SEMICOLON` | EVENT_SEMICOLON |  | 910 |
| `EVENT_PERIOD` | EVENT_PERIOD |  | 911 |
| `EVENT_COMMA` | EVENT_COMMA |  | 912 |
| `EVENT_QUOTE` | EVENT_QUOTE |  | 913 |
| `EVENT_ACCENTGRAVE` | EVENT_ACCENTGRAVE |  | 914 |
| `EVENT_MINUS` | EVENT_MINUS |  | 915 |
| `EVENT_PLUS` | EVENT_PLUS |  | 916 |
| `EVENT_SLASH` | EVENT_SLASH |  | 917 |
| `EVENT_BACKSLASH` | EVENT_BACKSLASH |  | 918 |
| `EVENT_EQUAL` | EVENT_EQUAL |  | 919 |
| `EVENT_LEFTBRACKET` | EVENT_LEFTBRACKET |  | 920 |
| `EVENT_RIGHTBRACKET` | EVENT_RIGHTBRACKET |  | 921 |
| `EVENT_NDOF_BUTTON_V1` | EVENT_NDOF_BUTTON_V1 |  | 922 |
| `EVENT_NDOF_BUTTON_V2` | EVENT_NDOF_BUTTON_V2 |  | 923 |
| `EVENT_NDOF_BUTTON_V3` | EVENT_NDOF_BUTTON_V3 |  | 924 |
| `EVENT_NDOF_BUTTON_SAVE_V1` | EVENT_NDOF_BUTTON_SAVE_V1 |  | 925 |
| `EVENT_NDOF_BUTTON_SAVE_V2` | EVENT_NDOF_BUTTON_SAVE_V2 |  | 926 |
| `EVENT_NDOF_BUTTON_SAVE_V3` | EVENT_NDOF_BUTTON_SAVE_V3 |  | 927 |
| `EVENT_NDOF_BUTTON_1` | EVENT_NDOF_BUTTON_1 |  | 928 |
| `EVENT_NDOF_BUTTON_2` | EVENT_NDOF_BUTTON_2 |  | 929 |
| `EVENT_NDOF_BUTTON_3` | EVENT_NDOF_BUTTON_3 |  | 930 |
| `EVENT_NDOF_BUTTON_4` | EVENT_NDOF_BUTTON_4 |  | 931 |
| `EVENT_NDOF_BUTTON_5` | EVENT_NDOF_BUTTON_5 |  | 932 |
| `EVENT_NDOF_BUTTON_6` | EVENT_NDOF_BUTTON_6 |  | 933 |
| `EVENT_NDOF_BUTTON_7` | EVENT_NDOF_BUTTON_7 |  | 934 |
| `EVENT_NDOF_BUTTON_8` | EVENT_NDOF_BUTTON_8 |  | 935 |
| `EVENT_NDOF_BUTTON_9` | EVENT_NDOF_BUTTON_9 |  | 936 |
| `EVENT_NDOF_BUTTON_10` | EVENT_NDOF_BUTTON_10 |  | 937 |
| `EVENT_NDOF_BUTTON_11` | EVENT_NDOF_BUTTON_11 |  | 938 |
| `EVENT_NDOF_BUTTON_12` | EVENT_NDOF_BUTTON_12 |  | 939 |
| `EVENT_NDOF_BUTTON_MENU` | EVENT_NDOF_BUTTON_MENU |  | 940 |
| `EVENT_NDOF_BUTTON_FIT` | EVENT_NDOF_BUTTON_FIT |  | 941 |
| `EVENT_NDOF_BUTTON_TOP` | EVENT_NDOF_BUTTON_TOP |  | 942 |
| `EVENT_NDOF_BUTTON_BOTTOM` | EVENT_NDOF_BUTTON_BOTTOM |  | 943 |
| `EVENT_NDOF_BUTTON_LEFT` | EVENT_NDOF_BUTTON_LEFT |  | 944 |
| `EVENT_NDOF_BUTTON_RIGHT` | EVENT_NDOF_BUTTON_RIGHT |  | 945 |
| `EVENT_NDOF_BUTTON_FRONT` | EVENT_NDOF_BUTTON_FRONT |  | 946 |
| `EVENT_NDOF_BUTTON_BACK` | EVENT_NDOF_BUTTON_BACK |  | 947 |
| `EVENT_NDOF_BUTTON_ISO1` | EVENT_NDOF_BUTTON_ISO1 |  | 948 |
| `EVENT_NDOF_BUTTON_ISO2` | EVENT_NDOF_BUTTON_ISO2 |  | 949 |
| `EVENT_NDOF_BUTTON_ROLL_CW` | EVENT_NDOF_BUTTON_ROLL_CW |  | 950 |
| `EVENT_NDOF_BUTTON_ROLL_CCW` | EVENT_NDOF_BUTTON_ROLL_CCW |  | 951 |
| `EVENT_NDOF_BUTTON_SPIN_CW` | EVENT_NDOF_BUTTON_SPIN_CW |  | 952 |
| `EVENT_NDOF_BUTTON_SPIN_CCW` | EVENT_NDOF_BUTTON_SPIN_CCW |  | 953 |
| `EVENT_NDOF_BUTTON_TILT_CW` | EVENT_NDOF_BUTTON_TILT_CW |  | 954 |
| `EVENT_NDOF_BUTTON_TILT_CCW` | EVENT_NDOF_BUTTON_TILT_CCW |  | 955 |
| `EVENT_NDOF_BUTTON_ROTATE` | EVENT_NDOF_BUTTON_ROTATE |  | 956 |
| `EVENT_NDOF_BUTTON_PANZOOM` | EVENT_NDOF_BUTTON_PANZOOM |  | 957 |
| `EVENT_NDOF_BUTTON_DOMINANT` | EVENT_NDOF_BUTTON_DOMINANT |  | 958 |
| `EVENT_NDOF_BUTTON_PLUS` | EVENT_NDOF_BUTTON_PLUS |  | 959 |
| `EVENT_NDOF_BUTTON_MINUS` | EVENT_NDOF_BUTTON_MINUS |  | 960 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

#### parameter event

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
- Referenced RNA type: [Event](Event.md)

#### parameter menu_pie

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [UIPieMenu](UIPieMenu.md)

### function piemenu_end__internal

piemenu_end__internal

RNA flags: `use_self=false`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter menu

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
- Referenced RNA type: [UIPieMenu](UIPieMenu.md)

### function operator_properties_last

operator_properties_last

RNA flags: `use_self=false`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter operator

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

#### parameter result

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [OperatorProperties](https://docs.blender.org/api/4.4/bpy.types.OperatorProperties.html) (not archived as a standalone type)

### function print_undo_steps

print_undo_steps

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

No parameters are exposed by RNA.

### function tag_script_reload

Tag for refreshing the interface after scripts have been reloaded

RNA flags: `use_self=false`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

No parameters are exposed by RNA.

## Inherited member routes


Inherited properties:

- [ID](ID.md): `asset_data`, `id_type`, `is_editable`, `is_embedded_data`, `is_evaluated`, `is_library_indirect`, `is_missing`, `is_runtime_data`, `library`, `library_weak_reference`, `name`, `name_full`, `original`, `override_library`, `preview`, `session_uid`, `tag`, `use_extra_user`, `use_fake_user`, `users`.

Inherited functions:

- [ID](ID.md): `animation_data_clear`, `animation_data_create`, `asset_clear`, `asset_generate_preview`, `asset_mark`, `copy`, `evaluated_get`, `make_local`, `override_create`, `override_hierarchy_create`, `preview_ensure`, `rename`, `update_tag`, `user_clear`, `user_of_id`, `user_remap`.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [BlendData](BlendData.md) — property `window_managers`.
- [Context](Context.md) — property `window_manager`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of WindowManager](../../../Capability%20Library/Blender%20Members/Types/WindowManager/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
