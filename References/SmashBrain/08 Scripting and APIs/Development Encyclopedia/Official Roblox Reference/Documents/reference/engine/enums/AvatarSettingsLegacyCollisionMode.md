---
title: AvatarSettingsLegacyCollisionMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AvatarSettingsLegacyCollisionMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarSettingsLegacyCollisionMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AvatarSettingsLegacyCollisionMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarSettingsLegacyCollisionMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines which legacy collision geometry is applied to R15 avatars when
[AvatarSettingsCollisionMode](AvatarSettingsCollisionMode.md) is set to Legacy.


When the avatar collision rules' `CollisionMode` is set to
[Legacy](AvatarSettingsCollisionMode.md), this enum selects which collision
strategy the engine uses for R15 characters. `InnerBoxColliders` replaces each
mesh part's physics data with inner-box geometry derived from the standard R15
scaling model, while `R6Colliders` creates six invisible box parts that
approximate the classic R6 body shape.


## Items

### R6Colliders

Creates six invisible box collider parts welded to R15 limbs to
approximate classic R6 collision geometry. The engine spawns six invisible
[Part](../classes/Part.md) instances (head, torso, left arm, right arm, left leg, right
leg) parented to the character and welded to the corresponding R15 body
parts. All original R15 mesh parts have their [BasePart.CanCollide](../classes/BasePart.md),
[BasePart.CanTouch](../classes/BasePart.md), and [BasePart.CanQuery](../classes/BasePart.md) disabled and are
made massless; only the HumanoidRootPart retains mass so it remains the
physics assembly root.


**Value:** 0

**Tags:** ["Deprecated"]

### InnerBoxColliders

Overrides each R15 mesh part's collision physics with inner-box geometry
derived from the standard R15 scaling model. The engine recalculates every
[MeshPart](../classes/MeshPart.md) in the character with collision data from the default R15
model's bounding dimensions, producing tighter collision volumes that
follow the avatar's proportions without adding extra parts. This is the
default value of `LegacyCollisionMode`.


**Value:** 1

**Tags:** ["Deprecated"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
