---
title: TweenStatus — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/TweenStatus.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TweenStatus.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TweenStatus

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TweenStatus.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The completion status of a [GuiObject](../classes/GuiObject.md) tween function.


Describes the completion status of a [GuiObject](../classes/GuiObject.md) tween function.

Passed as an argument to the callback function provided to
[GuiObject:TweenPosition()](../classes/GuiObject.md), [GuiObject:TweenSize()](../classes/GuiObject.md), and
[GuiObject:TweenSizeAndPosition()](../classes/GuiObject.md).

Not to be confused for [PlaybackState](PlaybackState.md) which is used with
[TweenService](../classes/TweenService.md).


## Items

### Canceled

The tween was cancelled before completion.


**Value:** 0

### Completed

The Tween has successfully completed.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
