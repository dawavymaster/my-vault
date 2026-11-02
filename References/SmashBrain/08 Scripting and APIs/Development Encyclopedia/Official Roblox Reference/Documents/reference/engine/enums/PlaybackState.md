---
title: PlaybackState — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/PlaybackState.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PlaybackState.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PlaybackState

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PlaybackState.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the current state of a [Tween](../classes/Tween.md) in its
[Tween.PlaybackState](../classes/Tween.md) property.


Describes the current playback state of a [Tween](../classes/Tween.md), accessible via its
[TweenBase.PlaybackState](../classes/TweenBase.md) property. The state advances through a defined
lifecycle: a newly created tween begins in `Begin`; calling
[TweenBase:Play()](../classes/TweenBase.md) moves it to `Delayed` (when
[TweenInfo.DelayTime](../datatypes/TweenInfo.md) is greater than `0`) or directly to `Playing`;
from `Playing` the tween can be suspended (`Paused`), stopped early
(`Cancelled`), or reach its natural end (`Completed`). The
[TweenBase.Completed](../classes/TweenBase.md) event fires when the state transitions to either
`Completed` or `Cancelled`.


## Items

### Begin

The tween has been created, but has yet to be played. After exiting this
state, the tween never enters it again.


**Value:** 0

### Delayed

The tween is waiting for the duration specified in its
[TweenInfo.DelayTime](../datatypes/TweenInfo.md). After the delay elapses, the tween plays.


**Value:** 1

### Playing

The tween is currently in progress.


**Value:** 2

### Paused

The tween is paused in the middle of playing.


**Value:** 3

### Completed

The tween completed successfully.


**Value:** 4

### Cancelled

The tween was cancelled before completion.


**Value:** 5

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
