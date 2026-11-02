---
title: "bpy.ops.wm.xr_navigation_fly"
date: 2026-10-17
tags: [blender-operators, official-reference, imported-metadata]
evidence: imported-unreviewed
implementation: false
tested_operator_call: false
tested_poll: false
blender_version: "4.4.3"
build_hash: "802179c51ccc"
license: "GPL-3.0-or-later; upstream notices retained"
---

# bpy.ops.wm.xr_navigation_fly

Related: [wm namespace](../../Namespaces/wm.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Move/turn relative to the VR viewer or controller

| Identity | Captured value |
| --- | --- |
| RNA identifier | `WM_OT_xr_navigation_fly` |
| Display name | XR Navigation Fly |
| RNA base | `OperatorProperties` |
| Keyword-property records | 8 |

## Parameters

### `mode` — ENUM

Fly mode

| Metadata | Value |
| --- | --- |
| `name` | "Mode" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "VIEWER_FORWARD" |
| `default_validation` | "matches-static-enum-identifiers" |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": false,
  "is_hidden": false,
  "is_skip_save": false,
  "is_output": false,
  "is_registered": false,
  "is_registered_optional": false,
  "is_never_none": false,
  "is_library_editable": false,
  "is_animatable": true,
  "is_overridable": false
}
```

Static enum items; dynamic/context choices are not evaluated:

| Identifier | Label | Value | Description |
| --- | --- | --- | --- |
| `FORWARD` | Forward | 0 | Move along navigation forward axis |
| `BACK` | Back | 1 | Move along navigation back axis |
| `LEFT` | Left | 2 | Move along navigation left axis |
| `RIGHT` | Right | 3 | Move along navigation right axis |
| `UP` | Up | 4 | Move along navigation up axis |
| `DOWN` | Down | 5 | Move along navigation down axis |
| `TURNLEFT` | Turn Left | 6 | Turn counter-clockwise around navigation up axis |
| `TURNRIGHT` | Turn Right | 7 | Turn clockwise around navigation up axis |
| `VIEWER_FORWARD` | Viewer Forward | 8 | Move along viewer's forward axis |
| `VIEWER_BACK` | Viewer Back | 9 | Move along viewer's back axis |
| `VIEWER_LEFT` | Viewer Left | 10 | Move along viewer's left axis |
| `VIEWER_RIGHT` | Viewer Right | 11 | Move along viewer's right axis |
| `CONTROLLER_FORWARD` | Controller Forward | 12 | Move along controller's forward axis |

### `lock_location_z` — BOOLEAN

Prevent changes to viewer elevation

| Metadata | Value |
| --- | --- |
| `name` | "Lock Elevation" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | false |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": false,
  "is_hidden": false,
  "is_skip_save": false,
  "is_output": false,
  "is_registered": false,
  "is_registered_optional": false,
  "is_never_none": false,
  "is_library_editable": false,
  "is_animatable": true,
  "is_overridable": false,
  "is_array": false
}
```

### `lock_direction` — BOOLEAN

Limit movement to viewer's initial direction

| Metadata | Value |
| --- | --- |
| `name` | "Lock Direction" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | false |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": false,
  "is_hidden": false,
  "is_skip_save": false,
  "is_output": false,
  "is_registered": false,
  "is_registered_optional": false,
  "is_never_none": false,
  "is_library_editable": false,
  "is_animatable": true,
  "is_overridable": false,
  "is_array": false
}
```

### `speed_frame_based` — BOOLEAN

Apply fixed movement deltas every update

| Metadata | Value |
| --- | --- |
| `name` | "Frame Based Speed" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | true |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": false,
  "is_hidden": false,
  "is_skip_save": false,
  "is_output": false,
  "is_registered": false,
  "is_registered_optional": false,
  "is_never_none": false,
  "is_library_editable": false,
  "is_animatable": true,
  "is_overridable": false,
  "is_array": false
}
```

### `speed_min` — FLOAT

Minimum move (turn) speed in meters (radians) per second or frame

| Metadata | Value |
| --- | --- |
| `name` | "Minimum Speed" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0.018000001087784767 |
| `hard_min` | 0.0 |
| `hard_max` | 1000.0 |
| `soft_min` | 0.0 |
| `soft_max` | 1000.0 |
| `step` | 1.0 |
| `precision` | 3 |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": false,
  "is_hidden": false,
  "is_skip_save": false,
  "is_output": false,
  "is_registered": false,
  "is_registered_optional": false,
  "is_never_none": false,
  "is_library_editable": false,
  "is_animatable": true,
  "is_overridable": false,
  "is_array": false
}
```

### `speed_max` — FLOAT

Maximum move (turn) speed in meters (radians) per second or frame

| Metadata | Value |
| --- | --- |
| `name` | "Maximum Speed" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0.05400000140070915 |
| `hard_min` | 0.0 |
| `hard_max` | 1000.0 |
| `soft_min` | 0.0 |
| `soft_max` | 1000.0 |
| `step` | 1.0 |
| `precision` | 3 |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": false,
  "is_hidden": false,
  "is_skip_save": false,
  "is_output": false,
  "is_registered": false,
  "is_registered_optional": false,
  "is_never_none": false,
  "is_library_editable": false,
  "is_animatable": true,
  "is_overridable": false,
  "is_array": false
}
```

### `speed_interpolation0` — FLOAT

First cubic spline control point between min/max speeds

| Metadata | Value |
| --- | --- |
| `name` | "Speed Interpolation 0" |
| `subtype` | "XYZ" |
| `unit` | "NONE" |
| `default_array` | [0.0, 0.0] |
| `array_length` | 2 |
| `array_dimensions` | [2, 0, 0] |
| `hard_min` | 0.0 |
| `hard_max` | 1.0 |
| `soft_min` | 0.0 |
| `soft_max` | 1.0 |
| `step` | 1.0 |
| `precision` | 3 |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": false,
  "is_hidden": false,
  "is_skip_save": false,
  "is_output": false,
  "is_registered": false,
  "is_registered_optional": false,
  "is_never_none": false,
  "is_library_editable": false,
  "is_animatable": true,
  "is_overridable": false,
  "is_array": true
}
```

### `speed_interpolation1` — FLOAT

Second cubic spline control point between min/max speeds

| Metadata | Value |
| --- | --- |
| `name` | "Speed Interpolation 1" |
| `subtype` | "XYZ" |
| `unit` | "NONE" |
| `default_array` | [1.0, 1.0] |
| `array_length` | 2 |
| `array_dimensions` | [2, 0, 0] |
| `hard_min` | 0.0 |
| `hard_max` | 1.0 |
| `soft_min` | 0.0 |
| `soft_max` | 1.0 |
| `step` | 1.0 |
| `precision` | 3 |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": false,
  "is_hidden": false,
  "is_skip_save": false,
  "is_output": false,
  "is_registered": false,
  "is_registered_optional": false,
  "is_never_none": false,
  "is_library_editable": false,
  "is_animatable": true,
  "is_overridable": false,
  "is_array": true
}
```

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.wm.html#bpy.ops.wm.xr_navigation_fly). Individual endpoint not verified.
