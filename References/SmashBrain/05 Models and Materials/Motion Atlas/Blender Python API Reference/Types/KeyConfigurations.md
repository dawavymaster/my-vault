---
title: "bpy.types.KeyConfigurations"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.KeyConfigurations.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.KeyConfigurations

[Archive index](../INDEX.md) · [Subject route](../Subjects/Interface%20Editors%20and%20Input.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [KeyConfigurations](https://docs.blender.org/api/4.4/bpy.types.KeyConfigurations.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `KeyConfigurations`
- Python name exposed in `bpy.types`: `KeyConfigurations`
- RNA display name: KeyConfigs

Collection of KeyConfigs

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_wm.cc:2639](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_wm.cc#L2639) · [preserved source](../Sources/source/blender/makesrna/intern/rna_wm.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property active

Active key configuration (preset)

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [KeyConfig](KeyConfig.md)

### property default

Default builtin key configuration

- `type`: `"POINTER"`
- `subtype`: `""` **Unmapped RNA value warning; do not treat this as a validated enum.**
- `unit`: `"MASS"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [KeyConfig](KeyConfig.md)

### property addon

Key configuration that can be extended by add-ons, and is added to the active configuration when handling events

- `type`: `"POINTER"`
- `subtype`: `""` **Unmapped RNA value warning; do not treat this as a validated enum.**
- `unit`: `"MASS"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [KeyConfig](KeyConfig.md)

### property user

Final key configuration that combines keymaps from the active and add-on configurations, and can be edited by the user

- `type`: `"POINTER"`
- `subtype`: `""` **Unmapped RNA value warning; do not treat this as a validated enum.**
- `unit`: `"MASS"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [KeyConfig](KeyConfig.md)

## Functions defined at this RNA level


### function new

new

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter name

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

#### parameter keyconfig

Added key configuration

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [KeyConfig](KeyConfig.md)

### function remove

remove

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter keyconfig

Removed key configuration

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [KeyConfig](KeyConfig.md)

### function find_item_from_operator

find_item_from_operator

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter idname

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

#### parameter context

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
- `default`: `"INVOKE_DEFAULT"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `INVOKE_DEFAULT` | Invoke Default |  | 0 |
| `INVOKE_REGION_WIN` | Invoke Region Window |  | 1 |
| `INVOKE_REGION_CHANNELS` | Invoke Region Channels |  | 2 |
| `INVOKE_REGION_PREVIEW` | Invoke Region Preview |  | 3 |
| `INVOKE_AREA` | Invoke Area |  | 4 |
| `INVOKE_SCREEN` | Invoke Screen |  | 5 |
| `EXEC_DEFAULT` | Exec Default |  | 6 |
| `EXEC_REGION_WIN` | Exec Region Window |  | 7 |
| `EXEC_REGION_CHANNELS` | Exec Region Channels |  | 8 |
| `EXEC_REGION_PREVIEW` | Exec Region Preview |  | 9 |
| `EXEC_AREA` | Exec Area |  | 10 |
| `EXEC_SCREEN` | Exec Screen |  | 11 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

#### parameter properties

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
- Referenced RNA type: [OperatorProperties](https://docs.blender.org/api/4.4/bpy.types.OperatorProperties.html) (not archived as a standalone type)

#### parameter include

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `true`
- `is_animatable`: `true`
- `default_flag`: `["ACTIONZONE", "KEYBOARD", "MOUSE", "NDOF"]`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `KEYBOARD_MODIFIER` | Keyboard Modifier |  | 1 |
| `KEYBOARD` | Keyboard |  | 2 |
| `MOUSE_WHEEL` | Mouse Wheel |  | 4 |
| `MOUSE_GESTURE` | Mouse Gesture |  | 8 |
| `MOUSE_BUTTON` | Mouse Button |  | 16 |
| `MOUSE` | Mouse |  | 32 |
| `NDOF` | NDOF |  | 64 |
| `ACTIONZONE` | Action Zone |  | 128 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

#### parameter exclude

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `true`
- `is_animatable`: `true`
- `default_flag`: `[]`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `KEYBOARD_MODIFIER` | Keyboard Modifier |  | 1 |
| `KEYBOARD` | Keyboard |  | 2 |
| `MOUSE_WHEEL` | Mouse Wheel |  | 4 |
| `MOUSE_GESTURE` | Mouse Gesture |  | 8 |
| `MOUSE_BUTTON` | Mouse Button |  | 16 |
| `MOUSE` | Mouse |  | 32 |
| `NDOF` | NDOF |  | 64 |
| `ACTIONZONE` | Action Zone |  | 128 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

#### parameter keymap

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
- Referenced RNA type: [KeyMap](KeyMap.md)

#### parameter item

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
- Referenced RNA type: [KeyMapItem](KeyMapItem.md)

### function update

update

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter keep_properties

Operator properties are kept to allow the operators to be registered again in the future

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

## Inherited member routes

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [WindowManager](WindowManager.md) — property container/interface `keyconfigs`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of KeyConfigurations](../../../Capability%20Library/Blender%20Members/Types/KeyConfigurations/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
