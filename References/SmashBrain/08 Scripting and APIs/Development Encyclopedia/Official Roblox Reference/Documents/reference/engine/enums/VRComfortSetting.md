---
title: VRComfortSetting — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/VRComfortSetting.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/VRComfortSetting.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# VRComfortSetting

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/VRComfortSetting.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Named presets for VR comfort assists such as vignette, smooth rotation, and
third-person follow camera.


Named presets for VR comfort assists. `Comfort`, `Normal`, and `Expert` are
fixed combinations of vignette, smooth rotation, and third-person follow
camera. `Custom` is not a fixed combination: it lets those assists be
configured independently. The [UserGameSettings](../classes/UserGameSettings.md) property that stores
this value is RobloxScript-secured and hidden from the Properties window.


## Items

### Comfort

Most restrictive comfort preset: enables vignette, disables smooth
rotation, and disables the third-person follow camera.


**Value:** 0

### Normal

Default balanced preset: enables vignette and third-person follow camera
while keeping smooth rotation disabled.


**Value:** 1

### Expert

Least restrictive comfort preset: disables vignette and enables both
smooth rotation and the third-person follow camera.


**Value:** 2

### Custom

Lets vignette, smooth rotation, and third-person follow camera be
configured independently rather than as a fixed preset.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
