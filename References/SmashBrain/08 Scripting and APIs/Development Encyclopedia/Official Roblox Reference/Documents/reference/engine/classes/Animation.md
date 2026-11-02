---
title: Animation — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Animation.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Animation.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Animation

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Animation.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

References an animation asset which can be loaded by an
[AnimationController](AnimationController.md).


An object that references an animation asset
([AnimationId](https://create.roblox.com/docs/reference/engine/classes/Animation.md%29) which can be loaded by an
[AnimationController](AnimationController.md).

#### Loading an Animation on Client or Server

In order for [AnimationTracks](AnimationTrack.md) to replicate correctly,
it's important to know when they should be loaded on the client or on the
server:

- If an [Animator](Animator.md) is a descendant of a [Humanoid](Humanoid.md) or
  [AnimationController](AnimationController.md) in a player's [Player.Character](Player.md),
  animations started on that player's client will be replicated to the server
  and other clients.

- If the [Animator](Animator.md) is **not** a descendant of a player character, its
  animations must be loaded and started on the server to replicate.

The [Animator](Animator.md) object must be initially created on the server and
replicated to clients for animation replication to work at all. If an
[Animator](Animator.md) is created locally, then
[AnimationTracks](AnimationTrack.md) loaded with that [Animator](Animator.md) will
not replicate.

See also [Animation Editor](../../../animation/editor.md) and
[Using Animations](../../../animation/using.md) to learn how to create and add
pre-built or custom animations to your game.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Animation

## Properties

### Animation.AnimationContent

A reference to the animation asset associated with this [Animation](Animation.md).


The [Content](../datatypes/Content.md)-typed reference to the animation asset for this
[Animation](Animation.md). It is the underlying storage for
[AnimationId](Animation.md) and accepts animation asset
URIs; setting either property updates the other.

Requires `Animation` security and is not accessible from regular scripts.
For most use cases, use [AnimationId](Animation.md) instead,
which provides unrestricted access to the same animation reference as a
string content ID.


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### Animation.AnimationId

Asset ID of the animation an [Animation](Animation.md) object is referencing.


This property is the asset ID of the animation an [Animation](Animation.md) object
is referencing. Once an animation has been created and uploaded to Roblox,
the ID can be copied from the
[Creator Dashboard](https://create.roblox.com/dashboard/creations?activeTab=Animation).

Note that the animation will need to be loaded onto an
[AnimationTrack](AnimationTrack.md) in order to play it.


**Type:** ContentId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#animation) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
