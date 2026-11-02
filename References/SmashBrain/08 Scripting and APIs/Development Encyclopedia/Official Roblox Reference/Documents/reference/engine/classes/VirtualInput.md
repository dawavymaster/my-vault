---
title: VirtualInput — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/VirtualInput.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VirtualInput.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# VirtualInput

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VirtualInput.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Simulates mouse, keyboard, and pointer input as if it were performed by a real
player.


[VirtualInput](VirtualInput.md) simulates mouse, keyboard, and pointer input as if it
were performed by a real player. It is intended for **testing purposes only**
and can only be obtained by calling
[UserInputService:CreateVirtualInput()](UserInputService.md).

All input methods throw a runtime error if the simulated input would interact
with Roblox's built-in UI ([CoreGui](https://create.roblox.com/docs/reference/engine/classes/CoreGui.md%29), such as the top bar, chat window,
or escape menu. This prevents automation tests from accidentally interfering
with system UI that players depend on.


**Inherits:** [Object](Object.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Methods

### VirtualInput:SendKey

Injects a keyboard key press or release event.


This method injects a keyboard key press or release event, processed
identically to a real hardware key event.

This method throws a runtime error if [CoreGui](CoreGui.md) has keyboard focus,
which includes a [TextBox](TextBox.md) inside [CoreGui](CoreGui.md) being focused, a
[CoreGui](CoreGui.md) element selected for keyboard or gamepad navigation, or
the in-game escape menu being open. It also throws if the requested key is
permanently bound to a Roblox core action (for example, the
<kbd>Escape</kbd> key).

#### isRepeatedKey

Set `isRepeatedKey` to `true` only when simulating the OS auto-repeat
behavior that occurs while a player physically holds a key down which
fires a stream of repeated events after the initial key press. This is
meaningful only for text-manipulation keys: [KeyCode.Backspace](../enums/KeyCode.md),
[KeyCode.Delete](../enums/KeyCode.md), and the arrow keys ([KeyCode.Left](../enums/KeyCode.md),
[KeyCode.Right](../enums/KeyCode.md), [KeyCode.Up](../enums/KeyCode.md), and [KeyCode.Down](https://create.roblox.com/docs/reference/engine/enums/KeyCode.md%29). Passing
`true` for any other key throws a runtime error.

For example, to simulate holding <kbd>Backspace</kbd> to delete multiple
characters, call:

- `SendKey(true, Enum.KeyCode.Backspace, false)` for the initial press
- `SendKey(true, Enum.KeyCode.Backspace, true)` in a loop for each
  repeated event
- `SendKey(false, Enum.KeyCode.Backspace, false)` for the release

Do **not** pass `isRepeatedKey` as `true` for the initial press or the
release. For any key that does not involve text editing (game action keys,
modifier keys, function keys, etc.), always pass `false`.


**Parameters**

- isPressed (`boolean`): Whether to simulate a key press (`true`) or a key release (`false`).


- keyCode (`KeyCode`): The [KeyCode](../enums/KeyCode.md) of the key to inject.


- isRepeatedKey (`boolean`): Whether this is an auto-repeat event, as occurs when a key is held
down. Only valid for text-manipulation keys such as
[KeyCode.Backspace](../enums/KeyCode.md), [KeyCode.Delete](../enums/KeyCode.md), and the arrow keys.
Defaults to `false`.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

### VirtualInput:SendMouseButton

Injects a mouse button press or release event at the specified screen
position.


This method injects a mouse button press or release event at the given
screen-space position, processed identically to a real hardware mouse
event.

Only [UserInputType.MouseButton1](../enums/UserInputType.md), [UserInputType.MouseButton2](../enums/UserInputType.md),
and [UserInputType.MouseButton3](../enums/UserInputType.md) are supported; passing any other
value throws a runtime error.

This method throws a runtime error if the specified position overlaps an
interactive [CoreGui](CoreGui.md) element such as a button or an active overlay
in the top bar, chat window, or escape menu. It also throws if the
specified button is already in the requested state, for example pressing a
button that is already pressed.


**Parameters**

- position (`Vector2`): The screen-space position in pixels at which to inject the event.


- button (`UserInputType`): The mouse button to use. Supported values are
[UserInputType.MouseButton1](../enums/UserInputType.md), [UserInputType.MouseButton2](../enums/UserInputType.md),
and [UserInputType.MouseButton3](../enums/UserInputType.md).


- isDown (`boolean`): Whether to simulate a button press (`true`) or a button release
(`false`).


- repeatCount (`int`): The consecutive-click count for multi-click detection, such as a
double- or triple-click. Defaults to `0`.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

### VirtualInput:SendMouseDelta

Injects a relative mouse movement event. Only works while the player's
cursor is locked.


This method injects a relative mouse movement event, representing how far
the mouse moved rather than where it is on screen. This is intended for
use while the player's cursor is locked, such as in first-person camera
mode.

This method throws a runtime error when the cursor is not locked. To move
the cursor to an absolute screen position instead, use
[SendMousePosition()](VirtualInput.md).


**Parameters**

- positionDelta (`Vector2`): The relative mouse movement in pixels along each axis.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

### VirtualInput:SendMousePosition

Moves the virtual mouse cursor to the specified absolute screen position.


This method moves the virtual mouse cursor to the specified absolute
screen-space position, processed identically to a real hardware mouse-move
event.

This method throws a runtime error when the specified position overlaps an
interactive Roblox UI element (such as a button or active overlay in the
top bar, chat window, or escape menu).

To inject relative mouse movement while the cursor is locked, use
[SendMouseDelta()](VirtualInput.md) instead.


**Parameters**

- position (`Vector2`): The target screen-space position in pixels.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

### VirtualInput:SendPointerAction

Injects a scroll wheel, trackpad pan, or pinch gesture event at the
specified screen position.


This method injects a pointer action event at the given screen-space
position. The `pointerAction` dictionary accepts the following keys:

- `Wheel` (number) — Scroll wheel delta. Positive values scroll forward,
  negative values scroll backward.
- `Pan` ([Vector2](https://create.roblox.com/docs/reference/engine/datatypes/Vector2.md%29) — Trackpad pan delta in pixels.
- `Pinch` (number) — Pinch-to-zoom delta. Positive values zoom in,
  negative values zoom out.

This method throws a runtime error if the specified position overlaps an
interactive Roblox UI element (such as a button or active overlay in the
top bar, chat window, or escape menu). If all values in `pointerAction`
are zero, the call returns without injecting any event.


**Parameters**

- position (`Vector2`): The screen-space position in pixels at which to inject the event.


- pointerAction (`Dictionary`): A dictionary describing the pointer action to inject. Accepted keys
are `Wheel` (number), `Pan` ([Vector2](https://create.roblox.com/docs/reference/engine/datatypes/Vector2.md%29), and `Pinch`
(number). At least one key must have a non-zero value.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

### VirtualInput:SendTextInput

Injects a text input event as if the specified string was typed on a
keyboard.


This method injects a text input event, routing the given string directly
to the focused [TextBox](TextBox.md) or the experience's text input handler as
if the player typed it on a physical keyboard. This is useful for
populating text fields without needing to simulate individual key presses.

This method throws a runtime error if [CoreGui](CoreGui.md) has keyboard focus,
which includes a [TextBox](TextBox.md) inside [CoreGui](CoreGui.md) being focused, a
[CoreGui](CoreGui.md) element selected for keyboard or gamepad navigation, or
the in-game escape menu being open.


**Parameters**

- text (`string`): The string to inject as text input.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#virtualinput) — 6 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
