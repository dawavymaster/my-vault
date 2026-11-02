---
title: Input — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: input/index.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/input/index.md
license: CC-BY-4.0 prose; MIT code samples
---

# Input

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/input/index.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

import DefaultBindings from '../includes/default-bindings.md'

Every game needs to receive user input for players to interact and view their environment. Roblox supports nearly all forms of input, including [mouse/keyboard](mouse-and-keyboard.md), [touch](mobile.md), [gamepads](gamepad.md), and VR.

## Cross-platform input

Roblox is inherently [cross‑platform](../projects/cross-platform.md), as players can discover and join games on their phone or tablet, then later continue where they left off on their PC or console. Input is especially important as part of your cross‑platform development plan.

To simplify this process, Roblox provides the [Input Action System](input-action-system.md) to define **actions** such as "jump," "sprint," or "shoot" and set up **bindings** for multiple hardware inputs to drive those actions. This frees you from thinking of all the technical aspects of hardware inputs and allows you to simply define which inputs perform which actions.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/cross-platform/Input-Actions-Jump.png)

## Input type detection

In cross‑platform development, it's important that you determine and respond to the **primary** input type a player is using, normally to ensure that [UI&nbsp;elements](../ui/index.md#ui-objects) like on‑screen buttons and menus work elegantly across devices.

For example, a touch‑enabled device assumes touch is the default input and that touch buttons may appear for actions, but if a player connects an additional bluetooth keyboard/mouse or gamepad, you can assume they want to switch to that as the **primary** input type and possibly use touch as a backup input for on‑screen UI. The read‑only [UserInputService.PreferredInput](../reference/engine/classes/UserInputService.md) property is a convenient way to test for and adapt to multiple input types across multiple device types, based on anticipated player behavior.





### Behavior


The value of [PreferredInput](../reference/engine/classes/UserInputService.md) changes based on built‑in device inputs and the player's most recent interaction with a connected gamepad or keyboard/mouse. Examples include:

<table>
	<thead>
		<tr>
			<th>Real-World Scenario</th>
			<th>`PreferredInput`</th>
		</tr>
	</thead>
	<tbody>
		<tr>
			<td>Player is using a phone with no other connected input devices; no possibility of an input type change.</td>
			<td>[Touch](../reference/engine/enums/PreferredInput.md)</td>
		</tr>
		<tr>
			<td>Player is using a mobile device with a bluetooth keyboard & mouse connected, but no gamepad is connected.</td>
			<td>[KeyboardAndMouse](../reference/engine/enums/PreferredInput.md)</td>
		</tr>
		<tr>
			<td>Player is using a tablet with a bluetooth gamepad connected, but no keyboard or mouse is connected.</td>
			<td>[Gamepad](../reference/engine/enums/PreferredInput.md)</td>
		</tr>
		<tr>
			<td>Player is using an Xbox or PlayStation with a bluetooth keyboard & mouse connected and has most recently interacted with the keyboard or mouse.</td>
			<td>[KeyboardAndMouse](../reference/engine/enums/PreferredInput.md)</td>
		</tr>
		<tr>
			<td>Player is on a Windows or Mac PC with a gamepad connected and has most recently interacted with the gamepad.</td>
			<td>[Gamepad](../reference/engine/enums/PreferredInput.md)</td>
		</tr>
	</tbody>
</table>




### Benefits


Importantly, the [PreferredInput](../reference/engine/classes/UserInputService.md) property overcomes the following issues related to [UserInputService.TouchEnabled](../reference/engine/classes/UserInputService.md) and [UserInputService:GetLastInputType()](../reference/engine/classes/UserInputService.md), both traditionally used to detect input types.

- [TouchEnabled](../reference/engine/classes/UserInputService.md) is `true` on laptops with touch screens, so it is **not** a proper "is&nbsp;mobile" check.
- UI layouts for gamepad or keyboard/mouse may be more appropriate even if a device has touch capability, for example a mobile device with a bluetooth gamepad connected.
- Multiple [GetLastInputType()](../reference/engine/classes/UserInputService.md) values may represent the same input device, requiring compound `or` logic in scripts. For example, [MouseWheel](../reference/engine/enums/UserInputType.md), [MouseMovement](../reference/engine/enums/UserInputType.md), and [MouseButton1](../reference/engine/enums/UserInputType.md) all represent a mouse.
- [GetLastInputType()](../reference/engine/classes/UserInputService.md) frequently thrashes between [MouseMovement](../reference/engine/enums/UserInputType.md) and [Keyboard](../reference/engine/enums/UserInputType.md) which may cause code to run more often than expected. Similarly, thrashes between [Touch](../reference/engine/enums/UserInputType.md) and [Gamepad[]](../reference/engine/enums/UserInputType.md) may cause on‑screen UI to flicker between layouts.
- [GetLastInputType()](../reference/engine/classes/UserInputService.md) may return confusing values such as [TextInput](../reference/engine/enums/UserInputType.md), [Focus](../reference/engine/enums/UserInputType.md), and [InputMethod](../reference/engine/enums/UserInputType.md).



For advanced workflows or control schemes that rely on detecting and responding to the player's **specific** most recent UserInputType, you can continue using UserInputService:GetLastInputType() and UserInputService.LastInputTypeChanged.








The following [LocalScript](../reference/engine/classes/LocalScript.md) is a template for initially detecting the preferred input and responding to changes during gameplay.

```lua title="PreferredInput detection"
local UserInputService = game:GetService("UserInputService")

local function preferredInputChanged()
	local preferredInput = UserInputService.PreferredInput

	if preferredInput == Enum.PreferredInput.Touch then
		-- Player is on touch-enabled device with no other input types available/connected
		print("Touch")
	elseif preferredInput == Enum.PreferredInput.Gamepad then
		-- Player has connected or most recently interacted with a gamepad
		print("Gamepad")
	elseif preferredInput == Enum.PreferredInput.KeyboardAndMouse then
		-- Player has connected or most recently interacted with a keyboard or mouse
		print("KeyboardAndMouse")
	end
end

preferredInputChanged()

UserInputService:GetPropertyChangedSignal("PreferredInput"):Connect(function()
	preferredInputChanged()
end)
```

## Default bindings

<DefaultBindings components={props.components} />

Related: [Subject index](../../Indexes/input.md) · [Reference home](../../INDEX.md)
