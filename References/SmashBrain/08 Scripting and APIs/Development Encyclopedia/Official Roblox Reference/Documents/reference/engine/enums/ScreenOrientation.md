---
title: ScreenOrientation — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ScreenOrientation.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ScreenOrientation.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ScreenOrientation

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ScreenOrientation.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The preference of in-game screen orientation on hand-held devices.


Indicates what orientation the game prefers to be played on mobile devices.


## Items

### LandscapeLeft

A preference where the game is displayed landscape (horizontally) with the
bottom of the device on the left side of the screen.


**Value:** 0

### LandscapeRight

A preference where the game is displayed landscape (horizontally) with the
bottom of the device on the right side of the screen.


**Value:** 1

### LandscapeSensor

A preference where the game is displayed landscape (horizontally) with the
bottom of the device on the left of right side of the screen depending on
the device's orientation (the sensor determines which side allows for the
game to be displayed right-side-up).


**Value:** 2

### Portrait

A preference where the game is displayed portrait (vertically) with the
bottom of the device on the bottom of the screen.


**Value:** 3

### Sensor

A preference where the game is displayed depending on the best match to
the device's current orientation - either landscape (left/right) or
portrait.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
