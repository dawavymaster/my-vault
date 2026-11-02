---
title: Avatar Context Menu — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: players/avatar-context-menu.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/players/avatar-context-menu.md
license: CC-BY-4.0 prose; MIT code samples
---

# Avatar Context Menu

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/players/avatar-context-menu.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

The **Avatar Context Menu** (ACM) makes it easier for users to interact with each other. When the ACM is enabled in your game, a user can walk up to another user's character and click on them to open a small menu with several default options. The player can send a friend request, begin a private chat, view the user's profile, or wave.

After [enabling](#enable-the-avatar-context-menu) the ACM in your game, you can customize the ACM in the following ways:

- Programmatically [open and close](#open-and-close-the-acm) the ACM for specific users.
- [Add](#add-menu-options) custom options and [remove](#remove-menu-options) existing options to the ACM.
- [Customize the ACM appearance](#customize-menu-appearance) to create a unique user interface.

## Enable the Avatar Context Menu

The Avatar Context Menu must be enabled using the [StarterGui:SetCore()](../reference/engine/classes/StarterGui.md) option "AvatarContextMenuEnabled" in a [LocalScript](../reference/engine/classes/LocalScript.md). The ACM is best used in games where there is no predefined behavior for clicking on other users.

Use the following code sample to enable the ACM in a [LocalScript](../reference/engine/classes/LocalScript.md):

```lua
-- Run in a LocalScript, ideally within "StarterPlayerScripts"
local StarterGui = game:GetService("StarterGui")
StarterGui:SetCore("AvatarContextMenuEnabled", true)
```

If you need to detect whether the ACM is enabled, you can use the following code to return a boolean on the current status of the ACM:

```lua
---Returns a boolean indicating if the ACM is currently enabled.
StarterGui:GetCore(AvatarContextMenuEnabled)
```

## Open and close the ACM

Once enabled, you can open and close the ACM programmatically with [StarterGui](../reference/engine/classes/StarterGui.md).

To programmatically open the ACM, use the following code:

```lua
-- Use StarterGui:SetCore where targetPlayer is a valid Player object
StarterGui:SetCore("AvatarContextMenuTarget", targetPlayer)
```

To programmatically close the ACM, use the following code:

```lua
StarterGui:SetCore("AvatarContextMenuTarget", nil)
```

## Menu options

You can [add](#add-menu-options) and [remove](#remove-menu-options) actions through scripting. By default, the menu has the following options:

<table>
<thead>
  <tr>
    <th>Menu option</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>Friend</td>
    <td>Sends a friend request to the selected user.</td>
  </tr>
  <tr>
    <td>Chat</td>
    <td>Opens a private conversation with the selected user in the in-game chat.</td>
  </tr>
  <tr>
    <td>View</td>
    <td>Opens a window to inspect the selected user's appearance.</td>
  </tr>
  <tr>
    <td>Wave</td>
    <td>Initiates a wave animation to the selected user. </td>
  </tr>
</tbody>
</table>

Once the ACM is open, the user can scroll and select other users on the character selection carousel. Characters are sorted based on distance to the selected character. The menu only updates when opened and the list of available users will repeat when scrolling.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/context-menu/ACM-User-Selector.png)

### Add menu options

Once enabled, game-specific actions can be added to the ACM. For example, a game might allow for trade requests, add-to-party options, or other special interactions.

The following example shows how to add a custom action to the Avatar Context Menu:

```lua
local Players = game:GetService("Players")
local StarterGui = game:GetService("StarterGui")
local player = Players.LocalPlayer

-- Connect a function to a "BindableEvent"
local bindableEvent = Instance.new("BindableEvent")
local function onCustomACMAction(targetPlayer)
	-- At this point, you could call InvokeServer() on a RemoteFunction to alert the server of the selection
	print("ACM event selected by " .. player.Name .. " on " .. targetPlayer.Name)
end
bindableEvent.Event:Connect(onCustomACMAction)

-- Add the ACM option using SetCore() with "AddAvatarContextMenuOption"
local options = {"Custom ACM Action", bindableEvent}
StarterGui:SetCore("AddAvatarContextMenuOption", options)
```

### Remove menu options

You can remove custom and the default Add Friend, Chat, View, and Wave options from the ACM by referencing the custom Action name or the default [AvatarContextMenuOption](../reference/engine/enums/AvatarContextMenuOption.md) enum.

Use the following code to remove a default and custom menu option:

```lua
-- Remove the "Custom ACM Action" option
StarterGui:SetCore("RemoveAvatarContextMenuOption", "Custom ACM Action")

-- Remove the default "Friend" option by referencing the AvatarContextMenuOption.Friend Enum
StarterGui:SetCore("RemoveAvatarContextMenuOption", Enum.AvatarContextMenuOption.Friend)
```



You can not make edits to the ACM while it is open. Your code should verify that an action is still relevant in case the action was removed from the menu. For example, if a marketplace area adds an option to send trade requests, you should verify both users are still in the marketplace.



## Customize menu appearance

To change the appearance of the Avatar Context Menu, call [StarterGui:SetCore()](../reference/engine/classes/StarterGui.md) with the option "AvatarContextMenuTheme", providing a table of parameters and values to adjust the menu appearance.

The ACM user interface includes the following sections:

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/context-menu/ACM-Sections-Labeled.png)

A. Name Tag: The user name of the character being interacted with.

B. Button Frame: Contains all of the ACM buttons.

C. Buttons: Individual buttons for the default or custom ACM actions.

### Appearance parameters

These are the customization parameters with the ACM:

#### Background

<table>
<tbody>
  <tr>
    <td>BackgroundColor</td>
    <td>A [Color3](../reference/engine/datatypes/Color3.md) for the overall background of the ACM (most useful when not using a background image).</td>
  </tr>
  <tr>
    <td>BackgroundTransparency</td>
    <td>Transparency value (0–1) for the overall background of the ACM (most useful when not using a background image).</td>
  </tr>
  <tr>
    <td>BackgroundImage</td>
    <td>A valid asset ID of an image for the ACM background.</td>
  </tr>
  <tr>
    <td>BackgroundImageTransparency</td>
    <td>Transparency value (0–1) for the background image.</td>
  </tr>
  <tr>
    <td>BackgroundImageScaleType</td>
    <td>A [ScaleType](../reference/engine/enums/ScaleType.md) enum for background image scaling.</td>
  </tr>
  <tr>
    <td>BackgroundImageSliceCenter</td>
    <td>A [Rect](../reference/engine/datatypes/Rect.md) specifying the center of a nine-slice image when BackgroundImageScaleType is set to [ScaleType.Slice](../reference/engine/enums/ScaleType.md).</td>
  </tr>
</tbody>
</table>

#### Name tag

<table>
<tbody>
  <tr>
    <td>NameTagColor</td>
    <td>A [Color3](../reference/engine/datatypes/Color3.md) for the bar showing which player is being interacted with.</td>
  </tr>
  <tr>
    <td>NameUnderlineColor</td>
    <td>A [Color3](../reference/engine/datatypes/Color3.md) for the thin line between the name tag and action buttons.</td>
  </tr>
</tbody>
</table>

#### Button frame

<table>
<tbody>
  <tr>
    <td>ButtonFrameColor</td>
    <td>A [Color3](../reference/engine/datatypes/Color3.md) for the section (frame) containing the action buttons.</td>
  </tr>
  <tr>
    <td>ButtonFrameTransparency	</td>
    <td>Transparency value (0–1) for the button frame section.</td>
  </tr>
</tbody>
</table>

#### Button

<table>
<tbody>
  <tr>
    <td>ButtonColor</td>
    <td>A [Color3](../reference/engine/datatypes/Color3.md) for the background of the ACM action buttons.</td>
  </tr>
  <tr>
    <td>ButtonTransparency</td>
    <td>Transparency value (0–1) for the background color of the action buttons.</td>
  </tr>
  <tr>
    <td>ButtonHoverColor</td>
    <td>A [Color3](../reference/engine/datatypes/Color3.md) for the "hover" state of the action buttons.</td>
  </tr>
  <tr>
    <td>ButtonHoverTransparency</td>
    <td>Transparency value (0–1) for the "hover" color of the action buttons.</td>
  </tr>
  <tr>
    <td>ButtonUnderlineColor</td>
    <td>A [Color3](../reference/engine/datatypes/Color3.md) for the thin line which separates each action button.</td>
  </tr>
  <tr>
    <td>ButtonImage</td>
    <td>A valid asset ID of an image for the background of buttons.</td>
  </tr>
  <tr>
    <td>ButtonImageScaleType</td>
    <td>A [ScaleType](../reference/engine/enums/ScaleType.md) enum for button image scaling.</td>
  </tr>
  <tr>
    <td>ButtonImageSliceCenter</td>
    <td>A [Rect](../reference/engine/datatypes/Rect.md) specifying the center of a nine-slice image when ButtonImageScaleType is set to [ScaleType.Slice](../reference/engine/enums/ScaleType.md).</td>
  </tr>
</tbody>
</table>

#### Text

<table>
<tbody>
  <tr>
    <td>Font</td>
    <td>A [Font](../reference/engine/enums/Font.md) enum value for the name tag and button text.</td>
  </tr>
  <tr>
    <td>TextColor</td>
    <td>A [Color3](../reference/engine/datatypes/Color3.md) for all text within the ACM.</td>
  </tr>
  <tr>
    <td>TextScale</td>
    <td>A float value to scale the default text sizes of each element.</td>
  </tr>
</tbody>
</table>

#### Various image

<table>
<tbody>
   <tr>
    <td>LeaveMenuImage</td>
    <td>An asset ID of an image for the ACM close button.</td>
  </tr>
  <tr>
    <td>ScrollLeftImage</td>
    <td>An asset ID of an image for the carousel "scroll left" button.</td>
  </tr>
  <tr>
    <td>ScrollRightImage</td>
    <td>A valid asset ID of an image for the carousel "scroll right" button.</td>
  </tr>
</tbody>
</table>

#### Selected character

<table>
<tbody>
  <tr>
    <td>SelectedCharacterIndicator</td>
    <td>The [MeshPart](../reference/engine/classes/MeshPart.md) which floats above a character's head to indicate they are selected.</td>
  </tr>
</tbody>
</table>

#### Size and position

<table>
<tbody>
  <tr>
    <td>Size</td>
    <td>A [UDim2](../reference/engine/datatypes/UDim2.md) for the overall size of the ACM.</td>
  </tr>
  <tr>
    <td>MinSize</td>
    <td>A [Vector2](../reference/engine/datatypes/Vector2.md) specifying the minimum size of the ACM.</td>
  </tr>
  <tr>
    <td>MaxSize</td>
    <td>A [Vector2](../reference/engine/datatypes/Vector2.md) specifying the maximum size of the ACM.</td>
  </tr>
  <tr>
    <td>AspectRatio</td>
    <td>A float value specifying the relative width and height of the ACM.</td>
  </tr>
  <tr>
    <td>AnchorPoint</td>
    <td>The [AnchorPoint](../reference/engine/classes/GuiObject.md) of the ACM.</td>
  </tr>
  <tr>
    <td>OnScreenPosition</td>
    <td>A [UDim2](../reference/engine/datatypes/UDim2.md) specifying the on-screen position of the ACM (the position where it tweens to when opened).</td>
  </tr>
  <tr>
    <td>OffScreenPosition</td>
    <td>A [UDim2](../reference/engine/datatypes/UDim2.md) specifying the off-screen position of the ACM (the position where it tweens from/to when opened/closed).</td>
  </tr>
</tbody>
</table>

### Example customization

The following code sample customizes the ACM theme using some basic parameters:

```lua
local StarterGui = game:GetService("StarterGui")

StarterGui:SetCore("AvatarContextMenuTheme", {
	BackgroundImage = "",
	BackgroundTransparency = 0.5,
	BackgroundColor = Color3.fromRGB(111, 145, 242),
	NameTagColor = Color3.fromRGB(0, 0, 200),
	NameUnderlineColor = Color3.fromRGB(213, 233, 255),
	ButtonFrameColor = Color3.fromRGB(15, 24, 65),
	ButtonFrameTransparency = 0.2,
	ButtonUnderlineColor = Color3.fromRGB(213, 233, 255),
	Font = Enum.Font.SciFi
})
```

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/context-menu/Custom-ACM.png)

Related: [Subject index](../../Indexes/players.md) · [Reference home](../../INDEX.md)
