---
title: AnimationNodeDefinition — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/AnimationNodeDefinition.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnimationNodeDefinition.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AnimationNodeDefinition

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnimationNodeDefinition.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A single node within an animation graph, connected to other nodes through
named input pins.


Represents one node in an animation graph, the node-based system that combines
animation clips and poses at runtime. Its
[NodeType](AnimationNodeDefinition.md) determines how the node
processes animation, such as playing a clip, blending or overlaying two
inputs, masking, or adjusting playback speed, while its
[NodeId](AnimationNodeDefinition.md) uniquely identifies it within
the graph. Nodes connect to one another through named input pins; changing a
node's type resets its input pins to the default set for that type.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Properties

### AnimationNodeDefinition.NodeId

A string that uniquely identifies this node within its animation graph.


A unique identifier used to reference this node among the other nodes in
its graph. Defaults to an empty string.


**Type:** string

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### AnimationNodeDefinition.NodeType

The kind of node this definition represents within its animation graph.


Determines how the node processes animation within the graph, for example
a clip source, an additive or overlay blend, a mask, or a speed adjustment
(see [AnimationNodeType](https://create.roblox.com/docs/reference/engine/enums/AnimationNodeType.md%29). Defaults to
[InvalidNode](../enums/AnimationNodeType.md). Changing this value resets the
node's input pins to the default set defined for the new type.


**Type:** AnimationNodeType

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Animation

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

## Methods

### AnimationNodeDefinition:AddInputPin

Appends a named input pin to the end of the ordered input pin list.


Appends a named input pin to the end of the ordered input pin list. The
order in which pins are added is significant for nodes such as
[AnimationNodeType.SequenceNode](../enums/AnimationNodeType.md),
[AnimationNodeType.RandomSequenceNode](../enums/AnimationNodeType.md), and
[AnimationNodeType.PrioritySelectNode](../enums/AnimationNodeType.md).


**Parameters**

- pin (`string`): Name of the input pin to append. Should match the
[Name](ObjectValue.md) of the corresponding [ObjectValue](ObjectValue.md)
wiring child.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### AnimationNodeDefinition:GetOrderedInputPinNames

Returns the current ordered list of input pin names.


Returns the current ordered list of input pin names.


**Returns**

- result (`Array`): The ordered list of input pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### AnimationNodeDefinition:RemoveInputPin

Removes the first input pin matching the given name from the ordered pin
list.


Removes the first input pin matching the given name from the ordered pin
list.


**Parameters**

- pin (`string`): Name of the input pin to remove. Only the first pin matching this name
is removed.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### AnimationNodeDefinition:SetOrderedInputPinNames

Bulk-replaces the entire ordered input pin list.


Bulk-replaces the entire ordered input pin list. Use this to reorder pins
or apply batch updates in a single call.


**Parameters**

- pins (`Array`): The new ordered list of input pin names, replacing the existing list.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

## Events

### AnimationNodeDefinition.InputPinsChanged

Fires whenever the ordered input pin list is modified.


Fires whenever the ordered input pin list is modified.


**Security:** None

**Capabilities:** ["Animation"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#animationnodedefinition) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
