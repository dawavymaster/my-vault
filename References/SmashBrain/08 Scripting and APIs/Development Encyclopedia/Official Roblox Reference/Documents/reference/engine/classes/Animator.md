---
title: Animator — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Animator.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Animator.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Animator

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Animator.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Responsible for the playback and replication of [Animations](Animation.md).


`Animator` is the main class responsible for the playback and replication of
[Animations](Animation.md). All replication of playing
[AnimationTracks](AnimationTrack.md) is handled through the `Animator`
instance.

See [Animation in Roblox](../../../animation/index.md) to learn how to create and add
pre-built or custom animations to your game.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Properties

### Animator.EvaluationThrottled

Indicates whether animation evaluation was throttled (skipped) this frame
for this [Animator](Animator.md).


A read-only property that indicates whether animation evaluation was
throttled (skipped) on this frame. When `true`, the [Animator](Animator.md)
reused the pose from the previous frame instead of evaluating fresh
animation data.

This property is useful when layering procedural animation on top of
[Transform](AnimationConstraint.md) — if evaluation was
throttled, applying procedural offsets would fight the stale pose and
should be skipped:


**Code Samples:** ["Animator-EvaluationThrottled"]

**Type:** boolean

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** Safe

**Category:** Behavior

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### Animator.PreferLodEnabled

Controls whether animation LOD throttling is allowed for this
[Animator](Animator.md). When set to `false`, animations always evaluate at full
fidelity.


When `true` (the default), the engine may reduce animation evaluation
frequency for remotely-simulated characters based on distance, screen
coverage, and frame budget. When set to `false`, LOD-based throttling is
disabled and this [Animator](Animator.md) always evaluates at full fidelity.

Setting this to `false` is useful for important NPCs or characters that
must always animate smoothly regardless of distance. However, disabling
LOD for many animators simultaneously can impact performance.

Note that this property only controls per-animator LOD throttling. The
workspace-level [Workspace.ClientAnimatorThrottlingMode](Workspace.md) setting can
independently disable or enable throttling for all animators.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

## Methods

### Animator:ApplyJointVelocities

Computes relative velocities between parts and applies them to
[Motor6D.Part1](Motor6D.md).


Given the current set of [AnimationTracks](AnimationTrack.md) playing
and their current times and play speeds, this method computes relative
velocities between the parts and applies them to [Motor6D.Part1](Motor6D.md)
(the part which `Animator` considers the "child" part). These relative
velocity calculations and assignments happen in the order provided.

This method doesn't apply velocities for a given joint if both of the
joint's parts are currently part of the same assembly; for example, if
they are still connected directly or indirectly by motors or welds.

Note that this method doesn't disable or remove the joints for you. You
must disable or otherwise remove the rigid joints from the assembly before
calling this method.

The given [Motor6Ds](Motor6D.md) are not required to be descendants of
the [DataModel](DataModel.md). Removing the joints from the [DataModel](DataModel.md)
before calling this method is supported.


**Parameters**

- motors (`Variant`): An array of [Motor6D](Motor6D.md) instances to compute and apply velocities
for.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### Animator:GetPlayingAnimationTracks

Returns the list of currently active
[AnimationTracks](AnimationTrack.md).


Returns the list of currently active
[AnimationTracks](AnimationTrack.md) on this [Animator](Animator.md). This
includes tracks that are fading out and does **not** depend on
[AnimationTrack.IsPlaying](AnimationTrack.md) being `true`; as a result,
[GetTrackByAnimationId()](Animator.md) may be a
better option to get a specific [AnimationTrack](AnimationTrack.md) by its asset ID.
Fading tracks are automatically stopped and removed from this list once
their blend weight reaches zero.


**Returns**

- result (`Array`): An array of currently active [AnimationTracks](AnimationTrack.md) on
this [Animator](Animator.md), including tracks that are fading out.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

**Simulationaccess:** true

### Animator:GetTrackByAnimationId

Returns an existing [AnimationTrack](AnimationTrack.md) on this [Animator](Animator.md) that
was loaded from an [Animation](Animation.md) with the given animation ID. Unlike
[LoadAnimation()](Animator.md), this method does not
create a new [AnimationTrack](AnimationTrack.md) instance.


Returns an existing [AnimationTrack](AnimationTrack.md) on this [Animator](Animator.md) that
was loaded from an [Animation](Animation.md) with the given animation ID. Unlike
[LoadAnimation()](Animator.md), this method does **not**
create a new [AnimationTrack](AnimationTrack.md) instance; it only looks up a track
that was previously loaded.

