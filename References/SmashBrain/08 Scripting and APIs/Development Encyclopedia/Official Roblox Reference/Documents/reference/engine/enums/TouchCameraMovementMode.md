---
title: TouchCameraMovementMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/TouchCameraMovementMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TouchCameraMovementMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TouchCameraMovementMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TouchCameraMovementMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Changes the touch camera movement mode currently in-use by the client using a
TouchEnabled device.


Changes the touch camera movement mode currently in-use by the client using a
TouchEnabled device.


## Items

### Default

Default mode used by Roblox core scripts.


**Value:** 0

### Classic

Default mode used by Roblox core scripts.


**Value:** 1

### Follow

Camera moves with the subject and rotates to keep the subject in the
center.


**Value:** 2

### Orbital

The camera locks at a certain angle. Once it's set, players can rotate the
camera, but it will always maintain a consistent angle to the ground.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
