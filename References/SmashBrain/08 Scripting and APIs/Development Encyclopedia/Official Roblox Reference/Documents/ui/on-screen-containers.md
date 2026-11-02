---
title: On-screen UI containers — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: ui/on-screen-containers.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/on-screen-containers.md
license: CC-BY-4.0 prose; MIT code samples
---

# On-screen UI containers

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/on-screen-containers.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

import DefaultUI from '../includes/ui/default-ui.md'
import ScreenInsets from '../includes/ui/screen-insets.md'

The [ScreenGui](../reference/engine/classes/ScreenGui.md) container holds [GuiObjects](../reference/engine/classes/GuiObject.md) to display on a player's screen, including [frames](frames.md), [labels](labels.md), [buttons](buttons.md), and more. All on‑screen UI objects and code are stored and changed on the client.



[Upstream media: Example ScreenGui with various GuiObject children, including a Frame, TextLabel, TextBox, and ImageButton.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/ScreenGui-Example.jpg)


For UI containers that hold [GuiObjects](../reference/engine/classes/GuiObject.md) that you want to display **within** the 3D world, such as on the face of a part, see [In-game UI Containers](in-experience-containers.md).





To display a [ScreenGui](../reference/engine/classes/ScreenGui.md) and its child [GuiObjects](../reference/engine/classes/GuiObject.md) to every player who joins the game, place it inside the [StarterGui](../reference/engine/classes/StarterGui.md) container. When a player joins a game and their character first spawns, the [ScreenGui](../reference/engine/classes/ScreenGui.md) and its contents clone into the [PlayerGui](../reference/engine/classes/PlayerGui.md) container for that player, located within the [Players](../reference/engine/classes/Players.md) container.

[Upstream media: Diagram of how a ScreenGui clones from StarterGui to a player](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/StarterGui-To-PlayerGui.png)



By default, [GuiObjects](../reference/engine/classes/GuiObject.md) inside a [ScreenGui](../reference/engine/classes/ScreenGui.md) within [StarterGui](../reference/engine/classes/StarterGui.md) appear as an overlay of the [3D&nbsp;viewport](../studio/ui-overview.md#3d-viewport), simulating their appearance and position in a running game. To hide all such screen overlays, toggle off **GUI&nbsp;overlay** from the [Visualization&nbsp;Options](../studio/ui-overview.md#visualization-options) widget in the upper‑right corner of the 3D viewport.





If [Players.CharacterAutoLoads](../reference/engine/classes/Players.md) is disabled, the contents of [StarterGui](../reference/engine/classes/StarterGui.md) will not be cloned until [Player:LoadCharacterAsync()](../reference/engine/classes/Player.md) is called.



As a game grows in scope, you may require multiple screen interfaces such as a title screen, settings menu, shop interface, and more. In such cases, you can place multiple unique [ScreenGui](../reference/engine/classes/ScreenGui.md) containers inside [StarterGui](../reference/engine/classes/StarterGui.md) and toggle each container's [Enabled](../reference/engine/classes/ScreenGui.md) property depending on whether it should be visible and active (while `false`, contents will not render, process user input, or update in response to changes).

[Upstream media: Explorer hierarchy showing multiple ScreenGui containers, one enabled and the others disabled, in order to control which are visible at a given time.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/ScreenGuis-Enabled.png)

The [Enabled](../reference/engine/classes/ScreenGui.md) property can be initially toggled through the [Properties](../studio/properties.md) window and/or you can set it during playtime from a client‑side script by [accessing](#access-player-ui) the player's [PlayerGui](../reference/engine/classes/PlayerGui.md) and setting it to `true` or `false` for the desired container(s).



When using multiple [ScreenGui](../reference/engine/classes/ScreenGui.md) interfaces, you can layer them by Z‑index through their [DisplayOrder](../reference/engine/classes/ScreenGui.md) property. See [Display Order](#display-order) for more information.



## Container properties

The following properties let you customize the [screen insets](#screen-insets) across multiple devices, the [display order](#display-order) when using multiple screen containers, and more.

### Screen insets

<ScreenInsets components={props.components} />

### Display order

When using multiple [ScreenGui](../reference/engine/classes/ScreenGui.md) interfaces, you can layer them by Z‑index through their [DisplayOrder](../reference/engine/classes/ScreenGui.md) property. For example, to display a modal settings menu on one [ScreenGui](../reference/engine/classes/ScreenGui.md) in front of the game's main user interface on another [ScreenGui](../reference/engine/classes/ScreenGui.md), assign a higher [DisplayOrder](../reference/engine/classes/ScreenGui.md) to the modal's than the underlying interface's.

### Reset on spawn

The [ResetOnSpawn](../reference/engine/classes/ScreenGui.md) boolean property determines if the [ScreenGui](../reference/engine/classes/ScreenGui.md) resets (deletes itself and re‑clones into the player's [PlayerGui](https://create.roblox.com/docs/reference/engine/classes/PlayerGui.md%29) every time the player's character respawns.

<table>
<thead>
  <tr>
    <th>Condition</th>
    <th>Resets</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[ResetOnSpawn](../reference/engine/classes/ScreenGui.md) is `true` (default).</td>
    <td><Chip label="YES" size="small" variant="outlined" color="success" /></td>
  </tr>
	<tr>
    <td>The [ScreenGui](../reference/engine/classes/ScreenGui.md) is an **indirect** descendant of [StarterGui](../reference/engine/classes/StarterGui.md); for example it's placed inside a [Folder](../reference/engine/classes/Folder.md) located within [StarterGui](../reference/engine/classes/StarterGui.md).</td>
    <td><Chip label="YES" size="small" variant="outlined" color="success" /></td>
  </tr>
	<tr>
    <td>[ResetOnSpawn](../reference/engine/classes/ScreenGui.md) is `false` **and** the [ScreenGui](../reference/engine/classes/ScreenGui.md) is a **direct** descendant of [StarterGui](../reference/engine/classes/StarterGui.md).</td>
    <td><Chip label="NO" size="small" variant="outlined" color="warning" /></td>
  </tr>
</tbody>
</table>

## Access player UI

As noted, parenting a [ScreenGui](../reference/engine/classes/ScreenGui.md) to [StarterGui](../reference/engine/classes/StarterGui.md) clones it and its child [GuiObjects](../reference/engine/classes/GuiObject.md) into a player's [PlayerGui](../reference/engine/classes/PlayerGui.md) container when they join the game and their character first spawns.

If you need to control a player's UI container during playtime, for example to show/hide a specific [ScreenGui](../reference/engine/classes/ScreenGui.md) or any of its children, access it as follows from a [LocalScript](../reference/engine/classes/LocalScript.md):

```lua title="LocalScript - Accessing a Player's UI"
local Players = game:GetService("Players")

local player = Players.LocalPlayer
local playerGui = player.PlayerGui

local titleScreen = playerGui:WaitForChild("TitleScreen")
local settingsMenu = playerGui:WaitForChild("SettingsMenu")

titleScreen.Enabled = false  -- Hide title screen
settingsMenu.Enabled = true  -- Show settings menu
```

## Disable default UI

<DefaultUI components={props.components} />

Related: [Subject index](../../Indexes/ui.md) · [Reference home](../../INDEX.md)
