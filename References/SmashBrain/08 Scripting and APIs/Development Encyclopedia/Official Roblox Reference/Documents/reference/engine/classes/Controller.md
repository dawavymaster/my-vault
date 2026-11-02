---
title: Controller — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Controller.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Controller.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Controller

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Controller.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The base class for controller objects, such as the [HumanoidController](HumanoidController.md)
object.


The base class for controller objects, such as the [HumanoidController](HumanoidController.md)
object.


**Inherits:** [Instance](Instance.md)

**Descendants:** [HumanoidController](HumanoidController.md), [SkateboardController](SkateboardController.md), [VehicleController](VehicleController.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

## Methods

### Controller:BindButton

Activates an overriding bind on the specified button.


Activates an overriding bind on the specified button.


**Code Samples:** ["Controller-BindButton1"]

**Parameters**

- button (`Button`): The [Button](../enums/Button.md) to bind.


- caption (`string`): The text to display for the bound button.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

### Controller:bindButton

**Parameters**

- button (`Button`): 

- caption (`string`): 

**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This function is a deprecated variant of `Class.Controller:BindButton()`
which should be used instead.


**Security:** None

**Thread Safety:** Unsafe

### Controller:GetButton

Returns whether or not Button is being pressed.


Returns whether or not Button is being pressed.


**Parameters**

- button (`Button`): The [Button](../enums/Button.md) whose pressed state to check.


**Returns**

- result (`boolean`): Whether the specified button is currently pressed.


**Security:** None

**Thread Safety:** Unsafe

### Controller:getButton

**Parameters**

- button (`Button`): 

**Returns**

- result (`boolean`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This function is a deprecated variant of `Class.Controller:GetButton()`
which should be used instead.


**Security:** None

**Thread Safety:** Unsafe

### Controller:UnbindButton

Removes the bind on button.


Removes the bind on button.


**Parameters**

- button (`Button`): The [Button](../enums/Button.md) to unbind.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

## Events

### Controller.ButtonChanged

Fired when the pressed state of a bound button is changed. This event can
be used in conjunction with [Controller:GetButton()](Controller.md) to see whether
a bound button is being pressed down or not.


Fired when the pressed state of a bound button is changed. This event can
be used in conjunction with [Controller:GetButton()](Controller.md) to see whether
a bound button is being pressed down or not.


**Parameters**

- button (`Button`): The [Button](../enums/Button.md) whose pressed state changed.


**Security:** None

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#controller) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
