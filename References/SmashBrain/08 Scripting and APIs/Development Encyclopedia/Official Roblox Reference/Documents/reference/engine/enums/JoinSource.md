---
title: JoinSource — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/JoinSource.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/JoinSource.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# JoinSource

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/JoinSource.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Identifies the context in which a player joined an experience via a deeplink.


Identifies the context in which a player joined an experience via a deeplink.
The value is available as the `JoinSource` key in the `GameJoinContext` table
returned by [Player:GetJoinData()](../classes/Player.md). Experiences can inspect this value
on [Players.PlayerAdded](../classes/Players.md) to customize the player's starting state
depending on how they arrived.


## Items

### CreatedItemAttribution

The player joined by following an attribution link for an item created
inside an experience.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
