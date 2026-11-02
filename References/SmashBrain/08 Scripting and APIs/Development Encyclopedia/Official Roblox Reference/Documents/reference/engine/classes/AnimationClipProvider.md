---
title: AnimationClipProvider — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/AnimationClipProvider.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnimationClipProvider.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AnimationClipProvider

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnimationClipProvider.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Provides functions to load and preview [AnimationClips](AnimationClip.md).


Provides functions to load and preview [AnimationClips](AnimationClip.md).
It includes a number of functions that are useful when working with an
[Animation](Animation.md).

The [AnimationClipProvider](AnimationClipProvider.md) replaces the deprecated
[KeyframeSequenceProvider](KeyframeSequenceProvider.md) that was used to download `KeyframeSequences`
by content ID.

The AnimationClipProvider has a number of uses.

- Download the [AnimationClip](AnimationClip.md) associated with an animation content ID
  from the Roblox website, regardless of the underlying type of
  [AnimationClip](AnimationClip.md) ([KeyframeSequence](KeyframeSequence.md) or [CurveAnimation](https://create.roblox.com/docs/reference/engine/classes/CurveAnimation.md%29).
- Generate a temporary ID to locally preview an animation.
- Fetch the content IDs of animations owned by a particular user.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Animation

## Methods

### AnimationClipProvider:GetAnimationClip

Returns a [AnimationClip](AnimationClip.md) from a given asset URL.


Returns a [AnimationClip](AnimationClip.md) from a given asset URL.


**Parameters**

- assetId (`ContentId`): The content ID of the animation.


**Returns**

- result (`AnimationClip`): The [AnimationClip](AnimationClip.md) found.


**Tags:** ["Deprecated"]

**Deprecation Message:** This function is deprecated and can lead to the game freezing until the
animation is loaded. Developers are recommended to use
`GetAnimationClipAsync` instead.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### AnimationClipProvider:GetAnimationClipAsync

Returns a [AnimationClip](AnimationClip.md) based on the specified assetId
asynchronously.


Fetches an [AnimationClip](AnimationClip.md) based on the specified assetId. The
assetId must correspond to an animation asset in Roblox. The function will
yield until the [AnimationClip](AnimationClip.md) is loaded from the website and
should be wrapped in a `pcall`.


**Parameters**

- assetId (`ContentId`): The content ID of the animation.


**Returns**

- result (`AnimationClip`): The [AnimationClip](AnimationClip.md) found.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### AnimationClipProvider:GetAnimationClipById

Returns a [AnimationClip](AnimationClip.md) from the supplied assetId.


Returns a [AnimationClip](AnimationClip.md) from the supplied assetId. Can optionally
cache to reduce unnecessary loading freezes.


**Parameters**

- assetId (`int64`): The content ID of the animation.


- useCache (`boolean`): True if a cached version can be returned.


**Returns**

- result (`AnimationClip`): The [AnimationClip](AnimationClip.md) found.


**Tags:** ["Deprecated"]

**Deprecation Message:** This function is deprecated and can lead to the game freezing until the
animation is loaded. Developers are recommended to use
`GetAnimationClipAsync` instead.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### AnimationClipProvider:GetAnimations

This function returns an [InventoryPages](InventoryPages.md) object which can be used
to iterate over animations owned by a specific user.


This function returns an [InventoryPages](InventoryPages.md) object which can be used
to iterate over animations owned by a specific user. It yields until the
first page of results is loaded from the website. The `userId` must be a
positive number; otherwise the call errors.

This function is deprecated. Use
[GetAnimationsAsync](AnimationClipProvider.md)
instead, which behaves identically.


**Parameters**

- userId (`User`): The user ID of the user.


**Returns**

- result (`Instance`): An [InventoryPages](InventoryPages.md) of animations.


**Tags:** ["Yields", "Deprecated"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### AnimationClipProvider:GetAnimationsAsync

This function returns an [InventoryPages](InventoryPages.md) object which can be used
to iterate over animations owned by a specific user.


This function returns an [InventoryPages](InventoryPages.md) object which can be used
to iterate over animations owned by a specific user.

This function has a number of potential uses, such as allowing users to
browse and import animations into a custom animation plugin.


**Parameters**

- userId (`User`): The user ID of the user.


**Returns**

- result (`Instance`): An [InventoryPages](InventoryPages.md) of animations.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### AnimationClipProvider:GetClipEvaluatorAsync

Returns a `ClipEvaluator` for the [AnimationClip](AnimationClip.md) at the given
content ID, loaded asynchronously.


Fetches the [AnimationClip](AnimationClip.md) at the specified `assetId` and returns a
`ClipEvaluator` that wraps it. A `ClipEvaluator` samples the clip at an
arbitrary time to produce an animation pose, so you can read animation
data directly instead of playing it back through an [Animator](Animator.md).

The `assetId` must be an animation asset on Roblox. Yields until the clip
is loaded and should be wrapped in a `pcall`. Loads through the same path
as
[GetAnimationClipAsync](AnimationClipProvider.md),
at the local player animation priority.


**Parameters**

- assetId (`ContentId`): The content ID of the animation to load.


**Returns**

- result (`ClipEvaluator`): A `ClipEvaluator` that can sample the loaded [AnimationClip](AnimationClip.md).


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### AnimationClipProvider:RegisterActiveAnimationClip

Generates a temporary asset ID from a [AnimationClip](AnimationClip.md) that can be
used for localized testing of an animation.


Generates a temporary asset ID from a [AnimationClip](AnimationClip.md) that can be
used for localized testing of an animation. This performs the same
function as
[RegisterAnimationClip()](AnimationClipProvider.md)
but generates an `active://` URL instead of a hash. The generated ID can
be used as an [AnimationId](Animation.md) property for
testing.

The asset ID generated by this function is temporary and cannot be used
outside of Studio. Developers wishing to generate an asset ID that can be
used online should upload the [AnimationClip](AnimationClip.md) to Roblox.


**Parameters**

- animationClip (`AnimationClip`): The [AnimationClip](AnimationClip.md) to be used.


**Returns**

- result (`ContentId`): A temporary asset ID generated for localized animation playback.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### AnimationClipProvider:RegisterAnimationClip

Generates a temporary asset ID from a [AnimationClip](AnimationClip.md) that can be
used for localized testing of an animation. Generates a hash.


Generates a temporary asset ID from a [AnimationClip](AnimationClip.md) that can be
used for localized testing of an animation.

This function performs the same function to
[RegisterActiveAnimationClip](AnimationClipProvider.md)
yet generates a hash instead of an `active://` URL.

The ID generated can be used for the [Animation.AnimationId](Animation.md)
property to test animations.

The asset ID generated by this function is temporary and cannot be used
outside of Studio. Developers wishing to generate an asset ID that can be
used online should upload the [AnimationClip](AnimationClip.md) to Roblox.


**Parameters**

- animationClip (`AnimationClip`): The [AnimationClip](AnimationClip.md) to be used.


**Returns**

- result (`ContentId`): A temporary asset ID generated for localized animation playback.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#animationclipprovider) — 7 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
