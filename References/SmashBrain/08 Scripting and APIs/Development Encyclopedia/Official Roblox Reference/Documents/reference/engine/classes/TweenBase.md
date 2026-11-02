---
title: TweenBase — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/TweenBase.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TweenBase.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TweenBase

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TweenBase.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Abstract base class for in-between interpolation handlers. [Tween](Tween.md)
inherits from [TweenBase](TweenBase.md).


Abstract base class for in-between interpolation handlers; parent class of
[Tween](Tween.md).


**Inherits:** [Instance](Instance.md)

**Descendants:** [Tween](Tween.md)

**Tags:** ["NotCreatable", "NotBrowsable"]

**Memory Category:** Instances

## Properties

### TweenBase.PlaybackState

Read-only property that shows the current state for the [Tween](Tween.md)
animation.


Read-only property that shows the current stage for the [Tween](Tween.md)
animation. See [PlaybackState](../enums/PlaybackState.md) for descriptions of each state. Change
using functions like [Tween:Play()](Tween.md).


**Code Samples:** ["Tween-PlaybackState"]

**Type:** PlaybackState

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": false, "can_save": true}

## Methods

### TweenBase:Cancel

Halts playback and resets the tween variables. If you then call
[TweenBase:Play()](TweenBase.md), the properties of the tween resume interpolating
towards their destination, but take the full length of the animation to do
so.


Halts playback of a [Tween](Tween.md) and resets the tween variables.

Only resets the tween variables, not the properties being changed by the
tween. If you cancel a tween halfway through its animation, the properties
do not reset to their original values. Differs from
[TweenBase:Pause()](TweenBase.md) in that once resumed, it takes the full duration
of the tween to complete the animation.


**Code Samples:** ["Tween-Cancel"]

**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

### TweenBase:Pause

Halts playback of the tween. Doesn't reset its progress variables, meaning
that if you call [TweenBase:Play()](TweenBase.md), the tween resumes playback from
the moment it was paused.


Halts playback of the tween. Doesn't reset its progress variables, meaning
that if you call [TweenBase:Play()](TweenBase.md), the tween resumes playback from
the moment it was paused.

If you want to reset the progress variables of the tween, use
[TweenBase:Cancel()](TweenBase.md).

You can only pause tweens that are in the
[PlaybackState](TweenBase.md) of
` PlaybackState.Playing`; tweens in other states won't pause. If a
tween is in a different [PlaybackState](TweenBase.md) such
as ` PlaybackState.Delayed` (as a result of its
[TweenInfo.DelayTime](../datatypes/TweenInfo.md) being greater than 0), attempting to pause
the tween will fail and the tween will play following its specified delay
time.


**Code Samples:** ["Tween-Pausing"]

**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

### TweenBase:Play

Starts playback of a tween. Note that if playback has already started,
calling `Play()` has no effect unless the tween has finished or is stopped
(either by [TweenBase:Cancel()](TweenBase.md) or [TweenBase:Pause()](https://create.roblox.com/docs/reference/engine/classes/TweenBase.md%29).


Starts playback of a tween. Note that if playback has already started,
calling `Play()` has no effect unless the tween has finished or is stopped
(either by [TweenBase:Cancel()](TweenBase.md) or [TweenBase:Pause()](https://create.roblox.com/docs/reference/engine/classes/TweenBase.md%29).

Multiple tweens can be played on the same object at the same time, but
they must not animate the same property. If two tweens attempt to modify
the same property, the initial tween is cancelled and overwritten by the
most recent tween (see examples).


**Code Samples:** ["Tween-Creation", "Tween-Conflict"]

**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

## Events

### TweenBase.Completed

Fires when the tween finishes playing or when stopped with
[TweenBase:Cancel()](TweenBase.md).


Fires when the tween finishes playing or when stopped with
[TweenBase:Cancel()](TweenBase.md).

Passes the [PlaybackState](../enums/PlaybackState.md) of the tween to any connected functions to
give an indication of why the tween ended. Note that calling
[TweenBase:Pause()](TweenBase.md) does not fire the `Completed` event.


**Code Samples:** ["Tween-Completed", "Tween-Conflict", "Tween-Completed-2"]

**Parameters**

- playbackState (`PlaybackState`): The [PlaybackState](../enums/PlaybackState.md) of the tween upon completion.


**Security:** None

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#tweenbase) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
