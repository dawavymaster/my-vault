---
title: PlayerGui — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/PlayerGui.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PlayerGui.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PlayerGui

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PlayerGui.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A container that holds a player's UI.


The `PlayerGui` container stores objects that create the player's GUI. If a
[ScreenGui](ScreenGui.md) is a descendant of `PlayerGui`, any [GuiObject](GuiObject.md) inside
that [ScreenGui](ScreenGui.md) displays on the player's screen. Any
[LocalScript](LocalScript.md) will also run if it is inserted into a `PlayerGui`.

When a player first joins the experience, their `PlayerGui` is automatically
inserted into their [Player](Player.md) object. When the player's
[Player.Character](Player.md) spawns for the first time, all of the contents of
[StarterGui](StarterGui.md) are automatically copied into the player's `PlayerGui`. If
[StarterGui.ResetPlayerGuiOnSpawn](StarterGui.md) is set to `true`, all the contents of
a player's `PlayerGui` are cleared and replaced with the contents of
[StarterGui](StarterGui.md) every time the player's character respawns.

Note that if [Players.CharacterAutoLoads](Players.md) is set to `false`, the
character won't spawn and [StarterGui](StarterGui.md) contents won't copy over until
[Player:LoadCharacterAsync()](Player.md) is called.

If you need to control a player's UI container during playtime, for example to
show/hide a specific [ScreenGui](ScreenGui.md) or any of its children, access it as
follows from a [LocalScript](LocalScript.md):


**Inherits:** [BasePlayerGui](BasePlayerGui.md)

**Tags:** ["NotCreatable", "PlayerReplicated"]

**Memory Category:** Instances

**Code Samples:** ["PlayerGui-Overview"]

## Properties

### PlayerGui.CurrentScreenOrientation

Describes the player's current screen orientation.


Describes the player's current screen orientation as an
[ScreenOrientation](../enums/ScreenOrientation.md) value. Unlike the writable
[PlayerGui.ScreenOrientation](PlayerGui.md) property, which requests a _preferred_
orientation mode, [PlayerGui.CurrentScreenOrientation](PlayerGui.md) is read-only
and reports the orientation the device is actually displaying, updating as
the player physically rotates a mobile device.


**Type:** ScreenOrientation

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["UI"]

### PlayerGui.ScreenOrientation

Sets the preferred screen orientation mode for this player, if on a mobile
device.


Sets the preferred screen orientation mode for this player when on a
mobile device, expressed as an [ScreenOrientation](../enums/ScreenOrientation.md) value. Changing it
requests that the device lock to, or follow, a particular orientation (for
example [Portrait](../enums/ScreenOrientation.md) or
[LandscapeSensor](https://create.roblox.com/docs/reference/engine/enums/ScreenOrientation.md%29). The orientation the device is
actually displaying is reported separately by the read-only
[PlayerGui.CurrentScreenOrientation](PlayerGui.md) property. This property
defaults to [LandscapeSensor](../enums/ScreenOrientation.md).


**Type:** ScreenOrientation

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### PlayerGui.SelectionImageObject

Overrides the default selection adornment used for gamepads.


Overrides the default selection adornment used for gamepads. For best
results, this should point to a [GuiObject](GuiObject.md).


**Type:** GuiObject

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

## Methods

### PlayerGui:GetTopbarTransparency

Returns the transparency of the Topbar.


Returns the current transparency of the topbar [CoreGui](CoreGui.md), a value in
the range `[0, 1]` where `0` is completely opaque and `1` is completely
transparent. This is the value previously assigned with
[PlayerGui:SetTopbarTransparency()](PlayerGui.md), and it defaults to `0.5`. This
method can only be called from a [LocalScript](LocalScript.md); calling it from a
server script raises an error.


**Code Samples:** ["PlayerGui-GetTopbarTransparency1"]

**Returns**

- result (`float`): The current topbar transparency, a number between 0 (completely
opaque) and 1 (completely transparent).


**Tags:** ["Deprecated"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### PlayerGui:SetTopbarTransparency

Sets the transparency of the top bar.


This method sets the transparency of the top bar [CoreGui](CoreGui.md). A value
of `0` is completely opaque and a value of `1` is completely transparent.
Values outside of the range `[0, 1]` are clamped. The default transparency
of the topbar is `0.5`.

Using the [StarterGui:SetCore()](StarterGui.md) method with the `"TopbarEnabled"`
option allows you to enable/disable the entire topbar and all of its
features (player list, health, etc). By contrast, this method only affects
how the top bar is displayed.


**Code Samples:** ["PlayerGui-SetTopbarTransparency1", "custom-topbar-style"]

**Parameters**

- transparency (`float`): A number between 0 (completely opaque) and 1 (completely transparent).
Values outside this range are clamped.


**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

## Events

### PlayerGui.TopbarTransparencyChangedSignal

Fires when the transparency of the Topbar CoreGui changes.


Fires whenever the transparency of the topbar [CoreGui](CoreGui.md) changes,
such as after a call to [PlayerGui:SetTopbarTransparency()](PlayerGui.md). The
event passes the new transparency as its `transparency` argument, a value
in the range `[0, 1]`. It only fires when the clamped transparency differs
from the previous value, so setting the same value again does not re-fire
it.


**Code Samples:** ["PlayerGui-TopbarTransparencyChangedSignal1"]

**Parameters**

- transparency (`float`): The new topbar transparency after the change, a number between 0
(completely opaque) and 1 (completely transparent).


**Tags:** ["Deprecated"]

**Security:** None

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#playergui) — 6 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
