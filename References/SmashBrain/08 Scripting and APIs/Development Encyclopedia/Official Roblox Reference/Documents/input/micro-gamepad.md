---
title: Micro gamepad input — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: input/micro-gamepad.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/input/micro-gamepad.md
license: CC-BY-4.0 prose; MIT code samples
---

# Micro gamepad input

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/input/micro-gamepad.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

Roblox experiences can receive input from **micro gamepads**, navigation-focused controllers that typically provide a directional pad and can include additional buttons. TV remotes are one type of micro gamepad; they commonly provide a directional pad, center button, and back button. Micro gamepads use the [Gamepad1](https://create.roblox.com/docs/reference/engine/enums/UserInputType.md%29%E2%80%93%5BGamepad8%5D%28../reference/engine/enums/UserInputType) input slots and are represented as [MicroGamepad](../reference/engine/enums/PreferredInput.md) when they are the player's preferred input.

TV remotes expose TV remote-specific keycodes, but their button events currently map to legacy gamepad keycodes before reaching experience code. Use the [Input Action System](input-action-system.md) or [ContextActionService](../reference/engine/classes/ContextActionService.md) to bind actions to those legacy events.

## Input type detection

[MicroGamepad](../reference/engine/enums/PreferredInput.md) is a future API for identifying TV remotes and other navigation-focused controllers. It is not currently set for these devices, so until runtime support is complete, check the supported keycodes for [Gamepad1](../reference/engine/enums/UserInputType.md):

```lua
local UserInputService = game:GetService("UserInputService")

local function isMicroGamepadPreferred()
	local gamepad = Enum.UserInputType.Gamepad1
	if not UserInputService:GetGamepadConnected(gamepad) then
		return false
	end

	local supportsThumbstick1 = UserInputService:GamepadSupports(
		gamepad,
		Enum.KeyCode.Thumbstick1
	)
	local supportsThumbstick2 = UserInputService:GamepadSupports(
		gamepad,
		Enum.KeyCode.Thumbstick2
	)

	return not supportsThumbstick1 and not supportsThumbstick2
end
```

[Gamepad1](../reference/engine/enums/UserInputType.md) is always the most preferred connected gamepad. If a player has only a TV remote, it occupies [Gamepad1](../reference/engine/enums/UserInputType.md). If another gamepad is connected, that gamepad occupies [Gamepad1](../reference/engine/enums/UserInputType.md) instead. Therefore, checking that [Gamepad1](../reference/engine/enums/UserInputType.md) supports neither [Thumbstick1](../reference/engine/enums/KeyCode.md) nor [Thumbstick2](../reference/engine/enums/KeyCode.md) indicates that the currently preferred gamepad is a micro gamepad.

If you need to identify a TV remote specifically, check whether the preferred gamepad supports [ButtonCenter](../reference/engine/enums/KeyCode.md) in addition to checking its micro gamepad capabilities:

```lua
local UserInputService = game:GetService("UserInputService")

local function isTVRemotePreferred()
	return isMicroGamepadPreferred()
		and UserInputService:GamepadSupports(
			Enum.UserInputType.Gamepad1,
			Enum.KeyCode.ButtonCenter
		)
end
```

Reuse `isMicroGamepadPreferred()` in your action handlers instead of implementing device detection separately for each action system. Use `isTVRemotePreferred()` only when behavior must be specific to a TV remote rather than to micro gamepads generally.

## Micro gamepad keycodes

Micro gamepads can expose these navigation-oriented keycodes. TV remotes commonly support this set:

<table>
<thead>
  <tr>
    <th>Keycode</th>
    <th>Meaning</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[ButtonUp](../reference/engine/enums/KeyCode.md)</td>
    <td>Move focus or selection up.</td>
  </tr>
  <tr>
    <td>[ButtonDown](../reference/engine/enums/KeyCode.md)</td>
    <td>Move focus or selection down.</td>
  </tr>
  <tr>
    <td>[ButtonLeft](../reference/engine/enums/KeyCode.md)</td>
    <td>Move focus or selection left.</td>
  </tr>
  <tr>
    <td>[ButtonRight](../reference/engine/enums/KeyCode.md)</td>
    <td>Move focus or selection right.</td>
  </tr>
  <tr>
    <td>[ButtonCenter](../reference/engine/enums/KeyCode.md)</td>
    <td>Confirm, select, or activate the focused item.</td>
  </tr>
  <tr>
    <td>[ButtonBack](../reference/engine/enums/KeyCode.md)</td>
    <td>Cancel, close, or return to the previous screen.</td>
  </tr>
</tbody>
</table>

These are example TV remote capabilities; experiences might encounter additional supported keycodes. See [Legacy gamepad control schema](#legacy-gamepad-control-schema) for how these keycodes currently map to gamepad events.

## Legacy gamepad control schema

Until raw TV remote events are available, bind actions to the legacy keycodes generated by TV remote input. The mapping depends on the input context:

<table>
<thead>
  <tr>
    <th>TV remote keycode</th>
    <th>Context</th>
    <th>Current gamepad event</th>
    <th>Common use</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[ButtonCenter](../reference/engine/enums/KeyCode.md)</td>
    <td>All contexts</td>
    <td>[ButtonA](../reference/engine/enums/KeyCode.md)</td>
    <td>Select or jump.</td>
  </tr>
  <tr>
    <td>[ButtonBack](../reference/engine/enums/KeyCode.md)</td>
    <td>All contexts</td>
    <td>[ButtonB](../reference/engine/enums/KeyCode.md)</td>
    <td>Go back, dismiss a dialog, or open the selector menu.</td>
  </tr>
  <tr>
    <td>[ButtonUp](../reference/engine/enums/KeyCode.md), [ButtonDown](../reference/engine/enums/KeyCode.md), [ButtonLeft](../reference/engine/enums/KeyCode.md), [ButtonRight](../reference/engine/enums/KeyCode.md)</td>
    <td>Menu, selection mode, or virtual cursor</td>
    <td>[DPadUp](../reference/engine/enums/KeyCode.md), [DPadDown](../reference/engine/enums/KeyCode.md), [DPadLeft](../reference/engine/enums/KeyCode.md), [DPadRight](../reference/engine/enums/KeyCode.md)</td>
    <td>Navigate focus or selection.</td>
  </tr>
  <tr>
    <td>[ButtonUp](../reference/engine/enums/KeyCode.md), [ButtonDown](../reference/engine/enums/KeyCode.md)</td>
    <td>Studio or experience with Classic Camera</td>
    <td>[Thumbstick1](../reference/engine/enums/KeyCode.md)</td>
    <td>Move the character.</td>
  </tr>
  <tr>
    <td>[ButtonLeft](../reference/engine/enums/KeyCode.md), [ButtonRight](../reference/engine/enums/KeyCode.md)</td>
    <td>Studio or experience with Classic Camera</td>
    <td>[Thumbstick2](../reference/engine/enums/KeyCode.md)</td>
    <td>Rotate the camera.</td>
  </tr>
  <tr>
    <td>[ButtonUp](../reference/engine/enums/KeyCode.md), [ButtonDown](../reference/engine/enums/KeyCode.md), [ButtonLeft](../reference/engine/enums/KeyCode.md), [ButtonRight](../reference/engine/enums/KeyCode.md)</td>
    <td>Studio or experience with Follow Camera</td>
    <td>[Thumbstick1](../reference/engine/enums/KeyCode.md)</td>
    <td>Move the character with an auto-rotated camera.</td>
  </tr>
</tbody>
</table>



Do not use legacy keycodes alone to identify a TV remote. The same keycodes can also come from a full gamepad.



## Binding actions

Choose the approach that matches your experience:

- Use the [Input Action System](input-action-system.md) (IAS) for new input architecture or a structured migration. IAS uses [InputContext](../reference/engine/classes/InputContext.md), [InputAction](../reference/engine/classes/InputAction.md), and [InputBinding](../reference/engine/classes/InputBinding.md) instances and action events such as `Pressed` and `Released`.
- Use [ContextActionService](../reference/engine/classes/ContextActionService.md) (CAS) if your experience already relies on [ContextActionService](../reference/engine/classes/ContextActionService.md) bindings.

Both examples below reuse the `isMicroGamepadPreferred()` helper from the [input type detection](#input-type-detection) section.

### Option 1: Input Action System

For example, create `ConfirmOrJump` and `BackOrCancel` actions with legacy [ButtonA](../reference/engine/enums/KeyCode.md) and [ButtonB](../reference/engine/enums/KeyCode.md) bindings:

```lua
local ReplicatedStorage = game:GetService("ReplicatedStorage")

-- Create these InputAction instances and bindings in Studio:
-- ReplicatedStorage.Inputs.NavigationContext.ConfirmOrJump -> ButtonA
-- ReplicatedStorage.Inputs.NavigationContext.BackOrCancel -> ButtonB
local navigationContext = ReplicatedStorage:WaitForChild("Inputs"):WaitForChild("NavigationContext")
local confirmOrJump = navigationContext:WaitForChild("ConfirmOrJump")
local backOrCancel = navigationContext:WaitForChild("BackOrCancel")

confirmOrJump.Pressed:Connect(function()
	if isMicroGamepadPreferred() then
		ActivateFocusedItem()
	else
		Jump()
	end
end)

backOrCancel.Pressed:Connect(function()
	if isMicroGamepadPreferred() then
		NavigateBack()
	else
		CancelGameplayAction()
	end
end)
```

For example, directional navigation actions can use [DPadUp](../reference/engine/enums/KeyCode.md), [DPadDown](../reference/engine/enums/KeyCode.md), [DPadLeft](../reference/engine/enums/KeyCode.md), and [DPadRight](../reference/engine/enums/KeyCode.md) bindings and call focus-navigation functions only when `isMicroGamepadPreferred()` returns `true`. Use separate input contexts for navigation and gameplay so the same legacy button does not trigger both actions simultaneously.

### Option 2: ContextActionService

If your experience already uses CAS, keep the existing bindings and reuse the same capability check:

```lua
local ContextActionService = game:GetService("ContextActionService")

local function confirmOrJump(actionName, inputState)
	if inputState ~= Enum.UserInputState.Begin then
		return Enum.ContextActionResult.Pass
	end

	if isMicroGamepadPreferred() then
		ActivateFocusedItem()
	else
		Jump()
	end

	return Enum.ContextActionResult.Sink
end

ContextActionService:BindAction(
	"ConfirmOrJump",
	confirmOrJump,
	false,
	Enum.KeyCode.ButtonA
)
```

Use the same pattern for [ButtonB](../reference/engine/enums/KeyCode.md) and the D-pad bindings. Return [Pass](../reference/engine/enums/ContextActionResult.md) for input states you don't handle so other bound actions can still process them, and return [Sink](../reference/engine/enums/ContextActionResult.md) once you handle the input.

In the future, raw TV remote events will allow IAS or CAS actions to bind directly to [ButtonUp](../reference/engine/enums/KeyCode.md), [ButtonDown](../reference/engine/enums/KeyCode.md), [ButtonLeft](../reference/engine/enums/KeyCode.md), [ButtonRight](../reference/engine/enums/KeyCode.md), [ButtonCenter](../reference/engine/enums/KeyCode.md), and [ButtonBack](../reference/engine/enums/KeyCode.md), without legacy-keycode branching.

## Designing UI for TV remote input

- Provide a visible focus state for the selected item.
- Make every interactive item reachable with the four directional buttons.
- Use the center button for the primary action.
- Use the back button consistently to close, cancel, or return.
- Preserve focus when opening and closing menus.
- Use large controls and clear spacing for a 10-foot viewing experience.

## Controller emulation

Test on the target TV platform with a physical remote whenever possible. You can also emulate Android TV in Studio with the **Device Emulator** and [Controller&nbsp;Emulator](gamepad.md#controller-emulation).

Selecting Android TV makes Studio render a TV-sized 1920&times;1080 viewport and enables a virtual TV Remote on [Gamepad1](../reference/engine/enums/UserInputType.md). The remote is driven from the keyboard or mouse and follows the same input path as a connected TV remote.

To test TV remote input:

1. Open Studio's **Test** menu, enable **Device Emulator**, and select the Android TV device in the Device Emulator.
1. Open the **Controller Emulator** and select **TV Remote** from the controller picker. The **TV Remote** controller is available only when Android TV is selected in the Device Emulator.
1. Use the displayed keyboard controls to send D-pad, center, and back input.
1. Verify the resulting [InputBegan](../reference/engine/classes/UserInputService.md), [InputChanged](../reference/engine/classes/UserInputService.md), and action events in your experience.

[Upstream media: View of the TV Remote controller in the Controller Emulator.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Controller-Emulator-TVRemote.png)

You can control the virtual remote with the keyboard or mouse using the displayed mappings. To view or change those mappings, use **Edit mappings** in the Controller Emulator; see [Controller emulation](gamepad.md#controller-emulation) for more details.

Related: [Subject index](../../Indexes/input.md) · [Reference home](../../INDEX.md)
