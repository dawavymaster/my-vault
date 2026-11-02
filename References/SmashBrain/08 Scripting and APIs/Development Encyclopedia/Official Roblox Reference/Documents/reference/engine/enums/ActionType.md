---
title: ActionType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ActionType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ActionType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ActionType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ActionType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the outcome of a game action, such as winning, losing, or drawing.


Legacy enum historically used with the player-points and badge-award system to
classify game results. No current engine API property or method accepts or
returns this enum; it remains in the Luau reflection system for backward
compatibility.


## Items

### Nothing

No specific game action occurred.


**Value:** 0

### Pause

The game or round was paused.


**Value:** 1

### Lose

The player lost the game or round.


**Value:** 2

### Draw

The game or round ended in a draw with no winner.


**Value:** 3

### Win

The player won the game or round.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
