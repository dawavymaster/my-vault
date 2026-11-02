---
title: ComputerCameraMovementMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ComputerCameraMovementMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ComputerCameraMovementMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ComputerCameraMovementMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ComputerCameraMovementMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The camera movement mode currently in-use by the client.


The camera movement mode currently in-use by the client.


## Items

### Default

The default camera movement mode is classic.


**Value:** 0

### Classic

Camera tracks the player but will not automatically rotate if the player
walks left or right.


**Value:** 1

### Follow

Camera tracks the player and automatically rotates if the player walks
left or right.


**Value:** 2

### Orbital

The camera has a fixed Y position, but can be rotated around the player.


**Value:** 3

### CameraToggle

The camera toggles between locked and free rotation with the right mouse
button.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
