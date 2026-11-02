---
title: Input Action System — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: input/input-action-system.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/input/input-action-system.md
license: CC-BY-4.0 prose; MIT code samples
---

# Input Action System

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/input/input-action-system.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

import BetaAlert from '../includes/beta-features/beta-alert.md'
import DefaultBindings from '../includes/default-bindings.md'

The cross-platform **Input Action System** lets you connect [actions](#input-actions) and arrange [bindings](#input-bindings) across various hardware inputs at edit time. Combined with [contexts](#input-contexts), you can easily configure and edit a modular input system that works on any device in any phase of play. Use cases include:

- A first-person shooter system with actions dynamically swapping in and out depending on if the player is in battle mode or spectator mode.
- A comprehensive driving system equipped with acceleration/deceleration, car boosters, and refuel stations.
- Hotkeys for an abilities system in a fighting game to swap out moves seamlessly without players missing a punch.









## Input contexts

An [InputContext](../reference/engine/classes/InputContext.md) is a collection of actions which holds related [input actions](#input-actions), for example `PlayContext` for in‑game character controls and `NavContext` for controls to navigate around UI menus. You can [enable/disable contexts](#context-changes) (and their corresponding actions) through their [Enabled](../reference/engine/classes/InputContext.md) property, such as to enable the `NavContext` when an inventory menu is open and then change to the `PlayContext` when the player closes the menu and returns to primary gameplay.

Even if a game may not use multiple input contexts initially, it's recommended to create a primary context at the top level of any input system, for example the `PlayContext` instance for input that occurs during gameplay.

1. <Chip label="RECOMMENDED" size="small" variant="outlined" color="success" /> Create a [Folder](../reference/engine/classes/Folder.md) named `Inputs` inside [ReplicatedStorage](../reference/engine/classes/ReplicatedStorage.md) to hold various input contexts.

   [Upstream media: New Folder inside ReplicatedStorage, renamed to Inputs](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/ReplicatedStorage-Folder-Inputs.png)

2. Insert a new [InputContext](../reference/engine/classes/InputContext.md) into the folder and rename it to `PlayContext`.

   [Upstream media: New InputContext instance inside ReplicatedStorage, renamed to PlayContext](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/ReplicatedStorage-InputContext.png)

3. <Chip label="OPTIONAL" size="small" variant="outlined" color="primaryBrand" /> In the [Properties](../studio/properties.md) window, set [Priority](../reference/engine/classes/InputContext.md) to `2000` and enable [Sink](../reference/engine/classes/InputContext.md). A context with [Sink](../reference/engine/classes/InputContext.md) enabled consumes input events for its bound [KeyCodes](../reference/engine/enums/KeyCode.md) at its priority level, blocking those inputs from reaching lower-priority contexts. This is practical for use cases like an inventory screen that should suppress specific gameplay inputs while open. In this example, `PlayContext` is given a high enough [Priority](../reference/engine/classes/InputContext.md) to sink its bound inputs before the default [PlayerScripts](../reference/engine/classes/PlayerScripts.md) contexts process them.

   [Upstream media: InputContext with Priority set to 2000 and Sink enabled](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/InputContext-Priority-Sink.png)

## Input actions

An [InputAction](../reference/engine/classes/InputAction.md) defines a gameplay action mechanic such as "Jump," "Sprint," or "Shoot." These actions are then mapped to hardware inputs using [input bindings](#input-bindings).

An [InputAction](../reference/engine/classes/InputAction.md) can be of several variations depending on its [Type](../reference/engine/classes/InputAction.md) property ([InputActionType](https://create.roblox.com/docs/reference/engine/enums/InputActionType.md%29). The default is [Bool](../reference/engine/enums/InputActionType.md), designed to receive `true`/`false` values from press/release of inputs such as [ButtonA](../reference/engine/enums/KeyCode.md), [E](../reference/engine/enums/KeyCode.md), or [MouseLeftButton](../reference/engine/enums/KeyCode.md).



[InputAction](../reference/engine/classes/InputAction.md) also exposes a read-only [PreferredBinding](../reference/engine/classes/InputAction.md) property that returns the child [InputBinding](../reference/engine/classes/InputBinding.md) best matching the player's current input device (keyboard/mouse, gamepad, or touch). It updates dynamically as the player's device configuration changes and is the basis for [displaying bindings](#displaying-bindings) to players.



<table>
	<thead>
		<tr>
			<th>Input&nbsp;Action&nbsp;Type</th>
			<th>Example Usage</th>
		</tr>
	</thead>
	<tbody>
		<tr>
			<td>[Bool](../reference/engine/enums/InputActionType.md)</td>
			<td>Triggered actions such as jump, shoot, sprint, etc. with support for pressed/released thresholds on analog inputs.</td>
		</tr>
		<tr>
			<td>[Direction1D](../reference/engine/enums/InputActionType.md)</td>
			<td>Variable zero-to-full actions such as a car's accelerator pedal or a view scope's zoom level.</td>
		</tr>
		<tr>
			<td>[Direction2D](../reference/engine/enums/InputActionType.md)</td>
			<td>2D directional movement such as camera rotation, or the standard Roblox character movement.</td>
		</tr>
		<tr>
			<td>[Direction3D](../reference/engine/enums/InputActionType.md)</td>
			<td>3D directional movement like an airborne vehicle that can levitate up/down, accelerate/decelerate, and drift left/right.</td>
		</tr>
		<tr>
			<td>[ViewportPosition](../reference/engine/enums/InputActionType.md)</td>
			<td>2D viewport coordinates like mouse input, such as for custom cursors or raycasting to select world objects.</td>
		</tr>
	</tbody>
</table>





### Character Sprint


To test an [InputAction](../reference/engine/classes/InputAction.md) for simple character sprinting:

1. <Chip label="RECOMMENDED" size="small" variant="outlined" color="success" /> Select the top-level [Workspace](../reference/engine/classes/Workspace.md) object in the [Explorer](../studio/explorer.md) and then, in the [Properties](../studio/properties.md) window, set the [PlayerScriptsUseInputActionSystem](../reference/engine/classes/Workspace.md) property to [Enabled](../reference/engine/enums/RolloutState.md).

2. Create a new [InputAction](../reference/engine/classes/InputAction.md) inside the `PlayContext` context within [ReplicatedStorage](../reference/engine/classes/ReplicatedStorage.md). Rename it to `CharacterSprint` to indicate its dedicated action.

   [Upstream media: New InputAction instance inside an InputContext, renamed to CharacterSprint](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/ReplicatedStorage-InputContext-SprintAction.png)

3. In the [Properties](../studio/properties.md) window, notice that the action's [Type](../reference/engine/classes/InputAction.md) is [Bool](../reference/engine/enums/InputActionType.md) (default). This is a logical type for simple character sprinting as a boolean `true`/`false` action (character is either sprinting or not sprinting).

   [Upstream media: Type property of an InputAction set to Bool](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/SprintAction-Type-Bool.png)





### Camera Rotation


To test an [InputAction](../reference/engine/classes/InputAction.md) for camera rotation:

1. Create a new [InputAction](../reference/engine/classes/InputAction.md) inside the `PlayContext` context within [ReplicatedStorage](../reference/engine/classes/ReplicatedStorage.md). Rename it to `CameraRotate` to indicate its dedicated action.

   [Upstream media: New InputAction instance inside an InputContext, renamed to CameraRotate](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/ReplicatedStorage-InputContext-CameraAction.png)

2. In the [Properties](../studio/properties.md) window, set the action's [Type](../reference/engine/classes/InputAction.md) to [Direction2D](../reference/engine/enums/InputActionType.md). This reflects that camera rotation is a continuous 2D analog input rather than a discrete press/release.

   [Upstream media: Type property of an InputAction set to Direction2D](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/CameraAction-Type-Direction2D.png)






## Input bindings

An [InputBinding](../reference/engine/classes/InputBinding.md) defines which hardware binding should trigger the parent [InputAction](../reference/engine/classes/InputAction.md), for example a key press, gamepad button, or tap on a touch‑enabled device. For [cross‑platform](../projects/cross-platform.md) compatibility, each [InputAction](../reference/engine/classes/InputAction.md) should have an [InputBinding](../reference/engine/classes/InputBinding.md) for **gamepad**, **keyboard/mouse**, and **touch** as illustrated here.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/ReplicatedStorage-InputContext-InputBinding-All.png)

<BaseAccordion>


Default Bindings




<DefaultBindings components={props.components} />


</BaseAccordion>


The [Type](../reference/engine/classes/InputAction.md) assigned to the parent [InputAction](../reference/engine/classes/InputAction.md) directly affects which general input types (key/button/tap, analog trigger, thumbstick, etc.) are valid for child [InputBinding](../reference/engine/classes/InputBinding.md) instances. In turn, values sent to the parent action's connected events depend on a binding's chosen input type. See [input events](#input-events) for details on the correlation between action types, bindings, and return values.





### Character Sprint


To hook up bindings for simple character sprinting:

1. Insert a new [InputBinding](../reference/engine/classes/InputBinding.md) into the `CharacterSprint` action and rename it to `KeyboardBinding`. Then set the binding's [KeyCode](../reference/engine/classes/InputBinding.md) property to [LeftShift](../reference/engine/enums/KeyCode.md).

	 

	 

     [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/ReplicatedStorage-InputContext-SprintAction-InputBinding-KeyboardBinding.png)
	 

	 

     [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/InputBinding-KeyCode-LeftShift.png)
	 

	 


2. Insert a second [InputBinding](../reference/engine/classes/InputBinding.md) into the `CharacterSprint` action and rename it to `GamepadBinding`. Then set the binding's [KeyCode](../reference/engine/classes/InputBinding.md) property to [ButtonY](../reference/engine/enums/KeyCode.md).

	 

	 

     [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/ReplicatedStorage-InputContext-SprintAction-InputBinding-GamepadBinding.png)
	 

	 

     [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/InputBinding-KeyCode-ButtonY.png)
	 

	 


3. Inside a [ScreenGui](../reference/engine/classes/ScreenGui.md) container inside [StarterGui](../reference/engine/classes/StarterGui.md), create an [on-screen button](../ui/buttons.md), rename it to `SprintButton`, and [position/resize](../ui/position-and-size.md) it as desired.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/StarterGui-ScreenGui-SprintButton.png)

	 [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/button-text-input/Sprint-Button.png)

4. Insert a third [InputBinding](../reference/engine/classes/InputBinding.md) into the `CharacterSprint` action and rename it to `TouchBinding`. Then, in the [Properties](../studio/properties.md) window, link the binding's [UIButton](../reference/engine/classes/InputBinding.md) property to the `SprintButton` button you created previously inside [StarterGui](../reference/engine/classes/StarterGui.md).

	 

	 

     [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/ReplicatedStorage-InputContext-SprintAction-InputBinding-TouchBinding.png)
	 

	 

     [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/InputBinding-UIButton-SprintButton.png)
	 

	 






### Camera Rotation


To hook up bindings for camera rotation:

1. Insert a new [InputBinding](../reference/engine/classes/InputBinding.md) into the `CameraRotate` action and rename it to `KeyboardBinding`. Leave [KeyCode](../reference/engine/classes/InputBinding.md) empty and instead set the four composite directional properties&nbsp;— [Left](../reference/engine/classes/InputBinding.md), [Right](../reference/engine/classes/InputBinding.md), [Up](../reference/engine/classes/InputBinding.md), and [Down](../reference/engine/classes/InputBinding.md)&nbsp;— to [Left](../reference/engine/enums/KeyCode.md), [Right](../reference/engine/enums/KeyCode.md), [Up](../reference/engine/enums/KeyCode.md), and [Down](../reference/engine/enums/KeyCode.md) respectively.

	 

	 

     [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/ReplicatedStorage-InputContext-CameraAction-InputBinding-KeyboardBinding.png)
	 

	 

     [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/InputBinding-Directions-ArrowKeys.png)
	 

	 


2. Insert a second [InputBinding](../reference/engine/classes/InputBinding.md) and rename it to `GamepadBinding`. Then set the binding's [KeyCode](../reference/engine/classes/InputBinding.md) property to [Thumbstick2](../reference/engine/enums/KeyCode.md) (right thumbstick).

	 

	 

     [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/ReplicatedStorage-InputContext-CameraAction-InputBinding-GamepadBinding.png)
	 

	 

     [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/InputBinding-KeyCode-Thumbstick2.png)
	 

	 


3. Insert a third [InputBinding](../reference/engine/classes/InputBinding.md) and rename it to `MouseBinding`. Set the binding's [KeyCode](../reference/engine/classes/InputBinding.md) property to [MouseDelta](../reference/engine/enums/KeyCode.md) and its [Scale](../reference/engine/classes/InputBinding.md) to `0.01`. [MouseDelta](../reference/engine/enums/KeyCode.md) reports values in pixels, so the scale converts them to a reasonable rotation range.

	 

	 

     [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/ReplicatedStorage-InputContext-CameraAction-InputBinding-MouseBinding.png)
	 

	 

     [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/InputBinding-KeyCode-MouseDelta.png)
	 

	 


4. Insert a fourth [InputBinding](../reference/engine/classes/InputBinding.md) and rename it to `TouchBinding`. Set the binding's [KeyCode](../reference/engine/classes/InputBinding.md) property to [TouchDelta](../reference/engine/enums/KeyCode.md) and its [Scale](../reference/engine/classes/InputBinding.md) to `0.01`. Like [MouseDelta](../reference/engine/enums/KeyCode.md), [TouchDelta](../reference/engine/enums/KeyCode.md) reports values in pixels.

	 

	 

     [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/ReplicatedStorage-InputContext-CameraAction-InputBinding-TouchBinding.png)
	 

	 

     [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/InputBinding-KeyCode-TouchDelta.png)
	 

	 







## Input events

The [InputAction](../reference/engine/classes/InputAction.md) instance has three built-in **events** to handle player input coming from [InputBindings](../reference/engine/classes/InputBinding.md).

- [Pressed](../reference/engine/classes/InputAction.md) — This event fires only when the input action's [Type](../reference/engine/classes/InputAction.md) is set to [Bool](../reference/engine/enums/InputActionType.md), and only when the state transitions from `false` to `true`.
- [Released](../reference/engine/classes/InputAction.md) — This event fires only when the input action's [Type](../reference/engine/classes/InputAction.md) is set to [Bool](../reference/engine/enums/InputActionType.md), and only when the state transitions from `true` to `false`.
- [StateChanged](../reference/engine/classes/InputAction.md) — This event fires for all input action types whenever the state changes, except if the state attempts to transition to the same state.

Depending on the input action's [Type](../reference/engine/classes/InputAction.md) ([Bool](../reference/engine/enums/InputActionType.md), [Direction1D](../reference/engine/enums/InputActionType.md), [Direction2D](../reference/engine/enums/InputActionType.md), [Direction3D](../reference/engine/enums/InputActionType.md), or [ViewportPosition](https://create.roblox.com/docs/reference/engine/enums/InputActionType.md%29) and the general input type coming from a child [InputBinding](../reference/engine/classes/InputBinding.md) (key/button/tap, analog trigger, thumbstick, etc.), different values are returned to the [Pressed](../reference/engine/classes/InputAction.md), [Released](../reference/engine/classes/InputAction.md), and [StateChanged](../reference/engine/classes/InputAction.md) event handlers. Examine the following tables to better understand the correlation.





### Bool


The [Bool](../reference/engine/enums/InputActionType.md) type is best for triggered actions such as jump, shoot, sprint, etc. with support for pressed/released thresholds on analog inputs.

<table>
<thead>
	<tr>
		<th>Valid Input Types on [InputBindings](../reference/engine/classes/InputBinding.md)</th>
		<th>Returned to the [InputAction](../reference/engine/classes/InputAction.md) Event(s)</th>
	</tr>
</thead>
<tbody>
<tr>
<td width="40%">Boolean inputs from keyboard keys or basic mouse/gamepad buttons through the binding's [KeyCode](../reference/engine/classes/InputBinding.md) property, or a [GuiButton](../reference/engine/classes/GuiButton.md) press/release through the binding's [UIButton](../reference/engine/classes/InputBinding.md) property.</td>
<td><ul style={{marginBottom: -16}}><li>[Pressed](../reference/engine/classes/InputAction.md) event:<ul><li>`true` when pressed</li></ul></li><li>[Released](../reference/engine/classes/InputAction.md) event:<ul><li>`true` when released</li></ul></li><li>[StateChanged](../reference/engine/classes/InputAction.md) event:<ul><li>`true` (pressed) or `false` (released)</li></ul></li></ul></td>
</tr>
<tr>
<td>Variable input amounts from analog inputs like gamepad triggers ([ButtonL2](https://create.roblox.com/docs/reference/engine/enums/KeyCode.md%29/%5BButtonR2%5D%28../reference/engine/enums/KeyCode.md%29) through the binding's [KeyCode](../reference/engine/classes/InputBinding.md) property.</td>
<td><ul style={{marginBottom: -16}}><li>[Pressed](../reference/engine/classes/InputAction.md) event:<ul><li>`true` when trigger press is `>=` [PressedThreshold](https://create.roblox.com/docs/reference/engine/classes/InputBinding.md%29%3C/li%3E%3C/ul%3E%3C/li%3E%3Cli%3E%5BReleased%5D%28../reference/engine/classes/InputAction) event:<ul><li>`true` when trigger press is `<=` [ReleasedThreshold](https://create.roblox.com/docs/reference/engine/classes/InputBinding.md%29%3C/li%3E%3C/ul%3E%3C/li%3E%3Cli%3E%5BStateChanged%5D%28../reference/engine/classes/InputAction) event:<ul><li style={{marginBottom: -16}}>`true` when trigger press is `>=` [PressedThreshold](../reference/engine/classes/InputBinding.md)</li><li>`false` when trigger press is `<=` [ReleasedThreshold](../reference/engine/classes/InputBinding.md)</li></ul></li></ul></td>
</tr>
</tbody>
</table>





### Direction1D


The [Direction1D](../reference/engine/enums/InputActionType.md) type is best for variable zero‑to‑full actions such as a car's accelerator pedal or a view scope's zoom level.

<table>
<thead>
	<tr>
		<th>Valid Input Types on [InputBindings](../reference/engine/classes/InputBinding.md)</th>
		<th>Returned to the [InputAction](../reference/engine/classes/InputAction.md) Event(s)</th>
	</tr>
</thead>
<tbody>
<tr>
<td width="40%">Variable input amounts from analog inputs like gamepad triggers ([ButtonL2](https://create.roblox.com/docs/reference/engine/enums/KeyCode.md%29/%5BButtonR2%5D%28../reference/engine/enums/KeyCode.md%29) through the binding's [KeyCode](../reference/engine/classes/InputBinding.md), [Up](../reference/engine/classes/InputBinding.md), and [Down](../reference/engine/classes/InputBinding.md) properties.</td>
<td><ul style={{marginBottom: -16}}><li>[StateChanged](../reference/engine/classes/InputAction.md) event:<ul><li style={{marginBottom: -16}}>`0` to `1` (fully released to fully pressed) through the [KeyCode](../reference/engine/classes/InputBinding.md) or [Up](../reference/engine/classes/InputBinding.md) properties</li><li>`0` to `-1` (fully released to fully pressed) through the [Down](../reference/engine/classes/InputBinding.md) property</li></ul></li></ul></td>
</tr>
<tr>
<td>Boolean inputs from keyboard keys or basic mouse/gamepad buttons through the binding's [KeyCode](../reference/engine/classes/InputBinding.md), [Up](../reference/engine/classes/InputBinding.md), and [Down](../reference/engine/classes/InputBinding.md) properties.</td>
<td><ul style={{marginBottom: -16}}><li>[StateChanged](../reference/engine/classes/InputAction.md) event:<ul><li style={{marginBottom: -16}}>`1` (pressed) or `0` (released) through the [KeyCode](../reference/engine/classes/InputBinding.md) or [Up](../reference/engine/classes/InputBinding.md) properties</li><li>`-1` (pressed) or `0` (released) through the [Down](../reference/engine/classes/InputBinding.md) property</li></ul></li></ul></td>
</tr>
</tbody>
</table>





### Direction2D


The [Direction2D](../reference/engine/enums/InputActionType.md) type is best for 2D directional movement such as camera rotation, or the standard Roblox character movement.

<table>
<thead>
	<tr>
		<th>Valid Input Types on [InputBindings](../reference/engine/classes/InputBinding.md)</th>
		<th>Returned to the [InputAction](../reference/engine/classes/InputAction.md) Event(s)</th>
	</tr>
</thead>
<tbody>
<tr>
<td width="40%">Variable input amounts from 2D analog inputs like gamepad thumbsticks ([Thumbstick1](https://create.roblox.com/docs/reference/engine/enums/KeyCode.md%29/%5BThumbstick2%5D%28../reference/engine/enums/KeyCode.md%29) through the binding's [KeyCode](../reference/engine/classes/InputBinding.md) property.</td>
<td><ul style={{marginBottom: -16}}><li>[StateChanged](../reference/engine/classes/InputAction.md) event:<ul><li>[Vector2](../reference/engine/datatypes/Vector2.md) between 
`(-1, -1)`
 and 
`(1, 1)`
</li></ul></li></ul></td>
</tr>
<tr>
<td>Variable input amounts from analog inputs like gamepad triggers ([ButtonL2](https://create.roblox.com/docs/reference/engine/enums/KeyCode.md%29/%5BButtonR2%5D%28../reference/engine/enums/KeyCode.md%29) through the binding's [Up](../reference/engine/classes/InputBinding.md), [Down](../reference/engine/classes/InputBinding.md), [Left](../reference/engine/classes/InputBinding.md), and [Right](../reference/engine/classes/InputBinding.md) properties.</td>
<td><ul style={{marginBottom: -16}}><li>[StateChanged](../reference/engine/classes/InputAction.md) event:<ul><li style={{marginBottom: -16}}>[Vector2](../reference/engine/datatypes/Vector2.md) with [Y](../reference/engine/datatypes/Vector2.md) component between `0` and `1` (fully released to fully pressed) through the [Up](../reference/engine/classes/InputBinding.md) property</li><li style={{marginBottom: -16}}>[Vector2](../reference/engine/datatypes/Vector2.md) with [Y](../reference/engine/datatypes/Vector2.md) component between `0` and `-1` (fully released to fully pressed) through the [Down](../reference/engine/classes/InputBinding.md) property</li><li style={{marginBottom: -16}}>[Vector2](../reference/engine/datatypes/Vector2.md) with [X](../reference/engine/datatypes/Vector2.md) component between `0` and `-1` (fully released to fully pressed) through the [Left](../reference/engine/classes/InputBinding.md) property</li><li>[Vector2](../reference/engine/datatypes/Vector2.md) with [X](../reference/engine/datatypes/Vector2.md) component between `0` and `1` (fully released to fully pressed) through the [Right](../reference/engine/classes/InputBinding.md) property</li></ul></li></ul></td>
</tr>
<tr>
<td>Boolean inputs from keyboard keys or basic mouse/gamepad buttons through the binding's [Up](../reference/engine/classes/InputBinding.md), [Down](../reference/engine/classes/InputBinding.md), [Left](../reference/engine/classes/InputBinding.md), and [Right](../reference/engine/classes/InputBinding.md) properties.</td>
<td><ul style={{marginBottom: -16}}><li>[StateChanged](../reference/engine/classes/InputAction.md) event:<ul><li style={{marginBottom: -16}}>[Vector2](../reference/engine/datatypes/Vector2.md) of 
`(0, 1)`
 (pressed) or

`(0, 0)`
 (released) through the [Up](../reference/engine/classes/InputBinding.md) property</li><li style={{marginBottom: -16}}>[Vector2](../reference/engine/datatypes/Vector2.md) of 
`(0, -1)`
 (pressed) or

`(0, 0)`
 (released) through the [Down](../reference/engine/classes/InputBinding.md) property</li><li style={{marginBottom: -16}}>[Vector2](../reference/engine/datatypes/Vector2.md) of 
`(-1, 0)`
 (pressed) or

`(0, 0)`
 (released) through the [Left](../reference/engine/classes/InputBinding.md) property</li><li>[Vector2](../reference/engine/datatypes/Vector2.md) of 
`(1, 0)`
 (pressed) or

`(0, 0)`
 (released) through the [Right](../reference/engine/classes/InputBinding.md) property</li></ul></li></ul></td>
</tr>
</tbody>
</table>





### Direction3D


The [Direction3D](../reference/engine/enums/InputActionType.md) type is best for 3D directional movement like an airborne vehicle that can levitate up/down, accelerate/decelerate, and drift left/right.

<table>
<thead>
	<tr>
		<th>Valid Input Types on [InputBindings](../reference/engine/classes/InputBinding.md)</th>
		<th>Returned to the [InputAction](../reference/engine/classes/InputAction.md) Event(s)</th>
	</tr>
</thead>
<tbody>
<tr>
<td width="40%">Variable input amounts from analog inputs like gamepad triggers ([ButtonL2](https://create.roblox.com/docs/reference/engine/enums/KeyCode.md%29/%5BButtonR2%5D%28../reference/engine/enums/KeyCode.md%29) through the binding's [Up](../reference/engine/classes/InputBinding.md), [Down](../reference/engine/classes/InputBinding.md), [Left](../reference/engine/classes/InputBinding.md), [Right](../reference/engine/classes/InputBinding.md), [Forward](../reference/engine/classes/InputBinding.md), and [Backward](../reference/engine/classes/InputBinding.md) properties.</td>
<td><ul style={{marginBottom: -16}}><li>[StateChanged](../reference/engine/classes/InputAction.md) event:<ul><li style={{marginBottom: -16}}>[Vector3](../reference/engine/datatypes/Vector3.md) with [Y](../reference/engine/datatypes/Vector3.md) component between `0` and `1` (fully released to fully pressed) through the [Up](../reference/engine/classes/InputBinding.md) property</li><li style={{marginBottom: -16}}>[Vector3](../reference/engine/datatypes/Vector3.md) with [Y](../reference/engine/datatypes/Vector3.md) component between `0` and `-1` (fully released to fully pressed) through the [Down](../reference/engine/classes/InputBinding.md) property</li><li style={{marginBottom: -16}}>[Vector3](../reference/engine/datatypes/Vector3.md) with [X](../reference/engine/datatypes/Vector3.md) component between `0` and `-1` (fully released to fully pressed) through the [Left](../reference/engine/classes/InputBinding.md) property</li><li style={{marginBottom: -16}}>[Vector3](../reference/engine/datatypes/Vector3.md) with [X](../reference/engine/datatypes/Vector3.md) component between `0` and `1` (fully released to fully pressed) through the [Right](../reference/engine/classes/InputBinding.md) property</li><li style={{marginBottom: -16}}>[Vector3](../reference/engine/datatypes/Vector3.md) with [Z](../reference/engine/datatypes/Vector3.md) component between `0` and `-1` (fully released to fully pressed) through the [Forward](../reference/engine/classes/InputBinding.md) property</li><li>[Vector3](../reference/engine/datatypes/Vector3.md) with [Z](../reference/engine/datatypes/Vector3.md) component between `0` and `1` (fully released to fully pressed) through the [Backward](../reference/engine/classes/InputBinding.md) property</li></ul></li></ul></td>
</tr>
<tr>
<td>Boolean inputs from keyboard keys or basic mouse/gamepad buttons through the binding's [Up](../reference/engine/classes/InputBinding.md), [Down](../reference/engine/classes/InputBinding.md), [Left](../reference/engine/classes/InputBinding.md), [Right](../reference/engine/classes/InputBinding.md), [Forward](../reference/engine/classes/InputBinding.md), and [Backward](../reference/engine/classes/InputBinding.md) properties.</td>
<td><ul style={{marginBottom: -16}}><li>[StateChanged](../reference/engine/classes/InputAction.md) event:<ul><li style={{marginBottom: -16}}>[Vector3](../reference/engine/datatypes/Vector3.md) of 
`(0, 1, 0)`
 (pressed) or 
`(0, 0, 0)`
 (released) through the [Up](../reference/engine/classes/InputBinding.md) property</li><li style={{marginBottom: -16}}>[Vector3](../reference/engine/datatypes/Vector3.md) of 
`(0, -1, 0)`
 (pressed) or 
`(0, 0, 0)`
 (released) through the [Down](../reference/engine/classes/InputBinding.md) property</li><li style={{marginBottom: -16}}>[Vector3](../reference/engine/datatypes/Vector3.md) of 
`(-1, 0, 0)`
 (pressed) or 
`(0, 0, 0)`
 (released) through the [Left](../reference/engine/classes/InputBinding.md) property</li><li style={{marginBottom: -16}}>[Vector3](../reference/engine/datatypes/Vector3.md) of 
`(1, 0, 0)`
 (pressed) or 
`(0, 0, 0)`
 (released) through the [Right](../reference/engine/classes/InputBinding.md) property</li><li style={{marginBottom: -16}}>[Vector3](../reference/engine/datatypes/Vector3.md) of 
`(0, 0, -1)`
 (pressed) or 
`(0, 0, 0)`
 (released) through the [Forward](../reference/engine/classes/InputBinding.md) property</li><li>[Vector3](../reference/engine/datatypes/Vector3.md) of 
`(0, 0, 1)`
 (pressed) or 
`(0, 0, 0)`
 (released) through the [Backward](../reference/engine/classes/InputBinding.md) property</li></ul></li></ul></td>
</tr>
</tbody>
</table>





### ViewportPosition


The [ViewportPosition](../reference/engine/enums/InputActionType.md) type is best for absolute 2D viewport coordinates of an input such as a mouse pointer or touch, which can be used for features like custom cursors or selecting objects.

<table>
<thead>
	<tr>
		<th>Valid Input Types on [InputBindings](../reference/engine/classes/InputBinding.md)</th>
		<th>Returned to the [InputAction](../reference/engine/classes/InputAction.md) Event(s)</th>
	</tr>
</thead>
<tbody>
<tr>
<td width="40%">Variable input amounts from positional inputs such as a mouse pointer ([MousePosition](https://create.roblox.com/docs/reference/engine/enums/KeyCode.md%29) or touch ([Touch](https://create.roblox.com/docs/reference/engine/enums/KeyCode.md%29).</td>
<td><ul style={{marginBottom: -16}}><li>[StateChanged](../reference/engine/classes/InputAction.md) event:<ul><li>[Vector2](../reference/engine/datatypes/Vector2.md) between 
`(0, 0)`
 and the maximum absolute 
`(X, Y)`
 pixel size in the viewport.</li></ul></li></ul></td>
</tr>
</tbody>
</table>










### Character Sprint


To connect events for simple character sprinting:

1. Insert a new [Script](../reference/engine/classes/Script.md) into the `CharacterSprint` tree, alongside the various input bindings. Then set its [RunContext](../reference/engine/classes/BaseScript.md) to [Client](../reference/engine/enums/RunContext.md) and rename it to `OnActivate`.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/ReplicatedStorage-InputContext-SprintAction-Script.png)

2. Paste the following code into the `OnActivate` script. Note the [Pressed](../reference/engine/classes/InputAction.md) event connection on lines `13`‑`15` which doubles the character's walk speed when a sprint input binding is pressed, and the corresponding [Released](../reference/engine/classes/InputAction.md) event connection on lines `16`‑`18` which resets the walk speed to default when a sprint input binding is released.

		```lua title="OnActivate (Client Script)"
		local Players = game:GetService("Players")

		local player = Players.LocalPlayer
		local character = player.Character
		if not character or character.Parent == nil then
			character = player.CharacterAdded:Wait()
		end
		local humanoid = character:WaitForChild("Humanoid")
		local defaultWalkSpeed = humanoid.WalkSpeed

		local inputAction = script.Parent

		inputAction.Pressed:Connect(function()
			humanoid.WalkSpeed = defaultWalkSpeed * 2
		end)
		inputAction.Released:Connect(function()
			humanoid.WalkSpeed = defaultWalkSpeed
		end)
		```

3. Playtest your game and test the character sprint action with the [bindings](#input-bindings) you chose previously: [LeftShift](../reference/engine/enums/KeyCode.md) for keyboard, [ButtonY](../reference/engine/enums/KeyCode.md) for gamepad, and the on‑screen `SprintButton` for touch‑enabled devices. Remember that you can use the [Controller Emulator](../studio/testing-modes.md#controller-emulation) to test gamepad inputs directly in Roblox Studio.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/button-text-input/Sprint-Demo.mp4)






### Camera Rotation


For **continuous analog inputs** like camera rotation, [StateChanged](../reference/engine/classes/InputAction.md) fires **once** when the state changes and does not signal until the next change, so a thumbstick held at a fixed angle only fires the event once. In these cases, poll [GetState()](../reference/engine/classes/InputAction.md) each frame and multiply by delta time for frame-rate-independent behavior.

1. Insert a new [Script](../reference/engine/classes/Script.md) into the `CameraRotate` tree, alongside the various input bindings. Then set its [RunContext](../reference/engine/classes/BaseScript.md) to [Client](../reference/engine/enums/RunContext.md) and rename it to `OnInput`.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/ReplicatedStorage-InputContext-CameraAction-Script.png)

2. Paste the following code into the `OnInput` script.

	```lua title="OnInput (Client Script)"
	local RunService = game:GetService("RunService")

	local CAMERA_SENSITIVITY = 1.5 -- Radians per second at action state 1

	local inputAction = script.Parent
	local camera = workspace.CurrentCamera
	camera.CameraType = Enum.CameraType.Scriptable

	RunService:BindToRenderStep("CameraRotation", Enum.RenderPriority.Camera.Value, function(dt)
		local state = inputAction:GetState()
		if state.Magnitude > 0 then
			camera.CFrame = camera.CFrame
				* CFrame.Angles(0, -state.X * CAMERA_SENSITIVITY * dt, 0)
				* CFrame.Angles(-state.Y * CAMERA_SENSITIVITY * dt, 0, 0)
		end
	end)
	```






## Context changes

Once you have an [input context](#input-contexts) such as `PlayContext`, you can enable/disable it during gameplay through scripting, change its [Priority](../reference/engine/classes/InputContext.md) to determine which actions take precedence over others, and [Sink](../reference/engine/classes/InputContext.md) inputs from being processed within contexts of lower priority.

1. To make it easier to switch contexts from other scripts, insert a new [BindableEvent](../reference/engine/classes/BindableEvent.md) into your inputs folder within [ReplicatedStorage](../reference/engine/classes/ReplicatedStorage.md) and rename it to `ContextEvent`.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/ReplicatedStorage-BindableEvent-ContextEvent.png)

2. Create a new [Script](../reference/engine/classes/Script.md) at the same level, set its [RunContext](../reference/engine/classes/BaseScript.md) to [Client](../reference/engine/enums/RunContext.md), and rename it to `UpdateContext`.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/ReplicatedStorage-Script-UpdateContext.png)

3. Inside the `UpdateContext` script, paste the following code:

		```lua title="UpdateContext (Client Script)"
		local ReplicatedStorage = game:GetService("ReplicatedStorage")

		local inputsFolder = ReplicatedStorage:WaitForChild("Inputs")
		local contextEvent = inputsFolder:WaitForChild("ContextEvent")

		-- Connect bindable event
		contextEvent.Event:Connect(function(targetContext, enabled)
			local context = inputsFolder:FindFirstChild(targetContext)
			if context then
				context.Enabled = enabled
				print(context.Name .. ": " .. tostring(context.Enabled))
			else
				warn("InputContext not found!")
			end
		end)
		```

4. With the `UpdateContext` script in place, you can now update a named [InputContext](../reference/engine/classes/InputContext.md) by firing the bindable event, for example from a [LocalScript](../reference/engine/classes/LocalScript.md) that powers a [GuiButton](../reference/engine/classes/GuiButton.md) inside a [ScreenGui](../reference/engine/classes/ScreenGui.md) container.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/StarterGui-ScreenGui-TextButton.png)

		```lua title="Button Script"
		local ReplicatedStorage = game:GetService("ReplicatedStorage")

		local inputsFolder = ReplicatedStorage:WaitForChild("Inputs")
		local contextEvent = inputsFolder:WaitForChild("ContextEvent")

		local button = script.Parent
		button.Activated:Connect(function()
			-- Fire bindable event with target input context and enabled state
			contextEvent:Fire("PlayContext", true)
		end)
		```

## Displaying bindings

Once you've set up [actions](#input-actions) and [bindings](#input-bindings), you'll typically need to show players, via on‑screen [assistive hints](../projects/cross-platform.md#assistive-hints), which key or button triggers each action:





### Keyboard Input


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/cross-platform/Inventory-Selection-Keyboard.jpg)




### Gamepad Input


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/cross-platform/Inventory-Selection-Gamepad.jpg)






The Input Action System provides two approaches:

- <Chip label="RECOMMENDED" size="small" variant="outlined" color="success" /> [InputActionLabel](../reference/engine/classes/InputActionLabel.md) — A no-code, drag-and-drop [GuiObject](../reference/engine/classes/GuiObject.md) that automatically displays the correct input per platform.
- <Chip label="INTERMEDIATE" size="small" variant="outlined" color="warning" /> [PreferredBinding](../reference/engine/classes/InputAction.md) — A read-only [InputAction](../reference/engine/classes/InputAction.md) property for creators who want full control over how bindings are displayed in custom UI.





### InputActionLabel


<BetaAlert betaName="InputActionLabel" leadIn="This class/object is currently in beta. Enable it through " leadOut="." components={props.components} />

[InputActionLabel](../reference/engine/classes/InputActionLabel.md) is a [GuiObject](../reference/engine/classes/GuiObject.md) that you can insert into any [ScreenGui](../reference/engine/classes/ScreenGui.md) or [SurfaceGui](../reference/engine/classes/SurfaceGui.md). Once its [InputAction](../reference/engine/classes/InputActionLabel.md) property is set to reference an existing [InputAction](../reference/engine/classes/InputAction.md) instance, it automatically resolves and displays the correct keybinding for the player's current input device&nbsp;— no scripting required. When the player switches devices (for example, picking up a gamepad after using a keyboard) or rebinds a control, the label updates instantly.

To add an [InputActionLabel](../reference/engine/classes/InputActionLabel.md):

1. Inside a [ScreenGui](../reference/engine/classes/ScreenGui.md) container inside [StarterGui](../reference/engine/classes/StarterGui.md), insert an [InputActionLabel](../reference/engine/classes/InputActionLabel.md) just like any other [GuiObject](../reference/engine/classes/GuiObject.md).
2. In the [Properties](../studio/properties.md) window, set its [InputAction](../reference/engine/classes/InputActionLabel.md) property to the [InputAction](../reference/engine/classes/InputAction.md) instance you want to display (for example, your "Sprint" action under [ReplicatedStorage](https://create.roblox.com/docs/reference/engine/classes/ReplicatedStorage.md%29) and [position/resize](../ui/position-and-size.md) it as desired.
3. When the label resolves what to show, it checks the following in order:

   1. **Custom Images** — If child [InputBindings](../reference/engine/classes/InputBinding.md) have their
   [DisplayImage](../reference/engine/classes/InputBinding.md) property set, the label
   renders those images directly.

   2. **Platform Key Images** — Lacking custom images, the label renders
   platform-provided images for child [InputBindings](../reference/engine/classes/InputBinding.md) through
   [UserInputService:GetImageForKeyCode()](../reference/engine/classes/UserInputService.md), if such images are available.
   Composite bindings with modifiers show multiple icons with `+` separators.

   3. **Custom Names** — Lacking available images, if child
   [InputBindings](../reference/engine/classes/InputBinding.md) have their
   [DisplayName](../reference/engine/classes/InputBinding.md) property set, the label renders
   that text using the label's style properties.

   4. **Platform Key Strings** — Lacking all of the above, the label renders
   platform-provided strings through
   [UserInputService:GetStringForKeyCode()](../reference/engine/classes/UserInputService.md).

   5. If no [InputAction](../reference/engine/classes/InputAction.md) is assigned or no child [InputBinding](../reference/engine/classes/InputBinding.md)
   exists, the label renders a placeholder icon.





### PreferredBinding


For customized use cases where you need full control over hint display (custom animations, conditional visibility, composited layouts), you can use [InputAction.PreferredBinding](../reference/engine/classes/InputAction.md) to query the current binding and build your own UI. [PreferredBinding](../reference/engine/classes/InputAction.md) is a read-only property that returns the child [InputBinding](../reference/engine/classes/InputBinding.md) which best matches the player's current input device.

The following two [InputBinding](../reference/engine/classes/InputBinding.md) properties provide the custom display overrides used for [PreferredBinding](../reference/engine/classes/InputAction.md). If neither is set, fall back to platform-provided values via [GetStringForKeyCode()](../reference/engine/classes/UserInputService.md) and [GetImageForKeyCode()](../reference/engine/classes/UserInputService.md).

- [DisplayName](../reference/engine/classes/InputBinding.md) — A read/write string for custom text, for example, "Sprint."
- [DisplayImage](../reference/engine/classes/InputBinding.md) — A read/write [Content](../reference/engine/datatypes/Content.md) value for a custom image.

The following examples assume a client [Script](../reference/engine/classes/Script.md) parented to the [InputAction](../reference/engine/classes/InputAction.md) and a hint UI object ([TextLabel](../reference/engine/classes/TextLabel.md) or [ImageLabel](https://create.roblox.com/docs/reference/engine/classes/ImageLabel.md%29) inside a [ScreenGui](../reference/engine/classes/ScreenGui.md) within the player's [PlayerGui](../reference/engine/classes/PlayerGui.md). Both connect to changes to [PreferredBinding](../reference/engine/classes/InputAction.md) so that the hint refreshes whenever the player switches input devices.

```lua title="Text Hint (Client Script)"
local Players = game:GetService("Players")
local UserInputService = game:GetService("UserInputService")

local inputAction = script.Parent
local player = Players.LocalPlayer
local screenGui = player:WaitForChild("PlayerGui"):WaitForChild("ScreenGui")
local label = screenGui:FindFirstChildWhichIsA("TextLabel")

local function updateHintText()
	if not label then
		warn("Label UI object not found!")
		return
	end

	local binding = inputAction.PreferredBinding
	if binding and binding.DisplayName ~= "" then
		label.Text = binding.DisplayName
	elseif binding and binding.KeyCode ~= Enum.KeyCode.None then
		label.Text = UserInputService:GetStringForKeyCode(binding.KeyCode)
	else
		label.Text = ""
	end
end

inputAction:GetPropertyChangedSignal("PreferredBinding"):Connect(updateHintText)
updateHintText()
```

```lua title="Image Hint (Client Script)"
local Players = game:GetService("Players")
local UserInputService = game:GetService("UserInputService")

local inputAction = script.Parent
local player = Players.LocalPlayer
local screenGui = player:WaitForChild("PlayerGui"):WaitForChild("ScreenGui")
local label = screenGui:FindFirstChildWhichIsA("ImageLabel")

local function updateHintImage()
	if not label then
		warn("Label UI object not found!")
		return
	end

	local binding = inputAction.PreferredBinding
	if binding and binding.DisplayImage.SourceType ~= Enum.ContentSourceType.None then
		label.ImageContent = binding.DisplayImage
	elseif binding and binding.KeyCode ~= Enum.KeyCode.None then
		local keyImage = UserInputService:GetImageForKeyCode(binding.KeyCode)
		label.ImageContent = (keyImage ~= "") and Content.fromUri(keyImage) or Content.none
	else
		label.ImageContent = Content.none
	end
end

inputAction:GetPropertyChangedSignal("PreferredBinding"):Connect(updateHintImage)
updateHintImage()
```






## Input Action Manager

<BetaAlert betaName="Input Action Manager" leadIn="This tool is currently in beta. Enable it through " leadOut="." components={props.components} />

The **Input Action Manager** tool is a unified, matrix-style interface to design, audit, and scale your input architecture.

To access it, navigate to the **Window** menu in Studio and select **Input**&nbsp;⟩ **Input&nbsp;Action&nbsp;Manager**. If your game already uses input [contexts](#input-contexts), [actions](#input-actions), or [bindings](#input-bindings), the manager will automatically scan the [DataModel](../reference/engine/classes/DataModel.md) and extract those existing instances into the editor grid. Any new input‑related instances will automatically populate into an `Inputs` folder within [ReplicatedStorage](../reference/engine/classes/ReplicatedStorage.md).

[Upstream media: Folder inside ReplicatedStorage named Inputs](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/ReplicatedStorage-Folder-Inputs.png)

To configure an input setup for **character sprint** as outlined in the sections above:

1. <Chip label="RECOMMENDED" size="small" variant="outlined" color="success" /> Select the top-level [Workspace](../reference/engine/classes/Workspace.md) object in the [Explorer](../studio/explorer.md) and then, in the [Properties](../studio/properties.md) window, set the [PlayerScriptsUseInputActionSystem](../reference/engine/classes/Workspace.md) property to [Enabled](../reference/engine/enums/RolloutState.md).

2. Inside a [ScreenGui](../reference/engine/classes/ScreenGui.md) container inside [StarterGui](../reference/engine/classes/StarterGui.md), create an [on-screen button](../ui/buttons.md), rename it to `SprintButton`, and [position/resize](../ui/position-and-size.md) it as desired.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/StarterGui-ScreenGui-SprintButton.png)

3. In the **Input Action Manager**, hover over the **Context** column header and click the **＋** button. Enter an appropriate name for the new context such as `PlayContext` and press <kbd>Enter</kbd>. An [InputContext](../reference/engine/classes/InputContext.md) of the matching name appears in [ReplicatedStorage](../reference/engine/classes/ReplicatedStorage.md).

	 

	 

     [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/input-action-manager/Add-Context.png)
	 

	 

     [Upstream media: New InputContext instance inside ReplicatedStorage named PlayContext](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/ReplicatedStorage-InputContext.png)
	 

	 


4. Hover over the new context and click the **＋** button. From the popup menu, select [Bool](../reference/engine/enums/InputActionType.md), enter `CharacterSprint` for the action's name, and press <kbd>Enter</kbd>. An [InputAction](../reference/engine/classes/InputAction.md) of the matching name appears under the context.

	 

	 

     [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/input-action-manager/Add-Action.png)
	 

	 

     [Upstream media: New InputAction instance inside an InputContext named CharacterSprint](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/ReplicatedStorage-InputContext-SprintAction.png)
	 

	 


5. In the new `CharacterSprint` row, assign bindings for each input type:

   1. **Keyboard and Mouse** — Click the arrow button and select [LeftShift](../reference/engine/enums/KeyCode.md) from the picker menu.
   2. **Touch** — Click the cell and then, in the [Explorer](../studio/explorer.md) hierarchy, click the `SprintButton` object that you previously inserted into the [ScreenGui](../reference/engine/classes/ScreenGui.md).
   3. **Gamepad** — Click the arrow button and select [ButtonY](../reference/engine/enums/KeyCode.md) from the picker menu.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/input-action-manager/Add-Bindings-Sprint.png)

   

   As you assign bindings, watch for warning/error icons in the UI. Yellow warnings (<span style={{color:'#ffc633', fontSize:'110%', background:'rgba(0,0,0,0.75)', padding:'0px 2px', borderRadius:'100%'}}><b>&#9888;</b></span>) indicate a **missing** binding for [cross‑platform](../projects/cross-platform.md) compatibility, while red warnings (<span style={{color:'#ff3300', fontSize:'110%', background:'rgba(0,0,0,0.75)', padding:'0px 2px', borderRadius:'100%'}}><b>&#9888;</b></span>) indicate a **duplicate** binding for actions within the same context.
   


6. Insert a new [Script](../reference/engine/classes/Script.md) into the `CharacterSprint` tree, alongside the various input bindings. Then set its [RunContext](../reference/engine/classes/BaseScript.md) to [Client](../reference/engine/enums/RunContext.md) and rename it to `OnActivate`.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/ReplicatedStorage-InputContext-SprintAction-Script-IAM.png)

7. Paste the following code into the `OnActivate` script. Note the [Pressed](../reference/engine/classes/InputAction.md) event connection on lines `13`‑`15` which doubles the character's walk speed when a sprint input binding is pressed, and the corresponding [Released](../reference/engine/classes/InputAction.md) event connection on lines `16`‑`18` which resets the walk speed to default when a sprint input binding is released.

		```lua title="OnActivate (Client Script)"
		local Players = game:GetService("Players")

		local player = Players.LocalPlayer
		local character = player.Character
		if not character or character.Parent == nil then
			character = player.CharacterAdded:Wait()
		end
		local humanoid = character:WaitForChild("Humanoid")
		local defaultWalkSpeed = humanoid.WalkSpeed

		local inputAction = script.Parent

		inputAction.Pressed:Connect(function()
			humanoid.WalkSpeed = defaultWalkSpeed * 2
		end)
		inputAction.Released:Connect(function()
			humanoid.WalkSpeed = defaultWalkSpeed
		end)
		```

Related: [Subject index](../../Indexes/input.md) · [Reference home](../../INDEX.md)
