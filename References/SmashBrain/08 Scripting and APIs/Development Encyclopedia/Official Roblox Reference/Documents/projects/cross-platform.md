---
title: Cross-platform development — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: projects/cross-platform.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/projects/cross-platform.md
license: CC-BY-4.0 prose; MIT code samples
---

# Cross-platform development

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/projects/cross-platform.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

import BetaAlert from '../includes/beta-features/beta-alert.md'

Roblox is inherently **cross‑platform**, as players can discover and join games on their phone or tablet, then later continue where they left off on their PC or console. To support an expanding suite of platforms, you should build user interfaces that seamlessly adapt to the input type (touch, gamepad, mouse/keyboard), screen size, and device orientation. This guide, the [adaptive design](../production/publishing/adaptive-design.md) guide, and the linked resources can help you design a true cross‑platform game that's compatible, accessible, and enjoyable on **all** platforms.



To explore a pre-made game that showcases the following cross‑platform design concepts, check out the [Interactivity Showcase](https://www.roblox.com/games/132115384567250/).



## Input

A carefully designed game should support all primary input types, including mouse and keyboard, touch, and gamepads.

### Cross-platform actions



Support all primary input types (mouse/keyboard, touch, and gamepads) using the [Input Action System](../input/input-action-system.md).



To simplify cross‑platform inputs, Roblox provides the [Input Action System](../input/input-action-system.md) to define **actions** such as "jump," "sprint," or "shoot" and set up **bindings** for multiple hardware inputs to drive those actions. You do not need to think about all the technical aspects of hardware inputs and when to listen for specific input triggers; you simply define which inputs perform which actions.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/cross-platform/Input-Actions-Jump.png)

### Input type detection



Ensure that UI elements respond and adapt to the player's **primary** input type as detailed in [input type detection](../input/index.md#input-type-detection). Also consider [assistive hints](#assistive-hints) to help players understand specific input changes.



In cross-platform development, it's important that you determine and respond to the primary input type a player is using, normally to ensure that [UI elements](../ui/index.md#ui-objects) like on‑screen buttons and menus work elegantly and support interaction across devices.

For example, a touch‑enabled device assumes touch is the **default** input and that touch buttons may appear for actions, but a player may choose to connect a bluetooth gamepad. In this case, touch remains a valid input, but you can assume the player wants to switch to the connected gamepad as the **primary** input type and possibly use touch as a backup input for on‑screen UI.

If you're using the [Input Action System](../input/input-action-system.md), the [PreferredBinding](../reference/engine/classes/InputAction.md) property complements primary input detection: just as [PreferredInput](../reference/engine/classes/UserInputService.md) reports the player's current primary input type, [PreferredBinding](../reference/engine/classes/InputAction.md) reports the specific [InputBinding](../reference/engine/classes/InputBinding.md) that matches the player's current device. Both update automatically as the player switches devices, so you can drive device‑aware UI without writing device‑switch logic yourself.

### Assistive hints

Based on the [primary input type](#input-type-detection), it's recommended that you include **assistive UI hints** whenever possible. For example, when selecting tools to equip, display input‑specific hints such as <kbd>1</kbd>–<kbd>5</kbd> when the player is using a keyboard, or gamepad trigger hints when the player is using a gamepad.



For no-code assistive hints that automatically update when the player switches devices, use [InputActionLabel](../reference/engine/classes/InputActionLabel.md) and point it at any [InputAction](../reference/engine/classes/InputAction.md) to display the correct input per platform. See [displaying bindings](../input/input-action-system.md#displaying-bindings) for full details.



For more granular control, or if you need to customize hint display beyond what [InputActionLabel](../reference/engine/classes/InputActionLabel.md) offers, you can use the [UserInputService](../reference/engine/classes/UserInputService.md) methods below to manually gather platform‑specific images and strings:





### Keyboard Input


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/cross-platform/Inventory-Selection-Keyboard.jpg)




### Gamepad Input


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/cross-platform/Inventory-Selection-Gamepad.jpg)





