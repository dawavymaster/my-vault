---
title: GuiButton — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/GuiButton.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiButton.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# GuiButton

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiButton.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An abstract class for interactive 2D user interface elements.


[GuiButton](GuiButton.md) is an abstract class that inherits from [GuiObject](GuiObject.md).
It is the base class for the interactive, clickable [ImageButton](ImageButton.md) and
[TextButton](TextButton.md) objects. This class also defines several properties for
interactive behavior, namely [AutoButtonColor](GuiButton.md)
and [Modal](GuiButton.md).

The most important event of a [GuiButton](GuiButton.md) is
[Activated](GuiButton.md), a **multi-platform event** that fires
when the button is activated. When using a mouse, this means clicking the
button and releasing with the cursor still over the UI object. For touch, the
same applies but with a touch instead of button press. Finally, for gamepads,
[Activated](GuiButton.md) fires if a [GuiButton](GuiButton.md) is selected
when the **A** button is pressed and released. In short, this event is very
useful for multi-platform user interface programming as it provides a nice
general interface for a single user input.


**Inherits:** [GuiObject](GuiObject.md)

**Descendants:** [ImageButton](ImageButton.md), [TextButton](TextButton.md)

**Tags:** ["NotCreatable", "NotBrowsable"]

**Memory Category:** Gui

## Properties

### GuiButton.AutoButtonColor

Determines whether the button automatically changes color when the mouse
hovers over or clicks on it.


This property determines whether the button automatically changes color
when the user's [Mouse](Mouse.md) hovers over or clicks on it. If `true`, the
button will automatically change color when the mouse hovers over or
clicks on it. If `false`, the button will not change.

If you would like to customize how a button changes when the user's mouse
hovers over or clicks on it, consider using an [ImageButton](ImageButton.md) and
changing the element's [HoverImage](ImageButton.md) and
[PressedImage](ImageButton.md).

Please note that this property will not have an effect on an
[ImageButton](ImageButton.md) if its [Image](ImageButton.md) property is set
to an image. Additionally, this property will not affect an
[ImageButton](ImageButton.md) on mouse hover when its
[HoverImage](ImageButton.md) is not `nil`, nor on mouse click
if its [PressedImage](ImageButton.md) is not `nil`.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiButton.HoverHapticEffect

A [HapticEffect](HapticEffect.md) instance that will play when the [GuiButton](GuiButton.md)
is being hovered.


A [HapticEffect](HapticEffect.md) that the engine plays the first time the pointer
moves over the button, when the button transitions from its idle state to
its hover state. Assign a [HapticEffect](HapticEffect.md) to give hover feedback (for
example, a light effect on gamepad or mobile); leave it unset for no hover
haptics.

The effect plays through the standard [HapticService](HapticService.md) mixer, so
whether the player actually feels vibration depends on their device and
haptic settings. This property defaults to `nil` (no effect).


**Type:** HapticEffect

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Haptic

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiButton.Modal

If `true` while the GUI element is visible, the mouse will not be locked
unless the right mouse button is down.


If `true` while the GUI element is visible, the mouse will not be locked
unless the right mouse button is down.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiButton.PressHapticEffect

A [HapticEffect](HapticEffect.md) instance that will play when the [GuiButton](GuiButton.md)
is being pressed.


A [HapticEffect](HapticEffect.md) that the engine plays when the button enters its
pressed state. Assign a [HapticEffect](HapticEffect.md) to give press or click
feedback; leave it unset for no press haptics.

The effect plays through the standard [HapticService](HapticService.md) mixer, so
whether the player actually feels vibration depends on their device and
haptic settings. This property defaults to `nil` (no effect).


**Type:** HapticEffect

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Haptic

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiButton.Selected

A boolean property which indicates whether the object has been selected.


When set to `true`, the button renders in a highlighted "selected" state
instead of its normal idle appearance. This property defaults to `false`,
and the engine never changes it automatically; set it yourself to mark a
button as selected.

`Selected` only has a visual effect on the legacy [ButtonStyle](../enums/ButtonStyle.md)
presets (the `Roblox*` styles) with
[AutoButtonColor](GuiButton.md) enabled, where it swaps
in the button's highlighted image. It has no effect under the default
[Style](GuiButton.md) of `Custom`. It is unrelated to gamepad and
controller UI navigation; the currently focused element is tracked
separately by [SelectedObject](GuiService.md).


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Selection

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiButton.Style

Sets the style of the [GuiButton](GuiButton.md) based on a list of pre-determined
styles.


Sets the button's overall appearance from a fixed set of
[ButtonStyle](../enums/ButtonStyle.md) presets. The default value is `Custom`, which applies
no built-in styling and lets you control the button's appearance entirely
through properties such as
[BackgroundColor3](GuiObject.md) and, for an
[ImageButton](ImageButton.md), its images.

A legacy method of applying a fixed set of Roblox-themed button styles.
The remaining presets (`RobloxButton`, `RobloxButtonDefault`,
`RobloxRoundButton`, `RobloxRoundDefaultButton`, and
`RobloxRoundDropdownButton`) render Roblox-themed button art. New
interfaces should keep `Custom` and style the button directly. This
property defaults to [ButtonStyle.Custom](../enums/ButtonStyle.md).


