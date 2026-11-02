---
title: Mobile input — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: input/mobile.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/input/mobile.md
license: CC-BY-4.0 prose; MIT code samples
---

# Mobile input

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/input/mobile.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

The majority of Roblox sessions are played on mobile devices, so it's important to consider the mobile [device orientation](#device-orientation) and other [cross‑platform](../projects/cross-platform.md) factors when designing a game for a wide audience.

To simplify cross‑platform inputs, including player interaction with virtual buttons, Roblox provides the [Input Action System](input-action-system.md) to define **actions** such as "jump," "sprint," or "shoot" and set up **bindings** for multiple hardware inputs to drive those actions.

Roblox also supports native mobile features like [haptic feedback](#haptic-feedback), touch gestures such as [TouchSwipe](../reference/engine/classes/UserInputService.md) and [TouchPinch](../reference/engine/classes/UserInputService.md), or accelerometer and gyroscope functionality on [AccelerometerEnabled](../reference/engine/classes/UserInputService.md) and [GyroscopeEnabled](../reference/engine/classes/UserInputService.md) devices.

## Input type detection

In cross‑platform development, it's important that you determine and respond to the [PreferredInput](../reference/engine/classes/UserInputService.md) type a player is using, normally to ensure that [UI&nbsp;elements](../ui/index.md#ui-objects) like on-screen buttons and menus work elegantly and support interaction across devices.

For example, a touch-enabled device assumes touch is the default input and that touch-buttons may appear for actions, but a player may choose to connect a bluetooth gamepad. In this case, touch remains a valid input, but you can assume the player wants to switch to the connected gamepad as the **primary** input type and possibly use touch as a backup input for on-screen UI.

See [input type detection](index.md#input-type-detection) for more information.

## Device orientation

By default, Roblox games run in **landscape** mode, allowing the game to switch between landscape "left" and landscape "right" as the player's device rotates. However, games can be locked to a particular orientation if desired.

There are five different orientation modes, including two sensor-based modes and three locked modes.&sup1; Each of these can be set as the **default** orientation through [StarterGui.ScreenOrientation](../reference/engine/classes/StarterGui.md), accessible through Studio's [Properties](../studio/properties.md) window.

<table>
<thead>
  <tr>
    <th colspan="2">Sensor Modes</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[LandscapeSensor](../reference/engine/enums/ScreenOrientation.md)</td>
    <td>The default Roblox setting in which the game always appears in landscape mode (no portrait mode) and the device detects its physical orientation to ensure the game view is always oriented upward.</td>
  </tr>
  <tr>
    <td>[Sensor](../reference/engine/enums/ScreenOrientation.md)</td>
    <td>The device detects its physical orientation to ensure the game view is always oriented upward, switching between landscape and portrait mode as needed.</td>
  </tr>
</tbody>
<thead>
  <tr>
    <th colspan="2">Locked Modes</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[LandscapeLeft](../reference/engine/enums/ScreenOrientation.md)</td>
    <td>On devices with a virtual home/nav bar, its touch region is at the bottom of the display. On devices with a physical home button, the home button is to the left of the display.</td>
  </tr>
  <tr>
    <td>[LandscapeRight](../reference/engine/enums/ScreenOrientation.md)</td>
    <td>On devices with a virtual home/nav bar, its touch region is at the bottom of the display. On devices with a physical home button, the home button is to the right of the display.</td>
  </tr>
  <tr>
    <td>[Portrait](../reference/engine/enums/ScreenOrientation.md)</td>
    <td>On devices with a virtual home/nav bar, its touch region is at the bottom of the display. On devices with a physical home button, the home button is below the display.</td>
  </tr>
</tbody>
</table>


&sup1; Roblox does not include a "portrait upside-down" mode since many devices do not natively support that orientation




Beyond the default [StarterGui.ScreenOrientation](../reference/engine/classes/StarterGui.md) property, you can change orientation during gameplay through [PlayerGui.ScreenOrientation](../reference/engine/classes/PlayerGui.md). This can be useful when a game needs to enforce an orientation, such as locking the view to [Portrait](../reference/engine/enums/ScreenOrientation.md) for a minigame.

The following code in a [LocalScript](../reference/engine/classes/LocalScript.md) sets the screen orientation to portrait after a short delay:

```lua title="LocalScript - Change Screen Orientation to Portrait"
local Players = game:GetService("Players")

local player = Players.LocalPlayer
local playerGui = player.PlayerGui

task.wait(5)

playerGui.ScreenOrientation = Enum.ScreenOrientation.Portrait
```

Finally, you can detect changes to screen orientation during gameplay by listening to value changes on the [PlayerGui.CurrentScreenOrientation](../reference/engine/classes/PlayerGui.md) property.

```lua title="LocalScript - Detect Screen Orientation Changes"
local Players = game:GetService("Players")

local player = Players.LocalPlayer
local playerGui = player.PlayerGui

local function onOrientationChange()
	print("Orientation changed to", playerGui.ScreenOrientation)
end

playerGui:GetPropertyChangedSignal("ScreenOrientation"):Connect(onOrientationChange)
```

## Haptic feedback

Most mobile devices have motors built in to provide haptic feedback. Adding rumbles and vibrations can greatly enhance a player's experience and provide subtle feedback beyond visuals or audio.

Roblox supports haptics for haptic-capable devices including most iPhone, Pixel, and Samsung Galaxy devices. Haptic feedback is managed through [HapticEffect](../reference/engine/classes/HapticEffect.md) instances which can be set to a specific [Type](../reference/engine/classes/HapticEffect.md) such as [GameplayCollision](../reference/engine/enums/HapticEffectType.md) or [UIClick](../reference/engine/enums/HapticEffectType.md).

Once a [HapticEffect](../reference/engine/classes/HapticEffect.md) is in place, you can initiate it through the [Play()](../reference/engine/classes/HapticEffect.md) method, for instance:

```lua
local Workspace = game:GetService("Workspace")

local effect = Instance.new("HapticEffect")
effect.Type = Enum.HapticEffectType.GameplayExplosion
effect.Parent = Workspace

-- Play the haptic effect
effect:Play()
```

Related: [Subject index](../../Indexes/input.md) · [Reference home](../../INDEX.md)
