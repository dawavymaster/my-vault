---
title: include — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: includes/ui/default-ui.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/includes/ui/default-ui.md
license: CC-BY-4.0 prose; MIT code samples
---

# include

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/includes/ui/default-ui.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

All Roblox games include several UI elements that are enabled by default. If you don't need any of these elements or if you want to replace them with your own creations, you can use the [SetCoreGuiEnabled()](../../reference/engine/classes/StarterGui.md) method in a client‑side script with the associated [CoreGuiType](../../reference/engine/enums/CoreGuiType.md) option.

<table>
<thead>
  <tr>
    <th>Default UI</th>
    <th>Associated enum</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>Dynamically updated [Players](../../reference/engine/classes/Players.md) list, commonly used as a [leaderboard](../../players/leaderboards.md).</td>
    <td>[CoreGuiType.PlayerList](../../reference/engine/enums/CoreGuiType.md)</td>
  </tr>
	<tr>
    <td>The character's [Health](../../reference/engine/classes/Humanoid.md) bar. Does not appear if the character's [Humanoid](../../reference/engine/classes/Humanoid.md) is at full health.</td>
    <td>[CoreGuiType.Health](../../reference/engine/enums/CoreGuiType.md)</td>
  </tr>
	<tr>
    <td>The character's [Backpack](../../reference/engine/classes/Backpack.md) which contains [in-game tools](../../players/tools.md). Does not appear if there are no [Tools](../../reference/engine/classes/Tool.md) in the backpack.</td>
    <td>[CoreGuiType.Backpack](../../reference/engine/enums/CoreGuiType.md)</td>
  </tr>
	<tr>
    <td>The [text chat](../../chat/in-experience-text-chat.md) window.</td>
    <td>[CoreGuiType.Chat](../../reference/engine/enums/CoreGuiType.md)</td>
  </tr>
	<tr>
    <td>Popup menu of character [emotes](../../characters/emotes.md).</td>
    <td>[CoreGuiType.EmotesMenu](../../reference/engine/enums/CoreGuiType.md)</td>
  </tr>
	<tr>
    <td>A window displaying a player's perspective or view of their own character. Does not appear unless the player has enabled **Self&nbsp;View** from the Roblox menu.</td>
    <td>[CoreGuiType.SelfView](../../reference/engine/enums/CoreGuiType.md)</td>
  </tr>
	<tr>
    <td>A **capture screenshot** button along the right side of the screen. Does not appear unless the player has enabled **Captures** from the Roblox menu.</td>
    <td>[CoreGuiType.Captures](../../reference/engine/enums/CoreGuiType.md)</td>
  </tr>
  <tr>
    <td>The **Avatar Switcher** allows users to change their platform avatar.</td>
    <td>[CoreGuiType.AvatarSwitcher](../../reference/engine/enums/CoreGuiType.md)</td>
  </tr>
</tbody>
</table>

[Upstream media: Core UI elements in every Roblox game.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/misc/CoreGui-Elements.jpg)

```lua title="Client Script - Disable Default UI Elements"
local StarterGui = game:GetService("StarterGui")

-- Disable default health bar and backpack
StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.Health, false)
StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.Backpack, false)
```

Additionally, devices with touch capabilities include a virtual thumbstick and a jump button by default. If desired, you can hide these elements by setting [GuiService.TouchControlsEnabled](../../reference/engine/classes/GuiService.md) to `false` in a client‑side script.

[Upstream media: UI elements for touch-capable devices in every Roblox game.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/misc/TouchGui-Elements.png)

```lua title="Client Script - Disable Touch Controls"
local GuiService = game:GetService("GuiService")

GuiService.TouchControlsEnabled = false
```

Related: [Subject index](../../../Indexes/includes.md) · [Reference home](../../../INDEX.md)
