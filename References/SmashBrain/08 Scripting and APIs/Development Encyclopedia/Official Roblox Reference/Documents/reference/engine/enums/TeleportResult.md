---
title: TeleportResult — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/TeleportResult.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TeleportResult.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TeleportResult

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TeleportResult.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the result of a teleport.


Describes the result of a teleport.


## Items

### Success

The teleport was successful.


**Value:** 0

### Failure

The teleport failed for an unknown reason.


**Value:** 1

### GameNotFound

The game that this player attempted to teleport to could not be found.


**Value:** 2

### GameEnded

The game that this player attempted to teleport to has ended.


**Value:** 3

### GameFull

The game that this player attempted to teleport to is full.


**Value:** 4

### Unauthorized

The player is not authorized to complete this teleport.


**Value:** 5

### Flooded

Too many teleport requests have been made recently.


**Value:** 6

### IsTeleporting

The player is currently being teleported.


**Value:** 7

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
