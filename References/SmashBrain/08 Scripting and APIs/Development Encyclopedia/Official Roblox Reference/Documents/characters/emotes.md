---
title: Emotes — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: characters/emotes.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/characters/emotes.md
license: CC-BY-4.0 prose; MIT code samples
---

# Emotes

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/characters/emotes.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

Emotes are expressive character [animations](../animation/index.md) that are accessible by using chat commands ("/e cheer") or by accessing the **emotes menu** on the top right of any game. All users have access to default emotes, such as **dance**, **point**, and **cheer**. Additional avatar emotes can be purchased and equipped from the [Marketplace](https://www.roblox.com/catalog).

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/avatar-emotes/Avatar-Emotes.mp4)


In your game, you can perform the following emote customizations:

- [Open and close](#open-and-close) a user's emotes menu programmatically.
- [Add or remove](#add-and-remove-emotes) emotes options from a user's menu.
- [Disable](#disable) access to the menu.
- [Play](#play-emotes) an emote, targeting a specific user character.

## Emotes menu

You can open and close a user's emote menu manually, customize the menu to display specific emotes, or disable the menu completely.

### Open and close

To manually open or close a player's emote menu, call [GuiService:SetEmotesMenuOpen()](../reference/engine/classes/GuiService.md) with a boolean value of true or false.

The following code sample will open the emotes menu for the user:

```lua
-- Open the emote Menu
local GuiService = game:GetService("GuiService")
GuiService:SetEmotesMenuOpen(true)
```

If you need to detect whether the emotes menu is open, call [GuiService:GetEmotesMenuOpen()](../reference/engine/classes/GuiService.md). This returns a boolean indicating the menu's current state.

### Add and remove emotes

Customize the emote menu by setting emotes from the catalog and then equipping emotes to a [Humanoid](../reference/engine/classes/Humanoid.md). Set emotes with the [HumanoidDescription:SetEmotes()](../reference/engine/classes/HumanoidDescription.md) method and equip up to 8 emotes to the emotes menu using [HumanoidDescription:SetEquippedEmotes()](../reference/engine/classes/HumanoidDescription.md).

Use the following code sample in a [LocalScript](../reference/engine/classes/LocalScript.md) within the [StarterCharacterScripts](../reference/engine/classes/StarterCharacterScripts.md) folder to set and equip emotes in your game:

```lua
local Players = game:GetService("Players")
local humanoid = Players.LocalPlayer.Character.Humanoid
local humanoidDescription = humanoid.HumanoidDescription

-- Set custom emotes within a table
local emoteTable = {
  ["Hello"] = {3576686446},
  ["Stadium"] = {3360686498},
  ["Tilt"] = {3360692915},
  ["Shrug"] = {3576968026},
  ["Salute"] = {3360689775},
  ["Point"] = {3576823880}
}
humanoidDescription:SetEmotes(emoteTable)

-- Equip emotes in a specific order
local equippedEmotes = {"Hello", "Stadium", "Tilt", "Shrug", "Salute", "Point"}
humanoidDescription:SetEquippedEmotes(equippedEmotes)
```



Key names, such as "Shrug" or "Salute" are customizable and will appear to the player as written. Emotes will also show up in the order they were set, starting at the top of the wheel and continuing clockwise.



### Disable

Disable the emotes menu with [StarterGui:SetCoreGuiEnabled()](../reference/engine/classes/StarterGui.md). Disabling the emotes menu will not prevent emotes from being performed with a chat command.

The following sample code will disable the emotes menu:

```lua
local StarterGui = game:GetService("StarterGui")
StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.EmotesMenu, false)
```

In addition to disabling the menu, you can disable loading of user-owned emotes by setting the [StarterPlayer.UserEmotesEnabled](../reference/engine/classes/StarterPlayer.md) property within **StarterPlayer** ⟩ **Character** to **false**. This specific property can only be set in Studio and cannot be set by scripts.

## Play emotes

To manually play an emote that a character has in its [HumanoidDescription](../reference/engine/classes/HumanoidDescription.md), call [Humanoid:PlayEmote()](../reference/engine/classes/Humanoid.md), passing the string name of the emote. This call will return true to indicate that the emote was played successfully, or false otherwise.

Use the following code sample to play the Shrug emote:

```lua
local Players = game:GetService("Players")
local humanoid = Players.LocalPlayer.Character.Humanoid

humanoid:PlayEmote("Shrug")
```

Related: [Subject index](../../Indexes/characters.md) · [Reference home](../../INDEX.md)
