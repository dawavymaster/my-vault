---
title: "bpy.types.NodeTreeInterfaceSocket"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.NodeTreeInterfaceSocket.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.NodeTreeInterfaceSocket

[Archive index](../INDEX.md) · [Subject route](../Subjects/Node%20Infrastructure.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [NodeTreeInterfaceSocket](https://docs.blender.org/api/4.4/bpy.types.NodeTreeInterfaceSocket.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `NodeTreeInterfaceSocket`
- Python name exposed in `bpy.types`: `NodeTreeInterfaceSocket`
- RNA display name: Node Tree Interface Socket

Declaration of a node socket

## Structural relationships

RNA base: [NodeTreeInterfaceItem](NodeTreeInterfaceItem.md).

Archived immediate RNA subclasses: [NodeTreeInterfaceSocketBool](NodeTreeInterfaceSocketBool.md), [NodeTreeInterfaceSocketCollection](NodeTreeInterfaceSocketCollection.md), [NodeTreeInterfaceSocketColor](NodeTreeInterfaceSocketColor.md), [NodeTreeInterfaceSocketFloat](NodeTreeInterfaceSocketFloat.md), [NodeTreeInterfaceSocketFloatAngle](NodeTreeInterfaceSocketFloatAngle.md), [NodeTreeInterfaceSocketFloatColorTemperature](NodeTreeInterfaceSocketFloatColorTemperature.md), [NodeTreeInterfaceSocketFloatDistance](NodeTreeInterfaceSocketFloatDistance.md), [NodeTreeInterfaceSocketFloatFactor](NodeTreeInterfaceSocketFloatFactor.md), [NodeTreeInterfaceSocketFloatFrequency](NodeTreeInterfaceSocketFloatFrequency.md), [NodeTreeInterfaceSocketFloatPercentage](NodeTreeInterfaceSocketFloatPercentage.md), [NodeTreeInterfaceSocketFloatTime](NodeTreeInterfaceSocketFloatTime.md), [NodeTreeInterfaceSocketFloatTimeAbsolute](NodeTreeInterfaceSocketFloatTimeAbsolute.md), [NodeTreeInterfaceSocketFloatUnsigned](NodeTreeInterfaceSocketFloatUnsigned.md), [NodeTreeInterfaceSocketFloatWavelength](NodeTreeInterfaceSocketFloatWavelength.md), [NodeTreeInterfaceSocketImage](NodeTreeInterfaceSocketImage.md), [NodeTreeInterfaceSocketInt](NodeTreeInterfaceSocketInt.md), [NodeTreeInterfaceSocketIntFactor](NodeTreeInterfaceSocketIntFactor.md), [NodeTreeInterfaceSocketIntPercentage](NodeTreeInterfaceSocketIntPercentage.md), [NodeTreeInterfaceSocketIntUnsigned](NodeTreeInterfaceSocketIntUnsigned.md), [NodeTreeInterfaceSocketMaterial](NodeTreeInterfaceSocketMaterial.md), [NodeTreeInterfaceSocketMenu](NodeTreeInterfaceSocketMenu.md), [NodeTreeInterfaceSocketObject](NodeTreeInterfaceSocketObject.md), [NodeTreeInterfaceSocketRotation](NodeTreeInterfaceSocketRotation.md), [NodeTreeInterfaceSocketString](NodeTreeInterfaceSocketString.md), [NodeTreeInterfaceSocketStringFilePath](NodeTreeInterfaceSocketStringFilePath.md), [NodeTreeInterfaceSocketTexture](NodeTreeInterfaceSocketTexture.md), [NodeTreeInterfaceSocketVector](NodeTreeInterfaceSocketVector.md), [NodeTreeInterfaceSocketVectorAcceleration](NodeTreeInterfaceSocketVectorAcceleration.md), [NodeTreeInterfaceSocketVectorDirection](NodeTreeInterfaceSocketVectorDirection.md), [NodeTreeInterfaceSocketVectorEuler](NodeTreeInterfaceSocketVectorEuler.md), [NodeTreeInterfaceSocketVectorTranslation](NodeTreeInterfaceSocketVectorTranslation.md), [NodeTreeInterfaceSocketVectorVelocity](NodeTreeInterfaceSocketVectorVelocity.md), [NodeTreeInterfaceSocketVectorXYZ](NodeTreeInterfaceSocketVectorXYZ.md).

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_node_tree_interface.cc:963](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_node_tree_interface.cc#L963) · [preserved source](../Sources/source/blender/makesrna/intern/rna_node_tree_interface.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property name

Socket name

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

### property identifier

Unique identifier for mapping sockets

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

### property description

Socket description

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

### property socket_type

Type of the socket generated by this interface item

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"DEFAULT"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `DEFAULT` | Default |  | 0 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property in_out

Input or output socket type

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"INPUT"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `INPUT` | Input | Generate a input node socket | 1 |
| `OUTPUT` | Output | Generate a output node socket | 2 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property hide_value

Hide the socket input value even when the socket is not connected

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

### property hide_in_modifier

Don't show the input value in the geometry nodes modifier interface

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

### property force_non_field

Only allow single value inputs rather than fields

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

### property is_inspect_output

Take link out of node group to connect to root tree output node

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

### property layer_selection_field

Take Grease Pencil Layer or Layer Group as selection field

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

### property attribute_domain

Attribute domain used by the geometry nodes modifier to create an attribute output

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"POINT"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `POINT` | Point | Attribute on point | 0 |
| `EDGE` | Edge | Attribute on mesh edge | 1 |
| `FACE` | Face | Attribute on mesh faces | 2 |
| `CORNER` | Face Corner | Attribute on mesh face corner | 3 |
| `CURVE` | Spline | Attribute on spline | 4 |
| `INSTANCE` | Instance | Attribute on instance | 5 |
| `LAYER` | Layer | Attribute on Grease Pencil layer | 6 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property default_attribute_name

The attribute name used by default when the node group is used by a geometry nodes modifier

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

### property default_input

Input to use when the socket is unconnected. Requires "Hide Value".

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

### property bl_socket_idname

Name of the socket type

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


### function draw

Draw properties of the socket interface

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

#### parameter layout

Layout in the UI

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [UILayout](UILayout.md)

### function init_socket

Initialize a node socket instance

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=true`, `is_registered_optional=true`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter node

Node of the socket to initialize

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Node](Node.md)

#### parameter socket

Socket to initialize

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [NodeSocket](NodeSocket.md)

#### parameter data_path

Path to specialized socket data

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

### function from_socket

Setup template parameters from an existing socket

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=true`, `is_registered_optional=true`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter node

Node of the original socket

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Node](Node.md)

#### parameter socket

Original socket

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [NodeSocket](NodeSocket.md)

## Inherited member routes


Inherited properties:

- [NodeTreeInterfaceItem](NodeTreeInterfaceItem.md): `index`, `item_type`, `parent`, `position`.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [NodeTreeInterface](NodeTreeInterface.md) — function `new_socket`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of NodeTreeInterfaceSocket](../../../Capability%20Library/Blender%20Members/Types/NodeTreeInterfaceSocket/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