If multiple tracks have been loaded for the same animation ID, this method
returns the first match. If no matching track exists, it returns `nil`.


**Code Samples:** ["Animator-GetTrackByAnimationId"]

**Parameters**

- animationId (`ContentId`): The asset ID of the [Animation](Animation.md) whose loaded track should be
retrieved.


**Returns**

- result (`AnimationTrack?`): The first [AnimationTrack](AnimationTrack.md) on this `Animator` that was loaded
from the given animation ID, or `nil` if none has been loaded.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

**Simulationaccess:** true

### Animator:LoadAnimation

Loads an [Animation](Animation.md) onto an `Animator`, returning an
[AnimationTrack](AnimationTrack.md).


This method loads the given [Animation](Animation.md) onto this `Animator`,
returning a playable [AnimationTrack](AnimationTrack.md). When called on an `Animator`
within models that the client has network ownership of, for example the
local player's character or from [BasePart:SetNetworkOwner()](BasePart.md), this
method also loads the animation for the server as well.

Note that the `Animator` must be in the [Workspace](Workspace.md) before making a
call to `LoadAnimation()` or else it will be unable to retrieve the
[AnimationClipProvider](AnimationClipProvider.md) service and throw an error.

#### Warning

Do **not** use `LoadAnimation()` in an attempt to retrieve an existing
track. Calling `LoadAnimation()` always creates a **new**
[AnimationTrack](AnimationTrack.md) instance which may impact game performance if
overused. Instead, use
[GetTrackByAnimationId()](Animator.md) when you
need to look up a track that was already loaded.

#### Loading an Animation on Client or Server

In order for [AnimationTracks](AnimationTrack.md) to replicate
correctly, it's important to know when they should be loaded on the client
or on the server:

- If an `Animator` is a descendant of a [Humanoid](Humanoid.md) or
  [AnimationController](AnimationController.md) in a player's [Player.Character](Player.md),
  animations started on that player's client will be replicated to the
  server and other clients.

- If the `Animator` is **not** a descendant of a player character, its
  animations must be loaded and started on the server to replicate.

The `Animator` object must be initially created on the server and
replicated to clients for animation replication to work at all. If an
`Animator` is created locally, then [AnimationTracks](AnimationTrack.md)
loaded with that `Animator` will not replicate.


**Parameters**

- animation (`Animation`): The [Animation](Animation.md) to be used.


**Returns**

- result (`AnimationTrack`): A new [AnimationTrack](AnimationTrack.md) linked to the given [Animation](Animation.md).


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

**Simulationaccess:** true

### Animator:StepAnimations

Increments the [AnimationTrack.TimePosition](AnimationTrack.md) of all playing
[AnimationTracks](AnimationTrack.md) that are loaded onto the
`Animator`, applying the offsets to the model associated with the
`Animator`. For use in the command bar or by plugins only.


Increments the [AnimationTrack.TimePosition](AnimationTrack.md) of all playing
[AnimationTracks](AnimationTrack.md) that are loaded onto the
`Animator`, applying the offsets to the model associated with the
`Animator`. For use in the command bar or by plugins only.

The `deltaTime` parameter determines the number of seconds to increment on
the animation's progress. Typically this method will be called in a loop
to preview the length of an animation (see example).

Note that once animations have stopped playing, the model's joints will
need to be manually reset to their original positions (see example).

#### Access

This method requires Plugin-level security. It can only be called from the
Studio command bar or from a [Plugin](Plugin.md). Regular [Script](Script.md) and
[LocalScript](LocalScript.md) instances cannot call this method.


**Code Samples:** ["Animator-StepAnimations"]

**Parameters**

- deltaTime (`float`): The amount of time in seconds animation playback is to be incremented.
by.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation", "PluginOrOpenCloud"]

## Events

### Animator.AnimationPlayed

Fires when the `Animator` starts playing an [AnimationTrack](AnimationTrack.md).


Fires for all [AnimationTrack:Play()](AnimationTrack.md) calls on
[AnimationTracks](AnimationTrack.md) created and owned by the
`Animator`.


**Parameters**

- animationTrack (`AnimationTrack`): The [AnimationTrack](AnimationTrack.md) that began playing.


**Security:** None

**Capabilities:** ["Animation"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#animator) — 8 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
