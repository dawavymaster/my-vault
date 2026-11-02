---
title: FlagStand — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/FlagStand.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/FlagStand.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# FlagStand

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/FlagStand.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The FlagStand object helps you make 'capture the flag' style games.


The [Flag](Flag.md) and [FlagStand](FlagStand.md) objects allow you to make 'Capture the
Flag' style games quickly.


**Inherits:** [Part](Part.md)

**Tags:** ["Deprecated"]

**Deprecation Message:** The FlagStand and Flag are deprecated objects that were used to make 'capture
the flag' style games. Developers are advised to design their own systems
which will be more flexible and reliable.


**Memory Category:** BaseParts

## Properties

### FlagStand.TeamColor

The Team that owns the [FlagStand](FlagStand.md). Corresponds with the TeamColors
in the [Teams](Teams.md) service.


The Team that owns the [FlagStand](FlagStand.md). Corresponds with the TeamColors
in the [Teams](Teams.md) service.

The [Flag](Flag.md) and [FlagStand](FlagStand.md) objects were created to allow
developers to make 'capture the flag' style games quickly.


**Type:** BrickColor

**Deprecation Message:** This property was a part of the now deprecated `Class.Flag` service. It
should not be used in new work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

## Events

### FlagStand.FlagCaptured

Fires when a player bearing an opposing flag, and having the same
[Player.TeamColor](Player.md) as the stand, touches the [FlagStand](FlagStand.md).


This event fires when a player bearing an opposing flag, and having the
same [Player.TeamColor](Player.md) as the stand, touches the [FlagStand](FlagStand.md).

The [Flag](Flag.md) and [FlagStand](FlagStand.md) objects were created to allow
developers to make 'capture the flag' style games quickly.


**Parameters**

- player (`Instance`): 

**Deprecation Message:** This event was a part of the now deprecated `Class.Flag` service. It
should not be used in new work.


**Security:** None

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#flagstand) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
