---
title: CameraType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/CameraType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CameraType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CameraType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CameraType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the camera behavior mode if using the default PlayerScripts.


The CameraType Enum is used in [Camera.CameraType](../classes/Camera.md) to set the behavior
of the Camera object.

Attach, Watch, Track, and Follow all require a valid
[Camera.CameraSubject](../classes/Camera.md) to work properly.


## Items

### Fixed

Camera is stationary.


**Value:** 0

### Attach

Camera moves with the subject at a fixed offset and will rotate as the
subject rotates.


**Value:** 1

### Watch

Camera is stationary but will rotate to keep the subject in the center of
the screen.


**Value:** 2

### Track

Camera moves with the subject but does not rotate automatically.


**Value:** 3

### Follow

Camera moves with the subject and rotates to keep the subject in the
center.


**Value:** 4

### Custom

Default mode used by Roblox core scripts.


**Value:** 5

### Scriptable

No default behavior. Used when developers need to script custom behavior.


**Value:** 6

### Orbital

The camera has a fixed Y position, but can be rotated around the player.


**Value:** 7

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
