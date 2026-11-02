---
title: ComputerMovementMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ComputerMovementMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ComputerMovementMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ComputerMovementMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ComputerMovementMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The computer movement type in-use by the client.


Describes the movement control scheme currently active for the local player on
a computer. This value is read from
[UserGameSettings.ComputerMovementMode](../classes/UserGameSettings.md) and reflects the scheme in use
at runtime, whether chosen by the player or enforced by the developer via
[StarterPlayer.DevComputerMovementMode](../classes/StarterPlayer.md).


## Items

### Default

The movement mode has not been explicitly set and behaves identically to
`KeyboardMouse`.


**Value:** 0

### KeyboardMouse

The player moves their character using keyboard keys and steers the camera
with the mouse.


**Value:** 1

### ClickToMove

The player moves their character by clicking a destination in the game
world; the character automatically navigates there and jumps over
surmountable obstacles.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