**Type:** ButtonStyle

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

## Events

### GuiButton.Activated

Fires when the button is activated.


Fires when a left click press-and-release is detected on desktop, touch
release is detected on mobile, or **A**/cross is activated in UI
navigation mode on console. The first time this method is called,
`clickCount` will start at `0`.

As this event doesn't fire on the server, it should only be used in a
[LocalScript](LocalScript.md), or in a [Script](Script.md) with
[RunContext](Script.md) of [RunContext.Client](../enums/RunContext.md).


**Parameters**

- inputObject (`InputObject`): An [InputObject](InputObject.md) representing the user input that activated the
button.


- clickCount (`int`): The number of consecutive rapid activations, starting at 0 for the
first activation and incrementing with each subsequent activation
within quick succession of the previous one.


**Security:** None

**Capabilities:** ["UI"]

### GuiButton.MouseButton1Click

Fires when the user's mouse fully left clicks the [GuiButton](GuiButton.md).


This event fires when the user's mouse fully left clicks the
[GuiButton](GuiButton.md).

In regards to clicking, the mouse must be in bounds of the
[GuiButton](GuiButton.md) and the mouse button must be pressed down and up again
before this event fires. If the mouse leaves the bounds of the
[GuiButton](GuiButton.md) and is released, the event will not fire. If you would
like to avoid this limitation, you can use
[MouseButton1Down](GuiButton.md) and
[MouseButton1Up](GuiButton.md); these events are similar
but will fire whenever the user presses their left mouse button down or
up, respectively.


**Security:** None

**Capabilities:** ["UI"]

### GuiButton.MouseButton1Down

Fires when the user presses their left mouse button down on the
[GuiButton](GuiButton.md).


This event fires when the user presses their left mouse button down on the
[GuiButton](GuiButton.md).

For an event requiring the user to press **and** release their left mouse
on a [GuiButton](GuiButton.md) in order for the event to fire, consider using
[MouseButton1Click](GuiButton.md).


**Parameters**

- x (`int`): The mouse's **X** screen coordinate in pixels.


- y (`int`): The mouse's **Y** screen coordinate in pixels.


**Security:** None

**Capabilities:** ["UI"]

### GuiButton.MouseButton1Up

Fires when the user releases their left mouse button off of the
[GuiButton](GuiButton.md).


This event fires when the user releases their left mouse button off of the
[GuiButton](GuiButton.md).

For an event requiring the user to press **and** release their left mouse
on a [GuiButton](GuiButton.md) in order for the event to fire, consider using
[MouseButton1Click](GuiButton.md).


**Parameters**

- x (`int`): The mouse's **X** screen coordinate in pixels.


- y (`int`): The mouse's **Y** screen coordinate in pixels.


**Security:** None

**Capabilities:** ["UI"]

### GuiButton.MouseButton2Click

Fires when the user's mouse fully right clicks the [GuiButton](GuiButton.md).


This event fires when the user's mouse fully right clicks the
[GuiButton](GuiButton.md).

In regards to clicking, the mouse must be in bounds of the
[GuiButton](GuiButton.md) and the mouse button must be pressed down and up again
before this event fires. If the mouse leaves the bounds of the
[GuiButton](GuiButton.md) and is released, the event will not fire. If you would
like to avoid this limitation, you can use
[MouseButton2Down](GuiButton.md) and
[MouseButton2Up](GuiButton.md); these events are similar
but will fire whenever the user presses their right mouse button down or
up, respectively.


**Security:** None

**Capabilities:** ["UI"]

### GuiButton.MouseButton2Down

Fires when the user presses their right mouse button down on the
[GuiButton](GuiButton.md).


This event fires when the user presses their right mouse button down on
the [GuiButton](GuiButton.md).

For an event requiring the user to press **and** release their right mouse
on a [GuiButton](GuiButton.md) in order for the event to fire, consider using
[MouseButton2Click](GuiButton.md).


**Parameters**

- x (`int`): The mouse's **X** screen coordinate in pixels.


- y (`int`): The mouse's **Y** screen coordinate in pixels.


**Security:** None

**Capabilities:** ["UI"]

### GuiButton.MouseButton2Up

Fires when the user releases their right mouse button off of the
[GuiButton](GuiButton.md).


This event fires when the user releases their right mouse button off of
the [GuiButton](GuiButton.md).

For an event requiring the user to press **and** release their right mouse
on a [GuiButton](GuiButton.md) in order for the event to fire, consider using
[MouseButton2Click](GuiButton.md).


**Parameters**

- x (`int`): The mouse's **X** screen coordinate in pixels.


- y (`int`): The mouse's **Y** screen coordinate in pixels.


**Security:** None

**Capabilities:** ["UI"]

### GuiButton.SecondaryActivated

Fires when the button's "secondary" input is activated.


Fires when a right-click press-and-release is detected from a mouse, long
press is detected on a touch input, `R3` is detected from a gamepad, or
<kbd>Alt</kbd><kbd>Enter</kbd> is detected in UI navigation mode using
keyboard.


**Parameters**

- inputObject (`InputObject`): The input object representing the alternate activation action.


**Security:** None

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#guibutton) — 14 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
