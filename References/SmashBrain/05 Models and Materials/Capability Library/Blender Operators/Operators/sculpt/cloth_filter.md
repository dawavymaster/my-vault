---
title: "bpy.ops.sculpt.cloth_filter"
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

# bpy.ops.sculpt.cloth_filter

Related: [sculpt namespace](../../Namespaces/sculpt.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Applies a cloth simulation deformation to the entire mesh

| Identity | Captured value |
| --- | --- |
| RNA identifier | `SCULPT_OT_cloth_filter` |
| Display name | Filter Cloth |
| RNA base | `OperatorProperties` |
| Keyword-property records | 12 |

## Parameters

### `start_mouse` — INT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Starting Mouse" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default_array` | [0, 0] |
| `array_length` | 2 |
| `array_dimensions` | [2, 0, 0] |
| `hard_min` | 0 |
| `hard_max` | 16384 |
| `soft_min` | 0 |
| `soft_max` | 16384 |
| `step` | 1 |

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

### `area_normal_radius` — FLOAT

Radius used for calculating area normal on initial click,
in percentage of brush radius

| Metadata | Value |
| --- | --- |
| `name` | "Normal Radius" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0.25 |
| `hard_min` | 0.0010000000474974513 |
| `hard_max` | 5.0 |
| `soft_min` | 0.009999999776482582 |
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
  "is_array": false
}
```

### `strength` — FLOAT

Filter strength

| Metadata | Value |
| --- | --- |
| `name` | "Strength" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 1.0 |
| `hard_min` | -10.0 |
| `hard_max` | 10.0 |
| `soft_min` | -10.0 |
| `soft_max` | 10.0 |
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

### `iteration_count` — INT

How many times to repeat the filter

| Metadata | Value |
| --- | --- |
| `name` | "Repeat" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 1 |
| `hard_min` | 1 |
| `hard_max` | 10000 |
| `soft_min` | 1 |
| `soft_max` | 100 |
| `step` | 1 |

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

### `event_history` — COLLECTION

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `fixed_type` | "OperatorStrokeElement" |

Property flags (not operator registration options):

```json
{
  "is_readonly": true,
  "is_required": false,
  "is_enum_flag": false,
  "is_hidden": true,
  "is_skip_save": true,
  "is_output": false,
  "is_registered": false,
  "is_registered_optional": false,
  "is_never_none": false,
  "is_library_editable": false,
  "is_animatable": false,
  "is_overridable": false
}
```

### `type` — ENUM

Operation that is going to be applied to the mesh

| Metadata | Value |
| --- | --- |
| `name` | "Filter Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "GRAVITY" |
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
| `GRAVITY` | Gravity | 0 | Applies gravity to the simulation |
| `INFLATE` | Inflate | 1 | Inflates the cloth |
| `EXPAND` | Expand | 2 | Expands the cloth's dimensions |
| `PINCH` | Pinch | 3 | Pulls the cloth to the cursor's start position |
| `SCALE` | Scale | 4 | Scales the mesh as a soft body using the origin of the object as scale |

### `force_axis` — ENUM

Apply the force in the selected axis

| Metadata | Value |
| --- | --- |
| `name` | "Force Axis" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default_flag` | ["X", "Y", "Z"] |
| `default_validation` | "matches-static-enum-identifiers" |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": true,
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
| `X` | X | 1 | Apply force in the X axis |
| `Y` | Y | 2 | Apply force in the Y axis |
| `Z` | Z | 4 | Apply force in the Z axis |

### `orientation` — ENUM

Orientation of the axis to limit the filter force

| Metadata | Value |
| --- | --- |
| `name` | "Orientation" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "LOCAL" |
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
| `LOCAL` | Local | 0 | Use the local axis to limit the force and set the gravity direction |
| `WORLD` | World | 1 | Use the global axis to limit the force and set the gravity direction |
| `VIEW` | View | 2 | Use the view axis to limit the force and set the gravity direction |

### `cloth_mass` — FLOAT

Mass of each simulation particle

| Metadata | Value |
| --- | --- |
| `name` | "Cloth Mass" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 1.0 |
| `hard_min` | 0.0 |
| `hard_max` | 2.0 |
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
  "is_array": false
}
```

### `cloth_damping` — FLOAT

How much the applied forces are propagated through the cloth

| Metadata | Value |
| --- | --- |
| `name` | "Cloth Damping" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0.0 |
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
  "is_array": false
}
```

### `use_face_sets` — BOOLEAN

Apply the filter only to the Face Set under the cursor

| Metadata | Value |
| --- | --- |
| `name` | "Use Face Sets" |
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

### `use_collisions` — BOOLEAN

Collide with other collider objects in the scene

| Metadata | Value |
| --- | --- |
| `name` | "Use Collisions" |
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

## Typed relationships

- [`event_history` → OperatorStrokeElement](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/OperatorStrokeElement.md) (RNA fixed type).

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.sculpt.html#bpy.ops.sculpt.cloth_filter). Individual endpoint not verified.
