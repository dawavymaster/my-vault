---
title: Create interactive UI — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: tutorials/use-case-tutorials/ui/interactive-ui.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/tutorials/use-case-tutorials/ui/interactive-ui.md
license: CC-BY-4.0 prose; MIT code samples
---

# Create interactive UI

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/tutorials/use-case-tutorials/ui/interactive-ui.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A **HUD** (**Heads-Up Display**) in your game commonly displays non‑interactive UI elements such as the health meter demonstrated in [Create HUD meters](create-hud-meters.md). Atop this, almost every game requires **interactive** UI such as buttons that respond to player activation, animate when activated, tween in/out menus with other interactive controls, etc.

[Upstream media: In-game view showing a settings button and settings menu with volume sliders.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/Intro.png)

Using [UI Fundamentals&nbsp;- HUD Meter](https://www.roblox.com/games/104506915856758/UI-Fundamentals-HUD-Meter) as a starting place and [UI Fundamentals&nbsp;- Interactivity](https://www.roblox.com/games/138499606610292/UI-Fundamentals-Interactivity) as a finished reference place, this tutorial demonstrates:

- How to position a settings button along the top screen edge.
- Design of a settings menu containing interactive draggable sliders.
- Usage of a [ModuleScripts](../../../reference/engine/classes/ModuleScript.md) to form "controller" modules for extensible control of UI objects with stateful declarations.
- How to connect buttons to player activation to toggle in/out the settings menu.
- How to connect draggable UI sliders to adjust the volume of sound effects and background ambience separately.

## Enable the Device Emulator

As noted in [Create HUD meters](create-hud-meters.md), phones and tablets have the least amount of screen space, so it's important that your UI elements fit on smaller screens and that they're clearly visible to players. If you haven't done so already, enable the [Device Emulator](../../../studio/testing-modes.md#device-emulation) in Studio:

1. Open the [UI Fundamentals&nbsp;- HUD Meter](https://www.roblox.com/games/104506915856758/UI-Fundamentals-HUD-Meter) template in Studio.

   <UseStudioButton variant="" buttonTextTranslationKey="Action.EditInStudio" placeId="104506915856758" universeId="6690464830" />

2. From Studio's **Test** menu, toggle on **Device Emulator**.
3. From the bar directly above the main viewport, select a phone emulation such as **iPhone&nbsp;X** or **Samsung&nbsp;Galaxy&nbsp;A51**. Then, set the view size to **Fit&nbsp;to&nbsp;Window** to utilize the maximum space in Studio.

   [Upstream media: Device Emulator settings options indicated at top of viewport window.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Device-Emulator-Phone.png)

## Create the settings button

[GuiButtons](../../../reference/engine/classes/GuiButton.md) are interactive user interface elements with built‑in functionality such as the multi‑platform [Activated](../../../reference/engine/classes/GuiButton.md) event which fires when the button is clicked or tapped. The [GuiButton](../../../reference/engine/classes/GuiButton.md) class extends to two variations, [TextButton](../../../reference/engine/classes/TextButton.md) and [ImageButton](../../../reference/engine/classes/ImageButton.md), and this tutorial uses a "gear" shaped [ImageButton](../../../reference/engine/classes/ImageButton.md) to toggle the settings menu open or closed.

[Upstream media: Roblox component used for the settings button.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/Settings-Button-Design-Components.png)

To construct the settings button:

1. In the **Explorer** window, locate **HUDContainer** inside [StarterGui](../../../reference/engine/classes/StarterGui.md).

   [Upstream media: Explorer window showing the HUDContainer selected.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/StarterGui-HUDContainer.png)

2. Insert an [ImageButton](../../../reference/engine/classes/ImageButton.md) into **HUDContainer** and rename it to **SettingsButton**.

   [Upstream media: Explorer window showing new ImageButton inserted and renamed to SettingsButton.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/StarterGui-HUDContainer-SettingsButton.png)

	 [Upstream media: New ImageButton in viewport.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/Settings-Button-Design-Initial.png)

3. With the new button selected, set the following in the **Properties** window:

   - [AnchorPoint](../../../reference/engine/classes/ImageButton.md) = `0.5, 0.25` (horizontal center and vertical upper quarter)
   - [BackgroundTransparency](../../../reference/engine/classes/ImageButton.md) = `1` (fully transparent)
   - [Position](../../../reference/engine/classes/ImageButton.md) = `0.5, 0, 0, 0` (top-center positioning)
   - [Size](../../../reference/engine/classes/ImageButton.md) = `0.1, 0, 0.1, 0` (10% of screen height once aspect ratio is constrained)
   - [Image](../../../reference/engine/classes/ImageButton.md) = `rbxassetid://104919049969988` (asset ID of "gear" symbol)

4. Insert a [UIAspectRatioConstraint](../../../reference/engine/classes/UIAspectRatioConstraint.md) into the button with default properties (1:1 width to height).

   [Upstream media: Explorer window showing a new UIAspectRatioConstraint inserted into the SettingsButton button.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/StarterGui-HUDContainer-SettingsButton-UIAspectRatioConstraint.png)

5. To limit the button's maximum pixel height, insert a [UISizeConstraint](../../../reference/engine/classes/UISizeConstraint.md) and set its [MaxSize](../../../reference/engine/classes/UISizeConstraint.md) to 
`inf, 44`
.

   

	 

	   [Upstream media: Explorer window showing a new UISizeConstraint inserted into the SettingsButton button.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/StarterGui-HUDContainer-SettingsButton-UISizeConstraint.png)
	 

	 

	   [Upstream media: Properties window showing expected values for the new UISizeConstraint.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/StarterGui-HUDContainer-SettingsButton-UISizeConstraint-Values.png)
	 

	 


   [Upstream media: Final settings button in top-center of the screen.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/Settings-Button-Design-Finalized.png)

## Create the settings menu

The new [settings button](#create-the-settings-button) will be scripted to toggle a settings menu open and closed, giving players on‑demand access to settings or other information. In this tutorial, the menu will contain interactive sliders to adjust the volume levels of background audio and sound effects independently.

[Upstream media: Basic components used for the settings menu.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/Settings-Menu-Design-Components.png)

### Create the parent frame

As noted in [Create HUD meters](create-hud-meters.md), a [Frame](../../../reference/engine/classes/Frame.md) serves as a container for other UI objects. The entire settings menu will be constructed with a single parent frame, making it simple to manage as a stateful object that reacts to input differently depending on the current state.

1. Insert a [Frame](../../../reference/engine/classes/Frame.md) into **HUDContainer** and rename it **SettingsMenu**.

   [Upstream media: Explorer window showing new frame inserted and renamed to SettingsMenu.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/StarterGui-HUDContainer-SettingsMenu.png)

2. With **SettingsMenu** selected, set the following properties:

   - [AnchorPoint](../../../reference/engine/classes/Frame.md) = `0.5` (center anchor)
   - [BackgroundColor3](../../../reference/engine/classes/Frame.md) = `30, 30, 60` (navy blue)
   - [BackgroundTransparency](../../../reference/engine/classes/Frame.md) = `0.25` (75% opaque)
   - [Position](../../../reference/engine/classes/Frame.md) = `0.5, 0, 0.5, 0` (center of screen)
   - [Size](../../../reference/engine/classes/Frame.md) = `0.75, 0, 0.75, 0` (75% width/height of the inset screen area)

   [Upstream media: Frame repositioned, resized, and styled with transparent navy blue background.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/Settings-Menu-Design-Parent-Frame.png)

3. Insert a [UIAspectRatioConstraint](../../../reference/engine/classes/UIAspectRatioConstraint.md) into **SettingsMenu** and set its [AspectRatio](../../../reference/engine/classes/UIAspectRatioConstraint.md) property to `2.5`. (2.5:1 width to height).

   

	 

	   [Upstream media: Explorer window showing a new UISizeConstraint inserted into the SettingsMenu frame.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/StarterGui-HUDContainer-SettingsMenu-UIAspectRatioConstraint.png)
	 

	 

	   [Upstream media: Properties window showing expected values for the new UISizeConstraint.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/StarterGui-HUDContainer-SettingsMenu-UIAspectRatioConstraint-Values.png)
	 

	 


4. Insert a [UICorner](../../../reference/engine/classes/UICorner.md) modifier into **SettingsMenu** and set its [CornerRadius](../../../reference/engine/classes/UICorner.md) to 
`0.1, 0`
.

   

	 

	   [Upstream media: Explorer window showing a new UICorner inserted into the SettingsMenu frame.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/StarterGui-HUDContainer-SettingsMenu-UICorner.png)
	 

	 

	   [Upstream media: Properties window showing expected values for the new UICorner modifier.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/StarterGui-HUDContainer-SettingsMenu-UICorner-Values.png)
	 

	 


5. To constrain the pixel width and height of **SettingsMenu**, insert a [UISizeConstraint](../../../reference/engine/classes/UISizeConstraint.md). Set its [MaxSize](../../../reference/engine/classes/UISizeConstraint.md) to 
`800, inf`
 and its [MinSize](../../../reference/engine/classes/UISizeConstraint.md) to 
`350, 0`
.

   

	 

	   [Upstream media: Explorer window showing a new UISizeConstraint inserted into the SettingsMenu frame.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/StarterGui-HUDContainer-SettingsMenu-UISizeConstraint.png)
	 

	 

	   [Upstream media: Properties window showing expected values for the new UISizeConstraint.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/StarterGui-HUDContainer-SettingsMenu-UISizeConstraint-Values.png)
	 

	 


   [Upstream media: Frame styled with rounded corners.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/Settings-Menu-Design-Parent-Frame-Finalized.png)

### Construct a slider

To allow players to adjust volume levels, the settings menu will contain two draggable **slider widgets** powered by [UIDragDetector](../../../reference/engine/classes/UIDragDetector.md), a convenient object that facilitates interaction with 2D user interface elements.

[Upstream media: Video showing the interactive sliders being dragged back and forth.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/Sliders-Demo.mp4)



To create a parent container for the first slider:

1. Insert a new [Frame](../../../reference/engine/classes/Frame.md) into the **SettingsMenu** container and rename it **EffectsVolumeSlider**.

   [Upstream media: Explorer window showing a new frame inserted into the SettingsMenu frame, renamed to EffectsVolumeSlider.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/StarterGui-HUDContainer-SettingsMenu-EffectsVolumeSlider.png)

2. With the **EffectsVolumeSlider** frame selected, set the following properties:

   - [AnchorPoint](../../../reference/engine/classes/Frame.md) = `0.5` (center anchor)
   - [BackgroundTransparency](../../../reference/engine/classes/Frame.md) = `1` (fully transparent)
   - [Position](../../../reference/engine/classes/Frame.md) = `0.5, 0, 0.35, 0` (horizontal center and 35% from container's top)
   - [Size](../../../reference/engine/classes/Frame.md) = `0.8, 0, 0.1, 0` (80% of container's width and 10% of its height)

	 [Upstream media: Empty frame inserted to contain slider elements.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/Settings-Menu-Design-Slider-Frame-Measurements.png)

3. Insert a new [UIListLayout](../../../reference/engine/classes/UIListLayout.md) into **EffectsVolumeSlider**. This layout modifier is a powerful way to auto‑arrange sibling [GuiObjects](../../../reference/engine/classes/GuiObject.md) into horizontal rows or vertical columns within their parent container, including the ability to apply [flex](../../../ui/list-flex-layouts.md) concepts.

   [Upstream media: Explorer window showing a new UIListLayout inserted into the EffectsVolumeSlider frame.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/StarterGui-HUDContainer-SettingsMenu-EffectsVolumeSlider-UIListLayout.png)

4. Set the following properties for the new [UIListLayout](../../../reference/engine/classes/UIListLayout.md):

   - [Padding](../../../reference/engine/classes/UIListLayout.md) = `0.06, 0` (6% padding between list elements)
   - [FillDirection](../../../reference/engine/classes/UIListLayout.md) = [Horizontal](../../../reference/engine/enums/FillDirection.md) (left-to-right arrangement of elements)
   - [HorizontalFlex](../../../reference/engine/classes/UIListLayout.md) = [Fill](../../../reference/engine/enums/UIFlexAlignment.md) (resize elements horizontally to fill the entire parent container, overriding their defined width)
   - [VerticalAlignment](../../../reference/engine/classes/UIListLayout.md) = [Center](../../../reference/engine/enums/VerticalAlignment.md) (align elements along their vertical center)

#### Slider icon

A simple icon including an audio note and "burst" symbol helps players identify the slider's purpose when they open the settings menu.

[Upstream media: Icon indicating purpose of slider in settings menu.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/Settings-Menu-Design-Slider-Icon.png)

1. Insert an [ImageLabel](../../../reference/engine/classes/ImageLabel.md) into the **EffectsVolumeSlider** frame and rename it to **Icon**. This icon will help players understand what game aspect the slider controls.

   [Upstream media: Explorer window showing an ImageLabel inserted into the EffectsVolumeSlider frame.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/StarterGui-HUDContainer-SettingsMenu-EffectsVolumeSlider-Icon.png)

	 

   Importantly, note that the label must be a **sibling** of the [UIListLayout](../../../reference/engine/classes/UIListLayout.md), not a child of it.
	 


2. With **Icon** selected, set the following properties:

   - [BackgroundTransparency](../../../reference/engine/classes/ImageLabel.md) = `1` (fully transparent)
   - [Size](../../../reference/engine/classes/ImageLabel.md) = `2.5, 0, 2.5, 0` (250% height of parent frame once aspect ratio is constrained)
   - [Image](../../../reference/engine/classes/ImageLabel.md) = `rbxassetid://90019827067389` (asset ID of audio note and "burst" symbol)

3. Insert a [UIAspectRatioConstraint](../../../reference/engine/classes/UIAspectRatioConstraint.md) into **Icon** and leave its properties as the defaults (1:1 width to height).

   [Upstream media: Explorer window showing a UIAspectRatioConstraint inserted into the ImageLabel.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/StarterGui-HUDContainer-SettingsMenu-EffectsVolumeSlider-Icon-UIAspectRatioConstraint.png)

	 [Upstream media: Finalized icon in the settings menu.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/Settings-Menu-Design-Slider-Icon-Finalized.png)

#### Range frame

Directly to the right of the [icon](#slider-icon), the interactive portion of the slider should be contained within another [Frame](../../../reference/engine/classes/Frame.md).

[Upstream media: Target size and position of the interactive portion of the slider.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/Settings-Menu-Design-Range-Frame-Measurements.png)

1. Insert a new [Frame](../../../reference/engine/classes/Frame.md) into the **EffectsVolumeSlider** frame and rename it **SliderFrame**. Note that it must be a direct **sibling** of the [UIListLayout](../../../reference/engine/classes/UIListLayout.md) layout modifier.

   [Upstream media: Explorer window showing a child Frame inserted into the EffectsVolumeSlider frame.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/StarterGui-HUDContainer-SettingsMenu-EffectsVolumeSlider-SliderFrame.png)

2. With **SliderFrame** selected, set the following properties:

   - [BackgroundColor3](../../../reference/engine/classes/Frame.md) = `0` (black)
   - [BackgroundTransparency](../../../reference/engine/classes/Frame.md) = `0.75` (25% opaque)
   - [LayoutOrder](../../../reference/engine/classes/Frame.md) = `1`
   - [Size](../../../reference/engine/classes/Frame.md) = `1, 0, 1, 0` (100% width/height of parent frame)

   

   Note that it's not necessary to assign **positional** changes such as [AnchorPoint](../../../reference/engine/classes/Frame.md) or [Position](../../../reference/engine/classes/Frame.md), as the [UIListLayout](../../../reference/engine/classes/UIListLayout.md) controls the positioning of its siblings, in this case ordering them horizontally from left to right and keeping them vertically centered with each other.
	 


	 

   The [LayoutOrder](../../../reference/engine/classes/Frame.md) property is important when working with layout modifiers such as [UIListLayout](../../../reference/engine/classes/UIListLayout.md), as it determines the sequence in which siblings are placed respective to each other. Changing it to `1` for **SliderFrame** ensures it's placed to the right of **Icon** which has a default [LayoutOrder](../../../reference/engine/classes/Frame.md) of `0`.
	 


3. Insert the following modifiers into **SliderFrame**:

   - [UICorner](../../../reference/engine/classes/UICorner.md) with its [CornerRadius](../../../reference/engine/classes/UICorner.md) property set to 
`0.5, 0`
 ("pill" shape)
   - [UISizeConstraint](../../../reference/engine/classes/UISizeConstraint.md) with its [MaxSize](../../../reference/engine/classes/UISizeConstraint.md) property set to 
`inf, 30`
 (maximum 30 pixels in height)
   - [UIStroke](../../../reference/engine/classes/UIStroke.md) with its [Color](../../../reference/engine/classes/UIStroke.md) set to `0`, [Thickness](../../../reference/engine/classes/UIStroke.md) to `3`, and [Transparency](../../../reference/engine/classes/UIStroke.md) to `0.25` (75% opaque black outline)

   [Upstream media: Slider frame positioned to the right of the icon.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/Settings-Menu-Design-Range-Frame-Outline.png)

#### Interactive handle

With the [slider container](#range-frame) constructed, you can now create a **draggable handle** for players to interact with during gameplay.

[Upstream media: Interactive slider handle positioned within range frame.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/Settings-Menu-Design-Slider-Handle.png)

1. Insert a new [Frame](../../../reference/engine/classes/Frame.md) into the **SliderFrame** container and rename it to **Handle**.

   [Upstream media: Explorer window showing a child Frame inserted into the SliderFrame frame and renamed to Handle.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/StarterGui-HUDContainer-SettingsMenu-EffectsVolumeSlider-SliderFrame-Handle.png)

2. With **Handle** selected, set the following properties:

   - [AnchorPoint](../../../reference/engine/classes/Frame.md) = `0.5` (center anchor)
   - [Position](../../../reference/engine/classes/Frame.md) = `0.5, 0, 0.5, 0` (horizontal and vertical center of parent frame)
   - [Size](../../../reference/engine/classes/Frame.md) = `1.2, 0, 1.2, 0` (120% height of parent frame once aspect ratio is constrained)
   - [ZIndex](../../../reference/engine/classes/Frame.md) = `3` (layer handle visually in front of other slider elements)

3. Insert the following modifiers into **Handle**:

   - [UIAspectRatioConstraint](../../../reference/engine/classes/UIAspectRatioConstraint.md) with its default properties (1:1 width to height)
   - [UICorner](../../../reference/engine/classes/UICorner.md) with its [CornerRadius](../../../reference/engine/classes/UICorner.md) property set to 
`0.5, 0`
 (circular shape)
   - [UIStroke](../../../reference/engine/classes/UIStroke.md) with its [Color](../../../reference/engine/classes/UIStroke.md) set to 
`[0, 150, 255]`
 and [Thickness](../../../reference/engine/classes/UIStroke.md) to `8` (thick blue outline)

4. Insert a [UIDragDetector](../../../reference/engine/classes/UIDragDetector.md) object into **Handle**. This convenient object facilitates and encourages interaction with 2D user interface elements.

   [Upstream media: Explorer window showing a UIDragDetector inserted into the Handle frame.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/StarterGui-HUDContainer-SettingsMenu-EffectsVolumeSlider-SliderFrame-Handle-UIDragDetector.png)

5. Set the following properties for the new [UIDragDetector](../../../reference/engine/classes/UIDragDetector.md):

   - [DragStyle](../../../reference/engine/classes/UIDragDetector.md) = [TranslateLine](../../../reference/engine/enums/UIDragDetectorDragStyle.md) (1D motion along the detector's [DragAxis](https://create.roblox.com/docs/reference/engine/classes/UIDragDetector.md%29.)
   - [ResponseStyle](../../../reference/engine/classes/UIDragDetector.md) = [Scale](../../../reference/engine/enums/UIDragDetectorResponseStyle.md) (move by scale values of the detector's parent's position)

6. To ensure the handle's linear drag range is limited to its container, link its [BoundingUI](../../../reference/engine/classes/UIDragDetector.md) property to the **SliderFrame** container:

   1. Select the [UIDragDetector](../../../reference/engine/classes/UIDragDetector.md).
   2. Click its [BoundingUI](../../../reference/engine/classes/UIDragDetector.md) property in the **Properties** window.
   3. Back in the **Explorer** window, click the handle's parent **SliderFrame**.

   [Upstream media: Diagram showing process of linking the detector](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/Link-UIDragDetector-BoundingUI.png)

	 The [BoundingUI](../../../reference/engine/classes/UIDragDetector.md) property link now reflects the **SliderFrame** container:

	 [Upstream media: Properties window showing the detector](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/StarterGui-HUDContainer-SettingsMenu-EffectsVolumeSlider-SliderFrame-Handle-UIDragDetector-Values.png)

If you playtest the game now, you'll be able to drag the handle left and right within its parent container:

[Upstream media: Video showing the slider handle being dragged back and forth, bounded in range by the SliderFrame container.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/Handle-Demo.mp4)


#### Inner fill

To more clearly indicate that the slider controls a 0% to 100% range, you can add an **inner fill** to the left side of the container which will sync with the handle's variable position.

[Upstream media: Inner fill portion of slider inserted into SliderFrame.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/Settings-Menu-Design-Slider-Inner-Fill.png)

1. Insert a new [Frame](../../../reference/engine/classes/Frame.md) into the **SliderFrame** container and rename it to **InnerFill**.

   [Upstream media: Explorer window showing a child Frame inserted into the SliderFrame frame and renamed to InnerFill.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/StarterGui-HUDContainer-SettingsMenu-EffectsVolumeSlider-SliderFrame-InnerFill.png)

2. Set the following properties for the **InnerFill** frame:

   - [AnchorPoint](../../../reference/engine/classes/Frame.md) = `0, 0.5` (left edge and vertical center)
   - [BackgroundColor3](../../../reference/engine/classes/Frame.md) = `[0, 150, 255]` (blue matching the slider's handle)
   - [BackgroundTransparency](../../../reference/engine/classes/Frame.md) = `0.35` (65% opaque)
   - [Position](../../../reference/engine/classes/Frame.md) = `0, 0, 0.5, 0`
   - [Size](../../../reference/engine/classes/Frame.md) = `0.5, 0, 1, 0` (50% width and 100% height of parent frame)
   - [ZIndex](../../../reference/engine/classes/Frame.md) = `2` (layer visually in front of parent frame's fill/outline)

3. To match the "pill" shape of the parent **SliderFrame** container, insert a [UICorner](../../../reference/engine/classes/UICorner.md) modifier and set its [CornerRadius](../../../reference/engine/classes/UICorner.md) property to 
`0.5, 0`
.

   

	 

	   [Upstream media: Explorer window showing a UICorner modifier inserted into the InnerFill frame.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/StarterGui-HUDContainer-SettingsMenu-EffectsVolumeSlider-SliderFrame-InnerFill-UICorner.png)
	 

	 

	   [Upstream media: Properties window showing expected values for the new UICorner.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/StarterGui-HUDContainer-SettingsMenu-EffectsVolumeSlider-SliderFrame-InnerFill-UICorner-Values.png)
	 

	 


   [Upstream media: InnerFill frame styled with blue background and rounded corners.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/Settings-Menu-Design-Slider-Inner-Fill-Finalized.png)

### Duplicate the slider

With the [first slider](#construct-a-slider) constructed, you can easily duplicate it and modify some visual aspects to indicate another purpose, in this case the volume level of background audio symbolized by an icon of musical notes.

[Upstream media: Target position of the background audio slider.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/Settings-Menu-Design-BackgroundVolumeSlider-Measurements.png)

1. Select the completed **EffectsVolumeSlider** object.

   [Upstream media: Explorer window showing the completed EffectsVolumeSlider selected.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/StarterGui-HUDContainer-SettingsMenu-EffectsVolumeSlider-Full.png)

2. Duplicate it (<kbd>Ctrl</kbd><kbd>D</kbd> or <kbd>⌘</kbd><kbd>D</kbd>) and then rename the duplicate to **BackgroundVolumeSlider**.

   [Upstream media: Explorer window showing the duplicated slider renamed to BackgroundVolumeSlider.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/StarterGui-HUDContainer-SettingsMenu-BackgroundVolumeSlider.png)

3. Change the duplicate's [Position](../../../reference/engine/classes/Frame.md) to 
`0.5, 0, 0.7, 0`
 to move it below the first slider.

   [Upstream media: BackgroundVolumeSlider positioned below EffectsVolumeSlider.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/Settings-Menu-Design-BackgroundVolumeSlider-Initial.png)

4. Expand the top-level branch of **BackgroundVolumeSlider**, select the **Icon** image label, and change its [Image](../../../reference/engine/classes/ImageLabel.md) property to `rbxassetid://101125859760167` (asset ID of symbol with musical notes).

   

	 

	   [Upstream media: Explorer window showing the Icon label within BackgroundVolumeSlider.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/StarterGui-HUDContainer-SettingsMenu-BackgroundVolumeSlider-Icon.png)
	 

	 

	   [Upstream media: Properties window showing expected values for the Icon label.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/StarterGui-HUDContainer-SettingsMenu-BackgroundVolumeSlider-Icon-Values.png)
	 

	 


	 [Upstream media: BackgroundVolumeSlider with modified icon image.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/Settings-Menu-Design-BackgroundVolumeSlider-Icon.png)

5. Expand the **SliderFrame** &rang; **Handle** branch, select the [UIStroke](../../../reference/engine/classes/UIStroke.md) modifier within, and set its [Color](../../../reference/engine/classes/UIStroke.md) property to 
`[255, 0, 125]`
 (magenta).

   

	 

	   [Upstream media: Explorer window showing the UIStroke modifier within the handle of BackgroundVolumeSlider.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/StarterGui-HUDContainer-SettingsMenu-BackgroundVolumeSlider-SliderFrame-Handle-UIStroke.png)
	 

	 

	   [Upstream media: Properties window showing expected values for the UIStroke modifier.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/StarterGui-HUDContainer-SettingsMenu-BackgroundVolumeSlider-SliderFrame-Handle-UIStroke-Values.png)
	 

	 


	 [Upstream media: BackgroundVolumeSlider with modified icon image.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/Settings-Menu-Design-BackgroundVolumeSlider-Handle.png)

6. Select the **InnerFill** frame within **SliderFrame** and change its [BackgroundColor3](../../../reference/engine/classes/Frame.md) property to the same magenta color 
(`[255, 0, 125]`)
.

   

	 

	   [Upstream media: Explorer window showing the InnerFill frame within the SliderFrame container of BackgroundVolumeSlider.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/StarterGui-HUDContainer-SettingsMenu-BackgroundVolumeSlider-SliderFrame-InnerFill.png)
	 

	 

	   [Upstream media: Properties window showing expected values for the InnerFill frame.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/StarterGui-HUDContainer-SettingsMenu-BackgroundVolumeSlider-SliderFrame-InnerFill-Values.png)
	 

	 


	 [Upstream media: BackgroundVolumeSlider with modified InnerFill color.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/Settings-Menu-Design-BackgroundVolumeSlider-Inner-Fill.png)

### Create the close button

The final element of the settings menu is a **close button** which provides players an additional input to close the menu (the **SettingsButton** in the top‑center will serve the same purpose).

[Upstream media: Settings menu with close button indicated in upper-right corner.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/Settings-Menu-Design-Close-Button.png)

1. Insert a new [ImageButton](../../../reference/engine/classes/ImageButton.md) into the **SettingsMenu** container and rename it **CloseButton**.

   [Upstream media: Explorer window showing a new ImageButton inserted into SettingsMenu and renamed to CloseButton.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/StarterGui-HUDContainer-SettingsMenu-CloseButton.png)

	 [Upstream media: Empty ImageButton positioned in upper-left corner of the settings menu.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/Settings-Menu-Design-Close-Button-Initial.png)

2. With **CloseButton** selected, set the following properties:

   - [AnchorPoint](../../../reference/engine/classes/ImageButton.md) = `1, 0` (top-right corner)
   - [BackgroundTransparency](../../../reference/engine/classes/ImageButton.md) = `1` (fully transparent)
   - [Position](../../../reference/engine/classes/ImageButton.md) = `1, -10, 0, 10` (10 pixel inset from top-right corner)
   - [Size](../../../reference/engine/classes/ImageButton.md) = `0.15, 0, 0.15, 0` (15% of frame height once aspect ratio is constrained)
   - [Image](../../../reference/engine/classes/ImageButton.md) = `rbxassetid://5577404210` (asset ID of close button symbol)
   - [ImageTransparency](../../../reference/engine/classes/ImageButton.md) = `0.25` (75% opaque)

3. Insert a [UIAspectRatioConstraint](../../../reference/engine/classes/UIAspectRatioConstraint.md) into the button with default properties (1:1 width to height).

   [Upstream media: Explorer window showing a UIAspectRatioConstraint inserted into the CloseButton button.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/StarterGui-HUDContainer-SettingsMenu-CloseButton-UIAspectRatioConstraint.png)

	 [Upstream media: Finalized close button in upper-right corner of settings menu.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/Settings-Menu-Design-Close-Button-Finalized.png)

## Create the control modules

An extensible **control module** setup makes interactive UI management more streamlined than individual scripts placed within each object. [ModuleScripts](../../../reference/engine/classes/ModuleScript.md) facilitate this extensible functionality by letting you reuse code between scripts on different sides of the client‑server boundary or the same side of the boundary.

### Stateful object controller

The following stateful object controller module lets you attach behavior to UI objects such as **SettingsButton** and **SettingsMenu**, and easily toggle/tween between various states. To create the module:

1. Insert a [ModuleScript](../../../reference/engine/classes/ModuleScript.md) into the [ReplicatedStorage](../../../reference/engine/classes/ReplicatedStorage.md) container and rename it to **StatefulObjectController**.

	 [Upstream media: Explorer window showing the StatefulObjectController module inside the ReplicatedStorage container.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/ReplicatedStorage-StatefulObjectController.png)

2. Paste the following code inside the module:

		```lua title="StatefulObjectController"
		local TweenService = game:GetService("TweenService")

		local StatefulObjectController = {}
		StatefulObjectController.__index = StatefulObjectController

		export type StateName = string
		export type State = {
			transition: TweenInfo,
			properties: { [string]: any },
		}

		function StatefulObjectController.hydrate(props: {
				object: Instance,
				states: { [StateName]: State },
				initialStateName: StateName
			})
			local object, states, initialStateName = props.object, props.states, props.initialStateName

			local self = setmetatable({
				states = states,
				currentStateName = initialStateName,
				tweens = {},
			}, StatefulObjectController)

			-- Create tweens for reuse to avoid making new tweens every time state is changed
			for stateName, state in states do
				self.tweens[stateName] = TweenService:Create(object, state.transition, state.properties)
			end

			self:setState(self.currentStateName)

			return self
		end

		function StatefulObjectController:setState(stateName: StateName)
			local stateTween: Tween = self.tweens[stateName]
			if not stateTween then
				warn(string.format("Attempted to set %s to unknown state '%s'", self.object:GetFullName(), stateName))
				return
			end

			self.currentStateName = stateName

			-- Make sure other tweens aren't conflicting
			for _, tween in self.tweens do
				tween:Cancel()
			end

			stateTween:Play()
		end

		return StatefulObjectController
		```

   <BaseAccordion>
   

Code Explanation


   

     <table>
     <thead>
     <tr>
       <td>Lines</td>
       <td>Purpose</td>
     </tr>
     </thead>
     <tbody>
     <tr>
       <td>`6`‑`10`</td>
       <td>Defines and exports the Luau types to improve autocomplete and linting when using this module.</td>
     </tr>
     <tr>
       <td>`12`‑`33`</td>
       <td>Function used to initialize and attach behavior to a stateful UI object, accepting a [GuiObject](../../../reference/engine/classes/GuiObject.md) as `object`, a table of states and their respective [TweenInfo](../../../reference/engine/datatypes/TweenInfo.md) data, and an initial state name. Inside this function, lines `26`‑`28` construct [Tweens](../../../reference/engine/classes/Tween.md) for each state, and line `30` calls the module's `setState()` function to set the object to the initial state.</td>
     </tr>
     <tr>
       <td>`35`‑`50`</td>
       <td>Function used to set/change the state of a stateful object. Line `42` sets the object's `currentStateName` to the state being set, lines `45`‑`47` cancel any running tweens to prevent conflicts, and line `49` executes the state's tween(s).</td>
     </tr>
     </tbody>
     </table>
   

   </BaseAccordion>

### Slider controller

An additional module initializes and controls the two volume sliders. It also allows you to connect a callback function to each slider in order to detect player interaction with the slider and apply desired changes in the game.

1. Insert a [ModuleScript](../../../reference/engine/classes/ModuleScript.md) into the [ReplicatedStorage](../../../reference/engine/classes/ReplicatedStorage.md) container and rename it to **SliderController**.

   [Upstream media: Explorer window showing the SliderController module inside the ReplicatedStorage container.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/ReplicatedStorage-SliderController.png)

2. Paste the following code inside the module:

		```lua title="SliderController"
		local SliderController = {}
		SliderController.__index = SliderController

		export type Value = number
		export type OnChanged = (Value) -> ()

		function SliderController.hydrate(props: {
				object: Instance,
				onChanged: OnChanged,
				initialValue: Value?
			})
			local object, onChanged, initialValue = props.object, props.onChanged, props.initialValue

			local handle = object:FindFirstChild("Handle", true)
			if not handle then
				warn(string.format("Attempted to hydrate slider %s but couldn't find Handle", object:GetFullName()))
			end

			local innerFill = object:FindFirstChild("InnerFill", true)
			if not innerFill then
				warn(string.format("Attempted to hydrate slider %s but couldn't find InnerFill", object:GetFullName()))
			end

			local dragDetector = handle:FindFirstChildWhichIsA("UIDragDetector")
			if not dragDetector then
				warn(string.format("Attempted to hydrate slider %s but couldn't find UIDragDetector", object:GetFullName()))
			end

			local self = setmetatable({
				handle = handle,
				innerFill = innerFill,
				dragDetector = dragDetector,
				value = initialValue or 0.5,
				onChanged = onChanged,
			}, SliderController)

			-- Set initial value
			self:setValue(self.value)

			-- Connect detector to player manipulation
			self.dragConnection = dragDetector.DragContinue:Connect(function()
				self:setValue(handle.Position.X.Scale)
			end)

			return self
		end

		function SliderController:setValue(value: Value)
			local clampedValue = math.clamp(value, 0, 1)
			self.value = clampedValue

			-- Update the handle position and inner frame size to match
			self.handle.Position = UDim2.fromScale(clampedValue, 0.5)
			self.innerFill.Size = UDim2.fromScale(clampedValue, 1)

			-- Run the user's callback with the latest value
			local changeSuccess, changeResult = pcall(self.onChanged, clampedValue)
			if not changeSuccess then
				warn("Error in slider callback:", changeResult)
			end
		end

		return SliderController
		```

   <BaseAccordion>
   

Code Explanation


   

     <table>
     <thead>
     <tr>
       <td>Lines</td>
       <td>Purpose</td>
     </tr>
     </thead>
     <tbody>
     <tr>
       <td>`7`‑`46`</td>
       <td>Function used to initialize and attach behavior to a slider element, accepting the slider's parent [Frame](../../../reference/engine/classes/Frame.md) as `object`, an `onChanged` callback function to process slider changes, and an initial value for the slider's handle position. Inside the function, lines `14`‑`27` confirm that the slider's [handle](#interactive-handle), [inner fill](#inner-fill), and [UIDragDetector](../../../reference/engine/classes/UIDragDetector.md) elements exist. Line `38` calls the module's `setValue()` function and lines `41`‑`43` connect the drag detector's [DragContinue](../../../reference/engine/classes/UIDragDetector.md) event to the module's `setValue()` function (see next row for details).</td>
     </tr>
     <tr>
       <td>`48`‑`61`</td>
       <td>Function used to set the value of the slider. Inside the function, lines `53`‑`54` ensure the handle's position and inner fill size are synced, and line `57` passes the changed value to the callback function so that you can utilize the value as needed.</td>
     </tr>
     </tbody>
     </table>
   

   </BaseAccordion>

## Create the settings script

With the [settings button](#create-the-settings-button) and [settings menu](#create-the-settings-menu) finalized, you can hook everything together with a single script that utilizes the [control modules](#create-the-control-modules).

1. Insert a new [LocalScript](../../../reference/engine/classes/LocalScript.md) into **HUDContainer** and rename it to **SettingsScript** to describe its purpose. Note that this script should be at the same level (sibling) as **SettingsMenu** and **SettingsButton**, the top‑level UI objects it will manage.

   [Upstream media: Explorer window showing the SettingsScript script inside the HUDContainer container.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/StarterGui-HUDContainer-SettingsScript.png)

2. Paste the following code inside the script:

		```lua title="SettingsScript"
		local ReplicatedStorage = game:GetService("ReplicatedStorage")
		local SoundService = game:GetService("SoundService")

		local SliderController = require(ReplicatedStorage.SliderController)
		local StatefulObjectController = require(ReplicatedStorage.StatefulObjectController)

		local HUDContainer = script.Parent

		-- Initialize settings button
		local settingsButton = StatefulObjectController.hydrate({
			object = HUDContainer:FindFirstChild("SettingsButton"),
			states = {
				menuOpen = {
					transition = TweenInfo.new(0.5, Enum.EasingStyle.Exponential, Enum.EasingDirection.Out),
					properties = {
						Rotation = 45,
					},
				},
				menuClosed = {
					transition = TweenInfo.new(0.5, Enum.EasingStyle.Exponential, Enum.EasingDirection.Out),
					properties = {
						Rotation = 0,
					},
				},
			},
			initialStateName = "menuClosed"
		})

		-- Initialize settings menu frame
		local settingsMenu = StatefulObjectController.hydrate({
			object = HUDContainer:FindFirstChild("SettingsMenu"),
			states = {
				menuOpen = {
					transition = TweenInfo.new(0.5, Enum.EasingStyle.Bounce, Enum.EasingDirection.Out),
					properties = {
						Position = UDim2.fromScale(0.5, 0.5),
						Visible = true,
					},
				},
				menuClosed = {
					transition = TweenInfo.new(0),
					properties = {
						Position = UDim2.fromScale(0.5, 0.4),
						Visible = false,
					},
				},
			},
			initialStateName = "menuClosed"
		})

		-- Initialize effects volume slider
		local effectsAudio = SoundService:FindFirstChild("Effects")
		local effectsVolumeSlider = SliderController.hydrate({
			object = HUDContainer:FindFirstChild("EffectsVolumeSlider", true),
			initialValue = effectsAudio and effectsAudio.Volume or 0.5,
			onChanged = function(value: SliderController.Value)
				if effectsAudio then
					effectsAudio.Volume = value
				end
			end,
		})

		-- Initialize background volume slider
		local backgroundAudio = SoundService:FindFirstChild("Background")
		local backgroundVolumeSlider = SliderController.hydrate({
			object = HUDContainer:FindFirstChild("BackgroundVolumeSlider", true),
			initialValue = backgroundAudio and backgroundAudio.Volume or 0.5,
			onChanged = function(value: SliderController.Value)
				if backgroundAudio then
					backgroundAudio.Volume = value
				end
			end,
		})

		-- Connect buttons to player interaction
		HUDContainer:FindFirstChild("SettingsButton").Activated:Connect(function()
			local targetState = if settingsButton.currentStateName == "menuClosed"
				then "menuOpen"
				else "menuClosed"
			settingsButton:setState(targetState)
			settingsMenu:setState(targetState)
		end)
		HUDContainer:FindFirstChild("CloseButton", true).Activated:Connect(function()
			settingsButton:setState("menuClosed")
			settingsMenu:setState("menuClosed")
		end)
		```

3. Reference the following sections to explore how the script utilizes the [control modules](#create-the-control-modules).

   <BaseAccordion>
   

Settings Button


   

	   Lines `10`-`27` initialize and attach behavior to the [settings button](#create-the-settings-button) as follows:

     <table>
     <thead>
     <tr>
       <td>Lines</td>
       <td>Purpose</td>
     </tr>
     </thead>
     <tbody>
     <tr>
       <td>`10`‑`11`</td>
       <td>A local reference `settingsButton` is declared and hydrated with the `StatefulObjectController.hydrate()` function, and the **SettingsButton** button within **HUDContainer** is referenced as the object to hydrate.</td>
     </tr>
     <tr>
       <td>`12`‑`25`</td>
       <td>A `states` table is passed with two unique states, `menuOpen` and `menuClosed`. Each state contains a transition to declare (through a [TweenInfo](https://create.roblox.com/docs/reference/engine/datatypes/TweenInfo.md%29) how the particular state will reach its target properties defined in the `properties` table. In this case, `menuOpen` declares a state change to 45&deg; for the button's [Rotation](../../../reference/engine/classes/ImageButton.md) with an [Exponential](../../../reference/engine/enums/EasingStyle.md) tween of &frac12; second, while `menuClosed` effectively restores the button to its default rotation of `0`.</td>
     </tr>
     <tr>
       <td>`26`</td>
       <td>The button's **initial** state is set to `menuClosed` (this could be set to any state name within the `states` table).</td>
     </tr>
     </tbody>
     </table>

		 Further down in the script (lines `76`-`86`), buttons are connected to player interaction to trigger UI state changes:

     <table>
     <thead>
     <tr>
       <td>Lines</td>
       <td>Purpose</td>
     </tr>
     </thead>
     <tbody>
     <tr>
       <td>`76`‑`82`</td>
       <td>**SettingsButton** is connected to the [Activated](../../../reference/engine/classes/GuiButton.md) event of the [GuiButton](../../../reference/engine/classes/GuiButton.md) class to call an anonymous function. Inside the anonymous function, lines `77`‑`79` toggle a `targetState` variable between `menuOpen` and `menuClosed`. Line `80` then calls `setState()` to set the button's state to `targetState` and line `81` does the same to **SettingsMenu** so that it toggles open or closed with activation of **SettingsButton**.</td>
     </tr>
     <tr>
       <td>`83`‑`86`</td>
       <td>**CloseButton** is connected to the [Activated](../../../reference/engine/classes/GuiButton.md) event to call an anonymous function which sets the state of both **SettingsButton** and **SettingsMenu** to `menuClosed`.</td>
     </tr>
     </tbody>
     </table>
   

   </BaseAccordion>

	 <BaseAccordion>
   

Settings Menu


   

	   Lines `30`-`49` initialize and attach behavior to the [settings menu](#create-the-settings-menu) as follows:

     <table>
     <thead>
     <tr>
       <td>Lines</td>
       <td>Purpose</td>
     </tr>
     </thead>
     <tbody>
     <tr>
       <td>`30`‑`31`</td>
       <td>A local reference `settingsMenu` is declared and hydrated with the `StatefulObjectController.hydrate()` function and the **SettingsMenu** frame within **HUDContainer** is referenced as the object to hydrate.</td>
     </tr>
     <tr>
       <td>`32`‑`46`</td>
       <td>Similar to the settings button, a `states` table is passed with two unique states, `menuOpen` and `menuClosed`. Here, `menuOpen` declares a state change to 
[UDim2.fromScale(0.5, 0.5)](../../../reference/engine/datatypes/UDim2.md)
 for the frame's [Position](../../../reference/engine/classes/Frame.md) with a [Bounce](../../../reference/engine/enums/EasingStyle.md) tween of &frac12; second, as well as a [Visible](../../../reference/engine/classes/Frame.md) state of `true`. In contrast, `menuClosed` declares a positional state change to 
[UDim2.fromScale(0.5, 0.4)](../../../reference/engine/datatypes/UDim2.md)
 and [Visible](../../../reference/engine/classes/Frame.md) to `false`, but the [TweenInfo](../../../reference/engine/datatypes/TweenInfo.md) with `0` duration on line `41` effectively makes the state change occur instantly.</td>
     </tr>
     <tr>
       <td>`48`</td>
       <td>The frame's initial state is set to `menuClosed`.</td>
     </tr>
     </tbody>
     </table>

		 Further down in the script (lines `76`-`86`), the settings menu is linked to player interaction:

     <table>
     <thead>
     <tr>
       <td>Lines</td>
       <td>Purpose</td>
     </tr>
     </thead>
     <tbody>
     <tr>
       <td>`81`</td>
       <td>Sets the same `targetState` for **SettingsMenu** to sync with activation of **SettingsButton**.</td>
     </tr>
     <tr>
       <td>`85`</td>
       <td>Sets the state of **SettingsMenu** to `menuClosed` when **CloseButton** is activated.</td>
     </tr>
     </tbody>
     </table>
   

   </BaseAccordion>

	 <BaseAccordion>
   

Volume Sliders


   

	   Lines `51`-`73` initialize and attach behavior to **EffectsVolumeSlider** and **BackgroundVolumeSlider** as follows:

     <table>
     <thead>
     <tr>
       <td>Lines</td>
       <td>Purpose</td>
     </tr>
     </thead>
     <tbody>
     <tr>
       <td>`52`</td>
       <td>Sets a local reference to the **Effects** [SoundGroup](../../../reference/engine/classes/SoundGroup.md) within [SoundService](../../../reference/engine/classes/SoundService.md). A [SoundGroup](../../../reference/engine/classes/SoundGroup.md) lets you interrelate multiple [Sounds](../../../reference/engine/classes/Sound.md) and control the volume of every sound in the group through the group's [Volume](../../../reference/engine/classes/SoundGroup.md) property.</td>
     </tr>
     <tr>
       <td>`53`‑`54`</td>
       <td>A local reference `effectsVolumeSlider` is declared and hydrated with the `SliderController.hydrate()` function and the **EffectsVolumeSlider** frame within **HUDContainer**&nbsp;&rang; **SettingsMenu** is referenced as the object to hydrate. Note that the second parameter of `true` for [FindFirstChild()](../../../reference/engine/classes/Instance.md) tells the method to look recursively down the **HUDContainer** branch to locate **EffectsVolumeSlider**.</td>
     </tr>
     <tr>
       <td>`55`</td>
       <td>The slider's initial value is set to the current [Volume](../../../reference/engine/classes/SoundGroup.md) of the **Effects** sound group, or `0.5` as a fallback.</td>
     </tr>
     <tr>
       <td>`56`‑`60`</td>
       <td>Establishes the callback function to apply slider value changes to the volume of the **Effects** sound group.</td>
     </tr>
     <tr>
       <td>`64`‑`73`</td>
       <td>Essentially the same as lines `52`-`61`, except to hydrate the **BackgroundVolumeSlider** frame within **HUDContainer**&nbsp;&rang; **SettingsMenu** and apply slider value changes to the volume of the **Background** sound group.</td>
     </tr>
     </tbody>
     </table>
   

   </BaseAccordion>

With **SettingsScript** in place, the game now offers a fully operational interactive UI example that links a related set of UI objects to player interaction.

[Upstream media: Video showing the settings/close buttons opening or closing the settings menu, and the interactive sliders being dragged back and forth.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/interactive-ui/Interactive-UI-Final.mp4)




If your interactive UI doesn't match the appearance or behavior displayed in this tutorial, remember that you can inspect [UI Fundamentals&nbsp;- Interactivity](https://www.roblox.com/games/138499606610292/UI-Fundamentals-Interactivity) as a completed reference template.

Related: [Subject index](../../../../Indexes/tutorials.md) · [Reference home](../../../../INDEX.md)
