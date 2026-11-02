---
title: TeleportState — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/TeleportState.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TeleportState.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TeleportState

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TeleportState.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines the current teleportation state of a player.


Represents each stage of a player teleport as reported by the
[Player.OnTeleport](../classes/Player.md) event. Scripts connect to [Player.OnTeleport](../classes/Player.md)
to observe state changes throughout the teleport lifecycle and react
accordingly — for example, showing a loading screen when `InProgress` fires or
displaying an error when `Failed` fires.


## Items

### RequestedFromServer

The server has requested that the client teleport.


**Value:** 0

### Started

The client has started attempting to teleport.


**Value:** 1

### WaitingForServer

The client is waiting for the server to respond to the teleport request.


**Value:** 2

### Failed

The teleport failed.


**Value:** 3

### InProgress

The teleport is currently in progress. The player usually disconnects and
teleports to the destination after this.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
