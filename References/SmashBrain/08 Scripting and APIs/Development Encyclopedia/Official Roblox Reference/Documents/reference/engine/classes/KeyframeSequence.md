---
title: KeyframeSequence — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/KeyframeSequence.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/KeyframeSequence.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# KeyframeSequence

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/KeyframeSequence.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

This object stores all of the [Keyframes](Keyframe.md) and other data for
the animation.


[KeyframeSequence](KeyframeSequence.md) stores all the [Keyframes](Keyframe.md) for an
[Animation](Animation.md), determines if the animation will
[Loop](KeyframeSequence.md), and determines its
[Priority](KeyframeSequence.md) against other animations. The last
[Keyframe](Keyframe.md) in the sequence, meaning the [Keyframe](Keyframe.md) with the
highest [Time](Keyframe.md) property, determines the length of an
animation.

Although [Priority](KeyframeSequence.md) and
[Loop](KeyframeSequence.md) save the priority and looped animation
settings for the sequence, note that [AnimationTrack](AnimationTrack.md) properties can
eventually overwrite these properties at playback time.

If you want to preview an [Animation](Animation.md) before uploading it to Roblox, you
can generate a temporary hash ID using
[KeyframeSequenceProvider:RegisterKeyframeSequence()](KeyframeSequenceProvider.md) for localized
animation testing.

#### Obtaining Sequences

In some cases you may wish to download the [KeyframeSequence](KeyframeSequence.md)
corresponding to an existing uploaded [Animation](Animation.md). You can use
[AnimationClipProvider:GetAnimationClipAsync()](AnimationClipProvider.md) to download an
animation.


**Inherits:** [AnimationClip](AnimationClip.md)

**Memory Category:** Animation

**Code Samples:** ["Get-KeyframeSequence-Length", "KeyframeSequence-Instantiation"]

## Properties

### KeyframeSequence.AuthoredHipHeight

Contains the hip height of the [Humanoid](Humanoid.md) of the model that was used
to author this [KeyframeSequence](KeyframeSequence.md).


Contains the hip height of the [Humanoid](Humanoid.md) of the model that was used
to author this [KeyframeSequence](KeyframeSequence.md). Default value is `1.35` since
that is the hip height set for a standard R15 character.


**Type:** float

**Tags:** ["Hidden"]

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

## Methods

### KeyframeSequence:AddKeyframe

Adds a [Keyframe](Keyframe.md) to the [KeyframeSequence](KeyframeSequence.md) by parenting it to
the [KeyframeSequence](KeyframeSequence.md).


This method adds a [Keyframe](Keyframe.md) to the [KeyframeSequence](KeyframeSequence.md) by
parenting it to the [KeyframeSequence](KeyframeSequence.md). It is functionally identical
to setting the keyframe's [Instance.Parent](Instance.md) to the
[KeyframeSequence](KeyframeSequence.md).

Note that this method will not error when called with an instance other
than a [Keyframe](Keyframe.md) as the `keyframe` parameter and will parent it
successfully.


**Code Samples:** ["KeyframeSequence-Instantiation"]

**Parameters**

- keyframe (`Instance`): The [Keyframe](Keyframe.md) to be added.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### KeyframeSequence:GetKeyframes

Returns an array that contains all [Keyframes](Keyframe.md) contained in
a [KeyframeSequence](KeyframeSequence.md).


This method returns an array that contains all [Keyframes](Keyframe.md)
that have been added to a [KeyframeSequence](KeyframeSequence.md).


**Code Samples:** ["Get-KeyframeSequence-Length"]

**Returns**

- result (`List<Keyframe>`): An array of [Keyframes](Keyframe.md).


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### KeyframeSequence:RemoveKeyframe

This method removes a [Keyframe](Keyframe.md) from the [KeyframeSequence](KeyframeSequence.md)
by setting its parent to `nil`.


This method removes a [Keyframe](Keyframe.md) from the [KeyframeSequence](KeyframeSequence.md)
by setting its parent to `nil`. It is functionally identical to setting
the keyframe's parent to `nil`.

Note that while this sets the keyframe's parent to `nil`, it does not
destroy it. Provided another reference to the keyframe remains, it can be
re-parented later.

Also note that this method will not error when called with an
[Instance](Instance.md) other than a [Keyframe](Keyframe.md) as the keyframe parameter.


**Code Samples:** ["KeyframeSequence-RemoveKeyframe"]

**Parameters**

- keyframe (`Instance`): The [Keyframe](Keyframe.md) to be removed.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20J-M.md#keyframesequence) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
