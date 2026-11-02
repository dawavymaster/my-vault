---
title: AvatarSettingsHitAndTouchDetectionMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AvatarSettingsHitAndTouchDetectionMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarSettingsHitAndTouchDetectionMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AvatarSettingsHitAndTouchDetectionMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarSettingsHitAndTouchDetectionMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines whether hit detection and spatial queries use the individual body
parts or the single collider when `AvatarCollisionRules.CollisionMode` is
[AvatarSettingsCollisionMode.SingleCollider](AvatarSettingsCollisionMode.md).


Determines whether [BasePart.CanTouch](../classes/BasePart.md) (hit detection) and
[BasePart.CanQuery](../classes/BasePart.md) (spatial queries) are routed to the individual
avatar body parts or to the single collider part. Only takes effect when
`AvatarCollisionRules.CollisionMode` is
[AvatarSettingsCollisionMode.SingleCollider](AvatarSettingsCollisionMode.md); in other collision modes it
is ignored.


## Items

### UseParts

Individual avatar body parts handle `Touched` events and spatial queries
(`CanTouch` and `CanQuery` enabled on body parts) while the single
collider part has `CanTouch` and `CanQuery` disabled. This is the default
value for `AvatarCollisionRules.HitAndTouchDetectionMode`.


**Value:** 0

### UseCollider

The single collider part handles `Touched` events and spatial queries
(`CanTouch` and `CanQuery` enabled on the collider) while all individual
body parts have `CanTouch` and `CanQuery` disabled.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
