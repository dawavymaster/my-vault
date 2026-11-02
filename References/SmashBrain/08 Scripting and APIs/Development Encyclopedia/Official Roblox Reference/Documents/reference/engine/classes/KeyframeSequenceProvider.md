---
title: KeyframeSequenceProvider — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/KeyframeSequenceProvider.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/KeyframeSequenceProvider.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# KeyframeSequenceProvider

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/KeyframeSequenceProvider.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Provides functions to load and preview [KeyframeSequence](KeyframeSequence.md).


The **KeyframeSequenceProvider** service provides functions to load and
preview [KeyframeSequences](KeyframeSequence.md). It includes a number of
functions that are useful when working with [Animations](Animation.md).

A [KeyframeSequence](KeyframeSequence.md) stores a series of [Poses](Pose.md) that encode
the hierarchy and motion of an animation. The animation data Roblox uses in
the playback of an animation, referenced by the [Animation.AnimationId](Animation.md)
property, can be constructed from a [KeyframeSequence](KeyframeSequence.md).
[KeyframeSequences](KeyframeSequence.md) are usually created by the Roblox
[Animation Editor](../../../animation/editor.md) but can be created through
other plugins or even manually.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Deprecation Message:** This service is deprecated and does not support the newer
`Class.AnimationClip`. It's recommended to use `Class.AnimationClipProvider`
instead.


**Memory Category:** Animation

**Code Samples:** ["KeyframeSequenceProvider-RegisterKeyframeSequence"]

## Methods

### KeyframeSequenceProvider:GetAnimations

This function returns an [InventoryPages](InventoryPages.md) object which can be used
to iterate over animations owned by a specific user.


**Code Samples:** ["KeyframeSequenceProvider-GetAnimations"]

**Parameters**

- userId (`User`): The user ID of the user.


**Returns**

- result (`Instance`): An [InventoryPages](InventoryPages.md) of animations.


**Tags:** ["Yields", "Deprecated"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### KeyframeSequenceProvider:GetAnimationsAsync

This function returns an [InventoryPages](InventoryPages.md) object which can be used
to iterate over animations owned by a specific user.


This function returns an [InventoryPages](InventoryPages.md) object which can be used
to iterate over animations owned by a specific user.

This function has a number of potential uses, such as allowing users to
browse and import animations into a custom animation plugin.


**Code Samples:** ["KeyframeSequenceProvider-GetAnimations"]

**Parameters**

- userId (`User`): The user ID of the user.


**Returns**

- result (`Instance`): An [InventoryPages](InventoryPages.md) of animations.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### KeyframeSequenceProvider:GetKeyframeSequence

Returns a [KeyframeSequence](KeyframeSequence.md) from a given asset URL.


Returns a [KeyframeSequence](KeyframeSequence.md) from a given asset URL.


**Parameters**

- assetId (`ContentId`): The content ID of the animation.


**Returns**

- result (`Instance`): The [KeyframeSequence](KeyframeSequence.md) found.


**Tags:** ["Deprecated"]

**Deprecation Message:** This function is deprecated and can lead to the game freezing until the
animation is loaded. Developers are recommended to use
`Class.KeyframeSequenceProvider:GetKeyframeSequenceAsync()` instead.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### KeyframeSequenceProvider:GetKeyframeSequenceAsync

Returns a KeyframeSequence based on the specified assetId asynchronously.


GetKeyframeSequenceAsync returns a [KeyframeSequence](KeyframeSequence.md) based on the
specified assetId. The assetId must correspond to an animation. The
function will yield until the [KeyframeSequence](KeyframeSequence.md) is loaded from the
website. Because this is a webcall it should wrapped in a pcall.


**Code Samples:** ["KeyframeSequenceProvider-GetKeyframeSequenceAsync1"]

**Parameters**

- assetId (`ContentId`): The content ID of the animation.


**Returns**

- result (`Instance`): The [KeyframeSequence](KeyframeSequence.md) found.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### KeyframeSequenceProvider:GetKeyframeSequenceById

Returns a [KeyframeSequence](KeyframeSequence.md) from the supplied assetId.


Returns a [KeyframeSequence](KeyframeSequence.md) from the supplied assetId. Can
optionally cache to reduce unnecessary loading freezes.


**Parameters**

- assetId (`int64`): The content ID of the animation.


- useCache (`boolean`): True if a cached version can be returned.


**Returns**

- result (`Instance`): The [KeyframeSequence](KeyframeSequence.md) found.


**Tags:** ["Deprecated"]

**Deprecation Message:** This function is deprecated and can lead to the game freezing until the
animation is loaded. Developers are recommended to use
`Class.KeyframeSequenceProvider:GetKeyframeSequenceAsync()` instead.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### KeyframeSequenceProvider:RegisterActiveKeyframeSequence

Generates a temporary asset ID from a [KeyframeSequence](KeyframeSequence.md) that can be
used for localized testing of an animation. Generates an _active://_ URL.


Generates a temporary asset ID from a [KeyframeSequence](KeyframeSequence.md) that can be
used for localized testing of an animation.

This function performs the same function to
[KeyframeSequenceProvider:RegisterKeyframeSequence()](KeyframeSequenceProvider.md) however this
function generates an _active://_ URL instead of a hash.

The ID generated can be used in an [Animation.AnimationId](Animation.md) property
for testing.

The asset ID generated by this function is temporary and cannot be used
outside of Studio. Developers wishing to generate an asset ID that can be
used online should upload the [KeyframeSequence](KeyframeSequence.md) to Roblox.


**Code Samples:** ["KeyframeSequenceProvider-RegisterKeyframeSequence"]

**Parameters**

- keyframeSequence (`Instance`): The [KeyframeSequence](KeyframeSequence.md) to be used.


**Returns**

- result (`ContentId`): A temporary asset ID generated for localized animation playback.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### KeyframeSequenceProvider:RegisterKeyframeSequence

Generates a temporary asset ID from a [KeyframeSequence](KeyframeSequence.md) that can be
used for localized testing of an animation. Generates a hash.


Generates a temporary asset ID from a [KeyframeSequence](KeyframeSequence.md) that can be
used for localized testing of an animation.

This function performs the same function to
[KeyframeSequenceProvider:RegisterActiveKeyframeSequence()](KeyframeSequenceProvider.md) however
this function generates a hash instead of an _active://_ URL.

The ID generated can be used for the [Animation.AnimationId](Animation.md)
property to test animations.

The asset ID generated by this function is temporary and cannot be used
outside of Studio. Developers wishing to generate an asset ID that can be
used online should upload the [KeyframeSequence](KeyframeSequence.md) to Roblox.


**Code Samples:** ["KeyframeSequenceProvider-RegisterKeyframeSequence1"]

**Parameters**

- keyframeSequence (`Instance`): The [KeyframeSequence](KeyframeSequence.md) to be used.


**Returns**

- result (`ContentId`): A temporary asset ID generated for localized animation playback.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20J-M.md#keyframesequenceprovider) — 6 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
