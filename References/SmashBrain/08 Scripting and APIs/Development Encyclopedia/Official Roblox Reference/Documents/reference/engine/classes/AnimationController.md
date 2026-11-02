---
title: AnimationController — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/AnimationController.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnimationController.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AnimationController

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnimationController.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Allows animations to be loaded and applied to a character or model in place of
a [Humanoid](Humanoid.md).


An object which allows animations to be loaded and applied to a character or
model in place of a [Humanoid](Humanoid.md). Creates an [Animator](Animator.md) and loads
animations to update [Motor6Ds](Motor6D.md) of said character to react in
the way that is described within the animation asset referenced by an
[Animation](Animation.md) object.

Note that the [LoadAnimation()](AnimationController.md)
method of this class has been deprecated. Instead, you should call
[Animator:LoadAnimation()](Animator.md) directly from an [Animator](Animator.md) which can
be created manually in Studio and directly referenced in scripts. When the
deprecated method is called from an [AnimationController](AnimationController.md), the
controller itself does nothing regarding the animation intended to be loaded,
except to automatically generate an [Animator](Animator.md), onto which the loading
call and animation ID are transferred. In this way, the
[AnimationController](AnimationController.md) can be thought of as nothing more than an empty
shell for a child [Animator](Animator.md) object which handles any actual
functionality regarding animations.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Animation

**Code Samples:** ["AnimationController"]

## Methods

### AnimationController:GetPlayingAnimationTracks

Returns an array of all [AnimationTracks](AnimationTrack.md) that are
currently being played by the [AnimationController](AnimationController.md).


Returns an array of all [AnimationTracks](AnimationTrack.md) that are
currently being played by the [AnimationController](AnimationController.md).

A typical use for this function is stopping currently playing tracks using
[AnimationTrack:Stop()](AnimationTrack.md).

Note this function will not return [AnimationTracks](AnimationTrack.md)
that have loaded but are not playing. If the developer wishes to track
these they will need to index them manually. See below for one example of
how this could be achieved:


**Code Samples:** ["GetPlayingAnimationTracks", "AnimationController-GetPlayingAnimationTracks"]

**Returns**

- result (`Array`): An array of playing [AnimationTracks](AnimationTrack.md).


**Tags:** ["Deprecated"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### AnimationController:LoadAnimation

Loads an [Animation](Animation.md) onto an [AnimationController](AnimationController.md), returning
an [AnimationTrack](AnimationTrack.md) that can be used for playback.


This function loads an [Animation](Animation.md) onto an
[AnimationController](AnimationController.md), returning an [AnimationTrack](AnimationTrack.md) that can
be used for playback.


**Code Samples:** ["AnimationController"]

**Parameters**

- animation (`Animation`): The [Animation](Animation.md) to be used.


**Returns**

- result (`AnimationTrack`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This function is deprecated in favor of using
`Class.Animator:LoadAnimation()` directly (the `Class.Animator` may be
created while editing or at runtime).


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

## Events

### AnimationController.AnimationPlayed

Fires whenever the [AnimationController](AnimationController.md) begins playing an
animation. It returns the [AnimationTrack](AnimationTrack.md) playing.


This event fires whenever the [AnimationController](AnimationController.md) begins playing
an animation. It returns the [AnimationTrack](AnimationTrack.md) playing.

The [AnimationTrack](AnimationTrack.md) can be used to access the animation's playback
functions and events. It will only fire for animations playing on the
specific [AnimationController](AnimationController.md).

See [Humanoid.AnimationPlayed](Humanoid.md) for the [Humanoid](Humanoid.md) variant of
this function.


**Parameters**

- animationTrack (`AnimationTrack`): The [AnimationTrack](AnimationTrack.md) that was played.


**Tags:** ["Deprecated"]

**Security:** None

**Capabilities:** ["Animation"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#animationcontroller) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