The [GetImageForKeyCode()](../reference/engine/classes/UserInputService.md) and [GetStringForKeyCode()](../reference/engine/classes/UserInputService.md) methods are helpful in gathering a platform‑specific image or string to use in a UI hint, such as the following examples:

<table>
	<thead>
		<tr>
			<th>Key Code</th>
			<th>Xbox Image</th>
			<th>PlayStation Image</th>
			<th>String</th>
		</tr>
	</thead>
	<tbody>
		<tr>
			<td>[KeyCode.ButtonA](../reference/engine/enums/KeyCode.md)</td>
			<td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/cross-platform/ButtonA-Xbox.png)</td>
			<td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/cross-platform/ButtonA-PS.png)</td>
			<td>`ButtonA`</td>
		</tr>
		<tr>
			<td>[KeyCode.ButtonX](../reference/engine/enums/KeyCode.md)</td>
			<td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/cross-platform/ButtonX-Xbox.png)</td>
			<td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/cross-platform/ButtonX-PS.png)</td>
			<td>`ButtonX`</td>
		</tr>
		<tr>
			<td>[KeyCode.One](../reference/engine/enums/KeyCode.md)</td>
			<td>n/a</td>
			<td>n/a</td>
			<td>`1`</td>
		</tr>
		<tr>
			<td>[KeyCode.Five](../reference/engine/enums/KeyCode.md)</td>
			<td>n/a</td>
			<td>n/a</td>
			<td>`5`</td>
		</tr>
	</tbody>
</table>

## User interface

A well-designed user interface is essential for players on all platforms to interact with your game.

### Position and size



Ensure that all UI elements are visible on all screen sizes and orientations.





