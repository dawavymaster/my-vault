---
title: HapticEffectType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/HapticEffectType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/HapticEffectType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# HapticEffectType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/HapticEffectType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Enum used alongside [HapticEffect.Type](../classes/HapticEffect.md).


Enum used alongside [HapticEffect.Type](../classes/HapticEffect.md).


## Items

### Custom

Allows for application of a custom haptic waveform through the
[HapticEffect:SetWaveformKeys()](../classes/HapticEffect.md) method.


**Value:** 0

### UIHover

Useful for when a player browses over an object (often a UI object)
without the intention of triggering its action; it can also alert the
player that they have browsed over an interactable object. This effect
type is subtle and does not disrupt the gameplay experience.


**Value:** 1

### UIClick

Useful for when a player has selected an object (often a UI object) with
the intention of triggering its action. This effect type is crisp and it
provides immediate feedback without being overwhelming.


**Value:** 2

### UINotification

Useful for when there is an inbound message that should draw the player's
attention away from their current gameplay and prompt them that the
notification requires immediate attention or action.


**Value:** 3

### GameplayExplosion

Useful to signify a large-scale physics event that triggers impact across
a large portion of a given scene. This effect is high intensity in order
to represent the magnitude of the impact and it lingers for a longer
period of time than `GameplayCollision`.


**Value:** 4

### GameplayCollision

This effect is a large immediate rumble that dies down quickly, useful to
signify a clear and purposeful impact between objects.


**Value:** 5

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
