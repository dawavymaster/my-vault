---
title: TeleportMethod — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/TeleportMethod.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TeleportMethod.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TeleportMethod

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TeleportMethod.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Identifies which [TeleportService](../classes/TeleportService.md) API method initiated a teleport.


`TeleportMethod` identifies the [TeleportService](../classes/TeleportService.md) call that initiated a
given teleport. Each enum item corresponds to a specific public
[TeleportService](../classes/TeleportService.md) method.


## Items

### TeleportToSpawnByName

Teleport was initiated by [TeleportService:TeleportToSpawnByName()](../classes/TeleportService.md),
which sends a player to a named [SpawnLocation](../classes/SpawnLocation.md) in a place.


**Value:** 0

### TeleportToPlaceInstance

Teleport was initiated by
[TeleportService:TeleportToPlaceInstance()](../classes/TeleportService.md), which sends a player to
a specific running server instance identified by its `instanceId`.


**Value:** 1

### TeleportToPrivateServer

Teleport was initiated by
[TeleportService:TeleportToPrivateServer()](../classes/TeleportService.md), which sends players to
a reserved server using an access code.


**Value:** 2

### TeleportPartyAsync

Teleport was initiated by [TeleportService:TeleportPartyAsync()](../classes/TeleportService.md),
which sends a group of players to a place together.


**Value:** 3

### TeleportToVIPServer

Teleport was initiated to a VIP (creator-owned private) server; the engine
upgrades the method tag to this value when VIP server credentials are
present at teleport time.


**Value:** 4

### TeleportToInstanceBack

Teleport was initiated by back-navigation, returning a player to a
specific prior place instance.


**Value:** 5

### TeleportUnknown

Fallback value used when the teleport method cannot be determined.


**Value:** 6

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