Ensure that all buttons/controls are interactable and that they are not blocked or obscured by [device cutouts or Roblox UI elements](../ui/position-and-size.md#cross-platform-factors).



All UI elements should be [positioned](../ui/position-and-size.md#position) and [sized](../ui/position-and-size.md#size) appropriately to ensure visibility and interactivity across multiple screen sizes. Positioning UI elements by [Scale](../reference/engine/datatypes/UDim.md) is a common approach since it's based on a **percentage** of the screen's **X** and **Y** bounds, not a pixel value (pixels can vary arbitrarily by both number and density across devices). You can also utilize the element's [AnchorPoint](../reference/engine/classes/GuiObject.md) to set its positional origin. For example, the UI container holding the gem/coin counters in the following image is positioned at an **X** scale of `1` (right) and **Y** scale of `0` (top) with an upper‑right anchor point.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/cross-platform/Position-Scale.jpg)

[Scale](../reference/engine/datatypes/UDim.md) is also recommended for **sizing** UI elements, such as making a UI container span 75% width on every screen. However, 75% would render to a huge size on 4K&nbsp;TVs for console players, so it's recommended that you explore [screen size adaptation](#screen-size-adaptation) as a way to adapt UI layouts across different viewports.

### Screen size adaptation



Adapt UI to various display sizes by checking and listening for changes to the viewport display size.



With a multitude of possible screen sizes accessible to the Roblox platform, attempting to predict screen size by pixels often leads to misinterpretation. To assist in determining a player's screen size to adapt the size/position of UI elements, Roblox provides the read‑only [ViewportDisplaySize](../reference/engine/classes/GuiService.md) property which represents the internally‑categorized rendering size of the viewport.

<table>
	<thead>
		<tr>
			<th>[ViewportDisplaySize](../reference/engine/classes/GuiService.md)</th>
			<th>Summary</th>
		</tr>
	</thead>
	<tbody>
		<tr>
			<td>[Small](../reference/engine/enums/DisplaySize.md)</td>
			<td>Most tablet/mobile/handheld devices</td>
		</tr>
		<tr>
			<td>[Medium](../reference/engine/enums/DisplaySize.md)</td>
			<td>Most laptops and monitors</td>
		</tr>
		<tr>
			<td>[Large](../reference/engine/enums/DisplaySize.md)</td>
			<td>Most TVs or larger</td>
		</tr>
	</tbody>
</table>

For more native customization, you can use the UI [Style Editor](../ui/styling/editor.md) to configure [Style Queries](../ui/styling/editor.md#style-queries) for both [ViewportDisplaySize](../reference/engine/classes/GuiService.md) and [PreferredInput](../reference/engine/classes/UserInputService.md) values. Using intrinsic selectors like `@ViewportDisplaySizeSmall` or `@PreferredInputTouch` allows your UI to automatically swap tokens for text sizes, container dimensions, and other measurements as the player's device environment or primary input method changes.

### Layout containers



Use layouts to organize individual UI components and ensure that containers adjust responsively to the children elements within them.



For easier UI organization, you should use **layout components** to organize children. When using layout [containers](../ui/frames.md), make sure that the children are legible, [accessible](#accessibility), and non‑cluttered. A common layout component is [UIListLayout](../reference/engine/classes/UIListLayout.md), which positions sibling [GuiObjects](../reference/engine/classes/GuiObject.md) into rows or columns and adjusts accordingly whenever you add or remove a sibling object.

You should also consider the distribution and relative positioning of elements within layout containers for the best user experience. Integrating [flex](../ui/list-flex-layouts.md#flex-layouts) into a list layout is a powerful way to [equally fill/distribute](../ui/list-flex-layouts.md#equal-fill-or-distribution) or [align/stretch](../ui/list-flex-layouts.md#alignment) items across their line, or [flex specific items](../ui/list-flex-layouts.md#flex-individual-items) across a variable space.

[Upstream media: UIListLayouts illustrating FillDirection of either horizontal or vertical.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/UIListLayout/FillDirection.png)

### Accessibility



Ensure that all text is legible on all screens. Also make sure all UI has [sufficient contrast](../production/publishing/accessibility.md#color-contrast) and that [nothing relies solely on color](../production/publishing/accessibility.md#color-non-reliance) to distinguish an action or outcome.



Even with UI elements [properly sized](#position-and-size) across all device screen sizes, the overall game should meet [accessibility standards](../production/publishing/accessibility.md) for players with impaired vision or color blindness. Text size can factor heavily into the legibility of text‑based UI, so you should include a [text size constraint](../ui/size-modifiers.md#text-size) to ensure text doesn't become illegible (too&nbsp;small) or visually too large on larger screens like 4K&nbsp;TVs.

For more tips on accessibility, see [accessibility guidelines](../production/publishing/accessibility.md).

## Final tips & tricks

As you work toward a full cross‑platform game, consider the following tips and tricks:

- Device emulation is essential to designing an optimal game on Roblox. Utilize the built‑in [Device Emulator](../studio/testing-modes.md#device-emulation) and [Controller Emulator](../studio/testing-modes.md#controller-emulation) to emulate various devices and gamepads directly in Studio.
- Roblox's [UI styling](../ui/styling/index.md) pipeline, similar to CSS, lets you declare and globally apply overrides to UI instance properties. Along with the integrated [Style Editor](../ui/styling/editor.md), you can set up a complete and easy‑to‑modify user interface.
- Once your game is effectively cross-platform, explore native features like haptic feedback on [mobile](../input/mobile.md#haptic-feedback) and [gamepads](../input/gamepad.md#haptic-feedback), touch gestures such as [TouchSwipe](../reference/engine/classes/UserInputService.md) and [TouchPinch](../reference/engine/classes/UserInputService.md), or accelerometer and gyroscope functionality on [AccelerometerEnabled](../reference/engine/classes/UserInputService.md) and [GyroscopeEnabled](../reference/engine/classes/UserInputService.md) devices.

Related: [Subject index](../../Indexes/projects.md) · [Reference home](../../INDEX.md)
