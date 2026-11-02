---
title: InputActionType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/InputActionType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/InputActionType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# InputActionType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/InputActionType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

This enum is used by [InputAction.Type](../classes/InputAction.md) to determine which input data
type the [InputAction](../classes/InputAction.md) will receive.


This enum is used by [InputAction.Type](../classes/InputAction.md) to determine which input data
type the [InputAction](../classes/InputAction.md) will receive.


## Items

### Bool

The [InputAction](../classes/InputAction.md) will receive boolean values from button inputs,
for example `true`/`false` on press/release from inputs such as
[KeyCode.ButtonA](KeyCode.md) or [KeyCode.E](KeyCode.md). This setting also exposes the
[UIButton](../classes/InputBinding.md) property on child
[InputBindings](../classes/InputBinding.md), allowing you to easily hook up press
or release of a [GuiButton](../classes/GuiButton.md) for the action.


**Value:** 0

### Direction1D

The [InputAction](../classes/InputAction.md) will receive numerical values, generally from
analog gamepad triggers such as [KeyCode.ButtonL2](KeyCode.md) or
[KeyCode.ButtonR2](KeyCode.md). This setting also exposes the
[Up](../classes/InputBinding.md) and [Down](../classes/InputBinding.md) properties
on child [InputBindings](../classes/InputBinding.md), allowing for boolean inputs
or "1D" inputs as composite directions for the action.


**Value:** 1

### Direction2D

The [InputAction](../classes/InputAction.md) will receive [Vector2](../datatypes/Vector2.md) values, generally
from thumbstick inputs such as [KeyCode.Thumbstick1](KeyCode.md) and
[KeyCode.Thumbstick2](KeyCode.md). This setting also exposes the
[Up](../classes/InputBinding.md), [Down](../classes/InputBinding.md),
[Left](../classes/InputBinding.md), and [Right](../classes/InputBinding.md)
properties on child [InputBindings](../classes/InputBinding.md), allowing for "2D"
inputs as composite directions for the action.


**Value:** 2

### Direction3D

The [InputAction](../classes/InputAction.md) will receive [Vector3](../datatypes/Vector3.md) values from inputs
assigned to the [Up](../classes/InputBinding.md),
[Down](../classes/InputBinding.md), [Left](../classes/InputBinding.md),
[Right](../classes/InputBinding.md), [Forward](../classes/InputBinding.md),
and/or [Backward](../classes/InputBinding.md) properties on child
[InputBindings](../classes/InputBinding.md), allowing for "3D" inputs as composite
directions for the action.


**Value:** 3

### ViewportPosition

The [InputAction](../classes/InputAction.md) will receive [Vector2](../datatypes/Vector2.md) values
representing the absolute pixel (**X**, **Y**) coordinates of a pointer
input in the viewport.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
