---
title: InputObject — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/InputObject.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InputObject.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# InputObject

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InputObject.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An object created when an input begins that describes a particular user input.


An `InputObject` represents a single user input, such as mouse movement,
touches, key presses and more. It is created when an input begins.

The properties of this object vary according the
[UserInputType](InputObject.md). Each kind of input will
undergo various changes to its
[UserInputState](InputObject.md). During the lifetime of an
input, other properties which further describe the input may change, such as
[Position](InputObject.md) and [Delta](InputObject.md).
Keyboard and gamepad button presses will have the
[KeyCode](InputObject.md) property set.

Once created at the beginning of an input, the same object persists and is
updated until the input ends. As a result, you can track the object's changes
using the [Changed](Object.md) event as the user changes the input
in question. You can also place these objects into a list of active inputs
track and interact with the object after it's creation by an event such as
[UserInputService.InputBegan](UserInputService.md). This is mostly useful for touch events,
as each touch point will have a separate `InputObject`.

See also [UserInputService](UserInputService.md) whose events and functions often use
`InputObject`, and [GuiObject](GuiObject.md) whose events related to user input use
`InputObject`.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

## Properties

### InputObject.Delta

A [Vector3](../datatypes/Vector3.md) describing the delta between input movements.


A [Vector3](../datatypes/Vector3.md) describing the delta (change) between input
movements.

This is useful when used with the input's
[Position](InputObject.md) to track the position and movement
of the user's input, such as when you're creating custom movement or
camera scripts. Consider tracking input object changes using the
[Object.Changed](Object.md) event or when user input changes via events such as
[UserInputService.InputChanged](UserInputService.md) and [GuiObject.InputChanged](GuiObject.md).

Note that an [InputObject](InputObject.md) corresponding to
[UserInputType.MouseButton1](../enums/UserInputType.md) (left click) and
[UserInputType.MouseButton2](../enums/UserInputType.md) (right click) supplied from an
[InputBegan](UserInputService.md) callback will not have its
[Delta](InputObject.md) or [Position](InputObject.md)
updated once created, except for when the mouse input ends. In order to
get updated deltas for mouse inputs, you must instead reference an
[InputObject](InputObject.md) from an
[InputChanged](UserInputService.md) callback, or call
[GetMouseDelta()](UserInputService.md). However, any
[InputObjects](InputObject.md) corresponding to touch inputs will have
their delta and position updated every frame throughout their lifetime.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Input"]

### InputObject.KeyCode

Contains an Enum that describes the kind of input used.


Contains a [KeyCode](../enums/KeyCode.md) enum that describes what kind of input was used.
For types of input like keyboard, this describes what key was pressed. For
inputs like the mouse, this provides no additional information.


**Type:** KeyCode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Input"]

### InputObject.Position

A [Vector3](../datatypes/Vector3.md) describing the positional value of this input.


A [Vector3](../datatypes/Vector3.md) describing the positional value of this input.

For mouse and touch input, this is the screen position of the mouse/touch,
described in the **X** and **Y** components. The inset applied to GUI
elements (such as from the top bar) is accounted for in the position. For
the mouse wheel input, the **Z** component describes whether the wheel was
moved forward (positive number), backwards (negative number), or not at
all (`0`).

Note that an [InputObject](InputObject.md) corresponding to
[UserInputType.MouseButton1](../enums/UserInputType.md) (left click) and
[UserInputType.MouseButton2](../enums/UserInputType.md) (right click) supplied from an
[InputBegan](UserInputService.md) callback will not have its
[Delta](InputObject.md) or [Position](InputObject.md)
updated once created, except for when the mouse input ends. In order to
get updated positions for mouse inputs, you must instead reference an
[InputObject](InputObject.md) from an
[InputChanged](UserInputService.md) callback, or call
[GetMouseLocation()](UserInputService.md). However,
any [InputObjects](InputObject.md) corresponding to touch inputs will
have their delta and position updated every frame throughout their
lifetime.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Input"]

### InputObject.UserInputState

Describes the state of an input being performed, following a specific flow
depending on the [UserInputType](InputObject.md).


This property describes the state of an input being performed, following a
specific flow depending on the
[UserInputType](InputObject.md). It uses the enum of the
same name, [UserInputState](../enums/UserInputState.md).


**Type:** UserInputState

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Input"]

### InputObject.UserInputType

Describes the kind of input being performed (mouse, keyboard, gamepad,
touch, etc.).


This property describes the kind of input this [InputObject](InputObject.md)
represents, such as mouse, keyboard, touch, or gamepad input. It uses the
enum of the same name, [UserInputType](../enums/UserInputType.md).


**Type:** UserInputType

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Input"]

## Methods

### InputObject:IsModifierKeyDown

Returns whether the passed in modifier key is down.


Returns `true` if the passed in `modifierKey` such as
[Shift](../enums/ModifierKey.md) is being held down.


**Parameters**

- modifierKey (`ModifierKey`): The [ModifierKey](../enums/ModifierKey.md) to check.


**Returns**

- result (`boolean`): `true` if the passed in `modifierKey` is being held down; `false`
otherwise.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#inputobject) — 6 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
