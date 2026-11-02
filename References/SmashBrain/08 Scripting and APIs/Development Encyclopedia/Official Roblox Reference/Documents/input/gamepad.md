---
title: Gamepad input — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: input/gamepad.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/input/gamepad.md
license: CC-BY-4.0 prose; MIT code samples
---

# Gamepad input

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/input/gamepad.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

Roblox accepts input from gamepads such as Xbox and PlayStation controllers. To simplify [cross‑platform](../projects/cross-platform.md) inputs, including gamepads, Roblox provides the [Input Action System](input-action-system.md) to define **actions** such as "jump," "sprint," or "shoot" and set up **bindings** for multiple hardware inputs to drive those actions.

When binding gamepad inputs, see [common control schemas](#common-control-schemas) to create a consistent gamepad experience for players. After inputs are set, you can enhance the player's experience by including [haptic feedback](#haptic-feedback) on supported controllers.

As you build out support for gamepads, remember to test frequently using a connected gamepad or the [Controller&nbsp;Emulator](#controller-emulation) in Studio.

## Input type detection

In cross‑platform development, it's important that you determine and respond to the [PreferredInput](../reference/engine/classes/UserInputService.md) type a player is using, normally to ensure that [UI&nbsp;elements](../ui/index.md#ui-objects) like on-screen buttons and menus work elegantly and support interaction across devices.

For example, a console assumes that gamepads are the default input, but a player on PC or laptop may also choose to connect a bluetooth gamepad. In this case, mouse/keyboard remains a valid input for that player, but you can assume they want to switch to the connected gamepad as the **primary** input type.

See [input type detection](index.md#input-type-detection) for more information.



For alternative gamepad detection methods, see the [UserInputService.GamepadEnabled](../reference/engine/classes/UserInputService.md) property and the [GamepadConnected](https://create.roblox.com/docs/reference/engine/classes/UserInputService.md%29/%5BGamepadDisconnected%5D%28../reference/engine/classes/UserInputService) events.



## Common control schemas

When considering specific control bindings for the [Input Action System](input-action-system.md), it's best to establish consistency across different games. The following input bindings will help players immediately feel familiar and comfortable with gamepad controls.

<table>
<thead>
  <tr>
    <th>Input</th>
    <th>Common use cases</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[ButtonA](../reference/engine/enums/KeyCode.md)</td>
    <td>Accepts player prompts or GUI selections. Alternatively used for primary actions such as jumping.</td>
  </tr>
  <tr>
    <td>[ButtonB](../reference/engine/enums/KeyCode.md)</td>
    <td>Cancels player prompts or GUI selections. Alternatively used for secondary actions such as a dodge, roll, or sprint.</td>
  </tr>
  <tr>
    <td>[Thumbstick1](../reference/engine/enums/KeyCode.md)</td>
    <td>Generally associated with character movement.</td>
  </tr>
  <tr>
    <td>[Thumbstick2](../reference/engine/enums/KeyCode.md)</td>
    <td>Generally associated with camera movement.</td>
  </tr>
  <tr>
    <td>[ButtonL2](../reference/engine/enums/KeyCode.md), [ButtonR2](../reference/engine/enums/KeyCode.md)</td>
    <td>Generally used for primary actions, such as shooting. </td>
  </tr>
  <tr>
    <td>[ButtonL1](../reference/engine/enums/KeyCode.md), [ButtonR1](../reference/engine/enums/KeyCode.md), [ButtonX](../reference/engine/enums/KeyCode.md), [ButtonY](../reference/engine/enums/KeyCode.md)</td>
    <td>Secondary actions such as reloading, targeting, or accessing an inventory or minimap.</td>
  </tr>
</tbody>
</table>



  

### Xbox


    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/scripting/input/Gamepad-Inputs-Xbox.png)
  

  

### PlayStation


    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/scripting/input/Gamepad-Inputs-PS.png)
  




## Haptic feedback

Many gamepad controllers have motors built in to provide haptic feedback. Adding rumbles and vibrations can greatly enhance a player's experience and provide subtle feedback beyond visuals or audio.

Roblox supports haptics for PlayStation gamepads, Xbox gamepads, and the Quest Touch controller. Haptic feedback is managed through [HapticEffect](../reference/engine/classes/HapticEffect.md) instances which can be set to a specific [Type](../reference/engine/classes/HapticEffect.md) such as [GameplayCollision](../reference/engine/enums/HapticEffectType.md) or [UIClick](../reference/engine/enums/HapticEffectType.md).

Once a [HapticEffect](../reference/engine/classes/HapticEffect.md) is in place, you can initiate it through the [Play()](../reference/engine/classes/HapticEffect.md) method, for instance:

```lua
local Workspace = game:GetService("Workspace")

local effect = Instance.new("HapticEffect")
effect.Type = Enum.HapticEffectType.GameplayExplosion
effect.Parent = Workspace

-- Play the haptic effect
effect:Play()
```

## Controller emulation

Use [Controller Emulator](../studio/controller-emulator.md) to test gamepad input directly in Studio without a physical controller connected. It shows a picture of the emulated device and lights up its controls as input arrives, which helps confirm that your [UserInputService](../reference/engine/classes/UserInputService.md) handlers and [Input Action System](input-action-system.md) bindings react the way you expect.

Related: [Subject index](../../Indexes/input.md) · [Reference home](../../INDEX.md)
