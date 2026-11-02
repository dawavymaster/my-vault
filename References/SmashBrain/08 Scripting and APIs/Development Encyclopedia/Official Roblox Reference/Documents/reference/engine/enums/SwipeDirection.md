---
title: SwipeDirection — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/SwipeDirection.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SwipeDirection.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SwipeDirection

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SwipeDirection.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The direction that a user is swiping on their touch screen.


The SwipeDirection Enum represents the direction in which a user swipes on a
[UserInputService.TouchEnabled](../classes/UserInputService.md) device.

The [GuiObject.TouchSwipe](../classes/GuiObject.md) and [UserInputService.TouchSwipe](../classes/UserInputService.md)
events pass this enum as an argument.


## Items

### Right

The user swiped right.


**Value:** 0

### Left

The user swiped left.


**Value:** 1

### Up

The user swiped up.


**Value:** 2

### Down

The user swiped down.


**Value:** 3

### None

The user did not swipe in a certain direction.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
