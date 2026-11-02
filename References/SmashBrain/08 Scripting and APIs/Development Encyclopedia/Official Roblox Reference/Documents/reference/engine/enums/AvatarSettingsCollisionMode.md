---
title: AvatarSettingsCollisionMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AvatarSettingsCollisionMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarSettingsCollisionMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AvatarSettingsCollisionMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarSettingsCollisionMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines the collision geometry mode for avatars managed by
`AvatarCollisionRules`.


Determines the collision geometry mode for avatars managed by
`AvatarCollisionRules`. [AvatarSettingsCollisionMode.Default](AvatarSettingsCollisionMode.md) uses each
body part's native collision geometry.
[AvatarSettingsCollisionMode.SingleCollider](AvatarSettingsCollisionMode.md) replaces per-part collision
with a single box collider welded to the HumanoidRootPart.
[AvatarSettingsCollisionMode.Legacy](AvatarSettingsCollisionMode.md) delegates to the
`LegacyCollisionMode` setting.


## Items

### Default

Each body part uses its native collision geometry. The HumanoidRootPart,
UpperTorso, and LowerTorso collide while other parts do not. This is the
default value for `CollisionMode`.


**Value:** 0

### SingleCollider

A single box-shaped collider part replaces all per-part collision. The
collider is welded to the HumanoidRootPart and sized by
`SingleColliderSize` (default 2, 3, 1). All other parts become
non-collidable and massless.


**Value:** 1

### Legacy

Collision geometry is determined by `LegacyCollisionMode`, which selects
either inner-box colliders or R6-style colliders.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
