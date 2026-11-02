---
title: InputAction — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/InputAction.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InputAction.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# InputAction

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InputAction.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Defines a gameplay action mechanic. These actions are then mapped to hardware
inputs using [InputBinding](InputBinding.md).


`InputAction` defines a gameplay action mechanic such as "Jump," "Sprint," or
"Shoot." These actions are then mapped to hardware inputs using
[InputBinding](InputBinding.md). An `InputAction` will check for its first ancestor type
of [InputContext](InputContext.md) and register itself to that context (if there is no
ancestor context, it will be registered to a default context).


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Properties

### InputAction.BoolState

Non-scriptable read-only property useful for debugging
[Bool](../enums/InputActionType.md) input actions.


A non-scriptable read-only property only visible in Studio, primarily
useful for debugging while testing an `InputAction` with
[Type](InputAction.md) of [Bool](../enums/InputActionType.md).


**Type:** boolean

**Tags:** ["ReadOnly", "NotReplicated", "NotScriptable"]

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Input"]

### InputAction.Direction1DState

Non-scriptable read-only property useful for debugging
[Direction1D](../enums/InputActionType.md) input actions.


A non-scriptable read-only property only visible in Studio, primarily
useful for debugging while testing an `InputAction` with
[Type](InputAction.md) of [Direction1D](../enums/InputActionType.md).


**Type:** float

**Tags:** ["ReadOnly", "NotReplicated", "NotScriptable"]

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Input"]

### InputAction.Direction2DState

Non-scriptable read-only property useful for debugging
[Direction2D](../enums/InputActionType.md) input actions.


A non-scriptable read-only property only visible in Studio, primarily
useful for debugging while testing an `InputAction` with
[Type](InputAction.md) of [Direction2D](../enums/InputActionType.md).


**Type:** Vector2

**Tags:** ["ReadOnly", "NotReplicated", "NotScriptable"]

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Input"]

### InputAction.Direction3DState

Non-scriptable read-only property useful for debugging
[Direction3D](../enums/InputActionType.md) input actions.


A non-scriptable read-only property only visible in Studio, primarily
useful for debugging while testing an `InputAction` with
[Type](InputAction.md) of [Direction3D](../enums/InputActionType.md).


**Type:** Vector3

**Tags:** ["ReadOnly", "NotReplicated", "NotScriptable"]

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Input"]

### InputAction.DisplayName

Localized display name for this action.


A custom string used to show a localized display name for this action in
UI elements such as a controls help menu.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Display

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

**Simulationaccess:** true

### InputAction.Enabled

Determines if the `InputAction` is enabled or not.


Determines if the `InputAction` is enabled or not. The action state will
be reset if this property is toggled to `false`.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

**Simulationaccess:** true

### InputAction.PreferredBinding

The [InputBinding](InputBinding.md) best matching the player's current input device.


A read-only reference to the [InputBinding](InputBinding.md) child that matches the
player's current input device using
[UserInputService.PreferredInput](UserInputService.md).


**Type:** InputBinding

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Input"]

### InputAction.Type

Specifies what type of input value the action is expecting.


Specifies what type of input value the action is expecting. See
[InputActionType](../enums/InputActionType.md) for more details.


**Type:** InputActionType

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

**Simulationaccess:** true

### InputAction.ViewportPositionState

Non-scriptable read-only property useful for debugging
[ViewportPosition](../enums/InputActionType.md) input actions.


A non-scriptable read-only property only visible in Studio, primarily
useful for debugging while testing an `InputAction` with
[Type](InputAction.md) of [ViewportPosition](../enums/InputActionType.md).


**Type:** Vector2

**Tags:** ["ReadOnly", "NotReplicated", "NotScriptable"]

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Input"]

## Methods

### InputAction:Fire

Updates the `InputAction` to the given state and fires the appropriate
signals.


Updates the `InputAction` to the given state and fires the appropriate
signals. This method is most useful for script‑triggered "input" where the
passed `state` should trigger events like
[Pressed](InputAction.md) or
[StateChanged](InputAction.md) regardless of whether the
player triggered that state through normal inputs.

This method will only accept a `state` parameter that matches the
[Type](InputAction.md) and attempting to call it with a mismatched
type will cause an error, for example passing a state of `0.5` when the
[Type](InputAction.md) is [Bool](../enums/InputActionType.md).

Note that this method follows the conditions of
[Pressed](InputAction.md),
[Released](InputAction.md), and
[StateChanged](InputAction.md). For example, if you make
multiple consecutive calls to `Fire()` with a state of `true`,
[StateChanged](InputAction.md) will only fire on the first
state change and the subsequent calls to `Fire()` will do nothing.


**Parameters**

- state (`Variant`): 

**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** Use `Class.InputBinding:Fire()` with a `Enum.InputBindingType|Scriptable`
binding instead.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

**Simulationaccess:** true

### InputAction:GetState

Returns the current state of the [InputAction](InputAction.md).


Returns the current state of the [InputAction](InputAction.md), for example `true`
for an action with [Type](InputAction.md) set to
[Bool](../enums/InputActionType.md).


**Returns**

- result (`Variant`): The current state of [InputAction](InputAction.md).


**Security:** None

**Thread Safety:** Safe

**Capabilities:** ["Input"]

**Simulationaccess:** true

## Events

### InputAction.Pressed

Fires only when the [InputAction.Type](InputAction.md) is set to
[Bool](../enums/InputActionType.md) on a state transition from `false` to `true`.


This event fires only when the [Type](InputAction.md) is set to
[Bool](../enums/InputActionType.md), and only when the state transitions from
`false` to `true`.


**Security:** None

**Capabilities:** ["Input"]

### InputAction.Released

Fires only when the [InputAction.Type](InputAction.md) is set to
[Bool](../enums/InputActionType.md) on a state transition from `true` to `false`.


This event fires only when the [Type](InputAction.md) is set to
[Bool](../enums/InputActionType.md), and only when the state transitions from
`true` to `false`.


**Security:** None

**Capabilities:** ["Input"]

### InputAction.StateChanged

Fires for all [InputActionType](../enums/InputActionType.md) types whenever the state changes,
except if the state attempts to transition to the same state.


This event fires for all [InputActionType](../enums/InputActionType.md) types whenever the state
changes, except if the state attempts to transition to the same state.


**Parameters**

- value (`Variant`): The new state of the [InputAction](InputAction.md).


**Security:** None

**Capabilities:** ["Input"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#inputaction) — 14 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
