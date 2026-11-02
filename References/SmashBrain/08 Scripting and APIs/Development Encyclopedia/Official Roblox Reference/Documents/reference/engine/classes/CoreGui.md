---
title: CoreGui — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/CoreGui.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CoreGui.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CoreGui

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CoreGui.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The CoreGui is a service used to store Guis created in-game by Roblox for the
core user interface found in every game (such as the game menu, the
playerlist, the backpack, etc.). It can also be used by [Plugins](Plugin.md)
in Roblox Studio.


The CoreGui is a service used to store Guis created in-game by Roblox for the
core user interface found in every game (such as the game menu, the
playerlist, the backpack, etc.). It can also be used by [Plugins](Plugin.md)
in Roblox Studio.

You can use the [StarterGui:SetCoreGuiEnabled()](StarterGui.md) and
[StarterGui:GetCoreGuiEnabled()](StarterGui.md) methods in a [LocalScript](LocalScript.md) to
enable and disable most elements of the CoreGui. You can also use
[PlayerGui:SetTopbarTransparency()](PlayerGui.md) to set the transparency of the top
bar.


**Inherits:** [BasePlayerGui](BasePlayerGui.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

## Properties

### CoreGui.SelectionImageObject

Overrides the default selection adornment used for gamepad selection in
the CoreGui.


This property is not accessible through scripts but is viewable in the
Properties window. It overrides the default selection adornment used for
gamepad selection across all CoreGui elements.


**Type:** GuiObject

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### CoreGui.Version

The current version of the CoreGui. Every time the CoreGui is majorly
changed, this number is increased.


The current version of the CoreGui. Every time the CoreGui is majorly
changed, this number is increased.


**Type:** int

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#coregui) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
