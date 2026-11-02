---
title: PlayerCharacterDestroyBehavior — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/PlayerCharacterDestroyBehavior.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PlayerCharacterDestroyBehavior.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PlayerCharacterDestroyBehavior

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PlayerCharacterDestroyBehavior.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls destruction behavior when a player character is removed.


Controls whether the engine automatically calls `Destroy()` on a player's old
character when it is replaced and on the `Player` object when the player
leaves. This enum is used by [Workspace.PlayerCharacterDestroyBehavior](../classes/Workspace.md).


## Items

### Default

Uses the engine-default behavior.


**Value:** 0

### Disabled

Automatic `Destroy()` calls on character replacement and player removal
are disabled.


**Value:** 1

### Enabled

The engine automatically calls `Destroy()` on old characters when they are
replaced (for example, on respawn) and on `Player` objects when players
leave.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
