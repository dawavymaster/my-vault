---
title: AnimationPriority — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AnimationPriority.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AnimationPriority.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AnimationPriority

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AnimationPriority.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The AnimationPriority Enum determines how concurrently-playing AnimationTracks
contribute to the final animation.


When multiple [AnimationTracks](../classes/AnimationTrack.md) are played concurrently
by the same [Animator](../classes/Animator.md) and affect the same animated joints, the tracks
are evaluated in order from high to low priority, per joint, while the total
track weight sum remains less than 1.0. When the track weight sum reaches or
exceeds 1.0 for a joint, evaluation stops and no lower-priority tracks will be
evaluated for that joint. [AnimationTracks](../classes/AnimationTrack.md) with the same
priority that are playing concurrently will blend proportional to their track
weights (normalized if the sum exceeds 1).

Higher priority animation will override lower priority ones per joint. The
priority order is:

1. **Action4**
2. **Action3**
3. **Action2**
4. **Action**
5. **Movement**
6. **Idle**
7. **Core**

Roblox's default character animations, including catalog animation bundles,
play at **Core** priority. **Idle** through **Action4** priority are for
developer use.


## Items

### Idle

(6) - Recommended priority for character idle animations.


**Value:** 0

### Movement

(5) - Recommended priority for walk, run, swim, climb, and other
locomotion animations.


**Value:** 1

### Action

(4) - Recommended priority for character actions that must override idle
and locomotion animations.


**Value:** 2

### Action2

(3) - Action2 will override Action.


**Value:** 3

### Action3

(2) - Action3 will override Action2.


**Value:** 4

### Action4

(1) - Action4 is the highest priority available, overriding all other
priority values.


**Value:** 5

### Core

(7) - Lowest priority, intended for use by Roblox default animations and
catalog animation bundles.


**Value:** 1000

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
