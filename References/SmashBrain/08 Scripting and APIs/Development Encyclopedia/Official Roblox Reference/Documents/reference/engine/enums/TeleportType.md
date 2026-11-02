---
title: TeleportType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/TeleportType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TeleportType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TeleportType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TeleportType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines the type of teleport destination for a [TeleportService](../classes/TeleportService.md)
teleport call.


Determines the type of teleport destination for a [TeleportService](../classes/TeleportService.md)
teleport call.


## Items

### ToPlace

The teleport destination is a place (no specific instance).


**Value:** 0

### ToInstance

The teleport destination is an instance of a place.


**Value:** 1

### ToReservedServer

The destination of the teleport is a reserved server (a place instance
that is reserved for a select group of players).


**Value:** 2

### ToVIPServer

The teleport destination is a VIP (player-owned private) server instance.


**Value:** 3

### ToInstanceBack

The teleport destination is a previously-visited place instance (back
navigation).


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
