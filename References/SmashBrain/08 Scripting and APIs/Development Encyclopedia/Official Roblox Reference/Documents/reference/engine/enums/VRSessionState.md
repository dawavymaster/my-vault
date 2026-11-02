---
title: VRSessionState — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/VRSessionState.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/VRSessionState.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# VRSessionState

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/VRSessionState.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The lifecycle state of the active VR session, as reported by the
`VRSessionState` property of [VRService](../classes/VRService.md).


Represents the current state of the VR session managed by [VRService](../classes/VRService.md).
The engine updates `VRSessionState` each frame from the active session.


## Items

### Undefined

The VR session state is unknown or has not yet been established; the
default value of `VRSessionState`.


**Value:** 0

### Idle

The VR headset is connected and ready but is not yet presenting frames to
the user.


**Value:** 1

### Visible

The VR session is rendering frames visible to the user but does not yet
have XR input focus; haptic feedback is available.


**Value:** 2

### Focused

The VR session has full XR input focus and is rendering visible frames;
haptic feedback is available.


**Value:** 3

### Stopping

The VR session is in the process of stopping and will transition to an
inactive state.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
