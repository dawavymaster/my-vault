---
title: Mouse and keyboard input — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: input/mouse-and-keyboard.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/input/mouse-and-keyboard.md
license: CC-BY-4.0 prose; MIT code samples
---

# Mouse and keyboard input

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/input/mouse-and-keyboard.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

A large percentage of Roblox sessions are played on devices with a mouse and keyboard, so it's important to support these inputs when designing a game for a wide audience.

To simplify [cross‑platform](../projects/cross-platform.md) inputs, including mouse/keyboard, Roblox provides the [Input Action System](input-action-system.md) to define **actions** such as "jump," "sprint," or "shoot" and set up **bindings** for multiple hardware inputs to drive those actions.

Roblox also supports general mouse/keyboard input through [UserInputService](../reference/engine/classes/UserInputService.md) events like [InputBegan](../reference/engine/classes/UserInputService.md) and [InputEnded](../reference/engine/classes/UserInputService.md) and methods like [IsKeyDown()](../reference/engine/classes/UserInputService.md) to check if a particular key is pressed on a keyboard.

## Input type detection

In cross‑platform development, it's important that you determine and respond to the [PreferredInput](../reference/engine/classes/UserInputService.md) type a player is using, normally to ensure that [UI&nbsp;elements](../ui/index.md#ui-objects) like on-screen buttons and menus work elegantly and support interaction across devices.

For example, a PC or laptop assumes mouse/keyboard is the default input, but a player may choose to connect a bluetooth gamepad. In this case, mouse/keyboard remains a valid input, but you can assume the player wants to switch to the connected gamepad as the **primary** input type.

See [input type detection](index.md#input-type-detection) for more information.

## Generic mouse/key input

Beyond the [Input Action System](input-action-system.md), you can capture mouse and keyboard inputs using [UserInputService](../reference/engine/classes/UserInputService.md). The following [LocalScript](../reference/engine/classes/LocalScript.md), when placed in [StarterPlayerScripts](../reference/engine/classes/StarterPlayerScripts.md), captures the began and ended phases of key and mouse clicks and prints the result to the [Output](../studio/output.md) window.

```lua title="LocalScript - Output Key/Mouse Began and Ended"
local UserInputService = game:GetService("UserInputService")

local function onInputBegan(inputObject, processedEvent)
	-- Return if another script has already processed the input
	if processedEvent then return end
	
	print(inputObject.KeyCode.Name, "began!", inputObject.Position)
end

local function onInputEnded(inputObject, processedEvent)
	-- Return if another script has already processed the input
	if processedEvent then return end
	
	print(inputObject.KeyCode.Name, "ended!", inputObject.Position)
end

UserInputService.InputBegan:Connect(onInputBegan)
UserInputService.InputEnded:Connect(onInputEnded)
```

## Mouse icon

You can customize the appearance and behavior of a player's mouse icon within your game to create a cohesive style across all of your UI elements. This includes temporarily changing the player's mouse icon in specific circumstances, such as hovering over a button.





### Change Icon


You can change the player's mouse icon in a [LocalScript](../reference/engine/classes/LocalScript.md) by setting the [MouseIcon](../reference/engine/classes/UserInputService.md) property in [UserInputService](../reference/engine/classes/UserInputService.md) to a custom Roblox asset ID. For example, the following [LocalScript](../reference/engine/classes/LocalScript.md) changes the player's default mouse icon to a circle with a blue dot in the middle.

```lua highlight="3"
local UserInputService = game:GetService("UserInputService")

UserInputService.MouseIcon = "rbxassetid://3400146391"
```





### Hide Icon


You can hide the player's mouse icon by setting the [UserInputService.MouseIconEnabled](../reference/engine/classes/UserInputService.md) to `false` in a [LocalScript](../reference/engine/classes/LocalScript.md). For example, the following code switches the mouse icon from visible to invisible and back every two seconds.

```lua highlight="5,7"
local UserInputService = game:GetService("UserInputService")

while true do
	task.wait(2)
	UserInputService.MouseIconEnabled = false
	task.wait(2)
	UserInputService.MouseIconEnabled = true
end
```





### Lock Icon


You can lock the mouse icon's position to the screen using [UserInputService.MouseBehavior](../reference/engine/classes/UserInputService.md) with a [MouseBehavior](../reference/engine/enums/MouseBehavior.md) value of [LockCurrentPosition](../reference/engine/enums/MouseBehavior.md) or [LockCenter](../reference/engine/enums/MouseBehavior.md), then unlock it again with a value of [Default](../reference/engine/enums/MouseBehavior.md).

If a player's mouse icon is locked in a position, [UserInputService.InputChanged](../reference/engine/classes/UserInputService.md) still fires when the player moves the mouse, passing in the distance the mouse has moved. For example, the following code sample locks the player's mouse icon after one second, then Studio prints the mouse delta whenever the player moves their mouse.

```lua highlight="5"
local UserInputService = game:GetService("UserInputService")

task.wait(5)

UserInputService.MouseBehavior = Enum.MouseBehavior.LockCurrentPosition

UserInputService.InputChanged:Connect(function(inputObject)
	if inputObject.UserInputType == Enum.UserInputType.MouseMovement then
		print("Mouse delta is (" .. tostring(inputObject.Delta.X) .. ", " ..  tostring(inputObject.Delta.Y) .. ")")
	end
end)
```

Related: [Subject index](../../Indexes/input.md) · [Reference home](../../INDEX.md)
