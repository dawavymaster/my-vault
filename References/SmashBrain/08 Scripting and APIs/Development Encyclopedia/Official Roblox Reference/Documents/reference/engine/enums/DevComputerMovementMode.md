---
title: DevComputerMovementMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/DevComputerMovementMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DevComputerMovementMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DevComputerMovementMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DevComputerMovementMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Sets the movement mode of players who are playing on computers.


Sets the movement mode of players who are playing on computers.


## Items

### UserChoice

Allows players to choose their desired control scheme from the
in-experience menu. This is the default movement mode.


**Value:** 0

### KeyboardMouse

The player's character will be controlled using the keyboard and mouse.


**Value:** 1

### ClickToMove

Players can only move through the experience by clicking a target
location. The player's character will automatically jump when reaching a
surmountable obstacle/gap while moving to the click destination.


**Value:** 2

### Scriptable

Disables all default controls and allows you to script your own control
scheme.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
