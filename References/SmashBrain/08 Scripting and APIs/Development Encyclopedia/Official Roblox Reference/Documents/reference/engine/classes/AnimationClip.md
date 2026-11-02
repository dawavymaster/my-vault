---
title: AnimationClip — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/AnimationClip.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnimationClip.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AnimationClip

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnimationClip.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Represents all types of animation data that the Roblox animation system can
consume.


The non-creatable [AnimationClip](AnimationClip.md) instance type represents abstract
animation data that can be fed to the Roblox animation system.
[KeyframeSequence](KeyframeSequence.md) and [CurveAnimation](CurveAnimation.md) are two current instance
types that inherit from [AnimationClip](AnimationClip.md).

There are different ways to represent animation data. To simplify the use of
Roblox's animation system, all such representations are their own instance
types but inherit from the [AnimationClip](AnimationClip.md) instance. Animation clips
published to Roblox via the [Animation Editor](../../../animation/editor.md)
can be loaded into the Roblox Engine using an [Animation](Animation.md) instance.


**Inherits:** [Instance](Instance.md)

**Descendants:** [CurveAnimation](CurveAnimation.md), [KeyframeSequence](KeyframeSequence.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

## Properties

### AnimationClip.Length

The length in seconds of this clip. Returns `0` until the animation has
fully loaded.


The read-only length, in seconds, of this [AnimationClip](AnimationClip.md), computed
from the timing of the underlying animation data (its keyframes or
curves).

Because a clip's animation data may still be downloading when the property
is first accessed, `Length` returns `0` until the animation has fully
loaded. Poll for a non-zero value if you need the duration right away.

[AnimationTrack](AnimationTrack.md) instances load an [AnimationClip](AnimationClip.md) when an
[Animation](Animation.md) is requested via its
[AnimationId](Animation.md), and
[AnimationTrack.Length](AnimationTrack.md) reflects the underlying
[AnimationClip](AnimationClip.md) value.


**Type:** float

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Animation"]

### AnimationClip.Loop

Determines whether the animation stored in this [AnimationClip](AnimationClip.md) is
intended to loop.


Determines whether the animation stored in this [AnimationClip](AnimationClip.md) is
intended to loop. When set to true, the animation will continuously repeat
each time it finishes.

Note that [AnimationTrack](AnimationTrack.md) instances internally load an
[AnimationClip](AnimationClip.md) when an [Animation](Animation.md) is requested via its
[AnimationId](Animation.md), and the
[AnimationTrack.Looped](AnimationTrack.md) property will default to the original
[AnimationClip](AnimationClip.md) value. Note also that this value can be overwritten.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### AnimationClip.Priority

Determines which clip takes priority when multiple animations are playing
simultaneously.


Determines which clip takes priority when multiple animations are playing
simultaneously. Multiple playing animations look to this property to
figure out which [Keyframe](Keyframe.md) poses should be played over one another.

Note that [AnimationTrack](AnimationTrack.md) instances internally load an
[AnimationClip](AnimationClip.md) when an [Animation](Animation.md) is requested via its
[AnimationId](Animation.md), and the
[AnimationTrack.Priority](AnimationTrack.md) property will default to the original
[AnimationClip](AnimationClip.md) value. Note also that this value can be overwritten.


**Code Samples:** ["KeyframeSequence-Instantiation"]

**Type:** AnimationPriority

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#animationclip) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
