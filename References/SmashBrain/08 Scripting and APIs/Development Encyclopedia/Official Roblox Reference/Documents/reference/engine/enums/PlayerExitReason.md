---
title: PlayerExitReason — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/PlayerExitReason.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PlayerExitReason.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PlayerExitReason

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PlayerExitReason.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An enum that specifies the reason for **Players.PlayerRemoving** signal.


Second argument in [Players.PlayerRemoving](../classes/Players.md). Helps identify whether a
kick was caused by the Roblox platform or the Creator.


## Items

### Unknown

Catch-all for all other disconnect reasons.


**Value:** 0

### PlatformKick

User was kicked by Roblox systems, such as being blocked while in a
Private Server.


**Value:** 1

### CreatorKick

Creator called **Player:Kick()**


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
