---
title: K09 Query params configuration
tags: [research, combat, hitbox, spatial-query, roblox]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K09 Query params configuration

**Purpose:** the exact OverlapParams and RaycastParams settings for combat queries, including the newer filter fields, so hitboxes ignore costumes, VFX and lobby props.

## Mechanism

Both parameter types now offer **mixed filtering**: `IncludeInstances` and `ExcludeInstances` can be set at once (include a folder, exclude some children). Exclusion wins if an instance matches both. `IncludeInstances = nil` means "include everything"; `IncludeInstances = {}` means "include nothing". The older `FilterDescendantsInstances` plus `FilterType` still work but are documented as superseded.

Other fields:
- `MaxParts` (overlap): caps returned parts; 0 means unlimited. A cap can silently drop the real target behind costume parts (see [EP45](../../../10%20Optimization%20and%20QA/Studio%20Mastery/Engineering%20and%20Performance/EP45%20Spatial%20candidate%20limits%20without%20invisible%20missed%20targets.md)).
- `Tolerance` (overlap): grows the query volume by 0 to 0.05 studs.
- `RespectCanCollide`: when true, uses `CanCollide` instead of `CanQuery` to decide eligibility.
- `CollisionGroup`: parts in groups that do not collide with this group are ignored.
- `Margin` (casts and raycast): grows the cast shape; a raycast with margin behaves as a sphere cast; the grown size counts toward the size limit.
- `SizeGradient` (casts): scales the shape along the cast, from `1` to `1 + SizeGradient` (from -1 upward). Useful for a punch wave that widens.
- `BruteForceAllSlow`: ignores collision properties; not for live games.
- `BasePart.CanQuery = false` removes a part from all queries, but only takes effect when `CanCollide` is also false.

## Application to Smash Universe

```lua
-- One shared filter for fighter hurtboxes. Built once, refreshed on spawn/despawn.
local fighters = workspace:WaitForChild("Fighters") -- ponytail: assumes characters are parented here; else use a list of characters
local hurtParams = OverlapParams.new()
hurtParams.IncludeInstances = { fighters }

local function paramsExcluding(attacker: Model): OverlapParams
	local p = OverlapParams.new()
	p.IncludeInstances = { fighters }
	p.ExcludeInstances = { attacker }
	return p
end
```

Rules for the costume-heavy roster:
- Cosmetic meshes, capes, Lantern suit pieces, hair and VFX carriers: `CanQuery = false`, `CanCollide = false`, `CanTouch = false`, `Massless = true`. The costume scripts already make many pieces massless; verify `CanQuery`.
- If characters are not in one folder, include the character models themselves (keep a list updated on `CharacterAdded`/`Removing`) rather than querying all of workspace and filtering afterwards.
- For line-of-sight raycasts use a separate params object that **excludes** both fighters and VFX folders and respects `CanCollide`, so a cape or a particle carrier never blocks a hit.
- Reuse params objects; build a fresh one only when the filter list changes.

## Failure checklist
- `IncludeInstances = {}` left empty by mistake (nothing is ever hit).
- `MaxParts` set low on a costume-heavy rig.
- Accessory parts with `CanQuery = true` extending the hurtbox past the body.
- LOS raycast blocked by a non-colliding decorative part because `RespectCanCollide` was false.

## Sources
- [OverlapParams reference](https://create.roblox.com/docs/reference/engine/datatypes/OverlapParams): read every field.
- [RaycastParams reference](https://create.roblox.com/docs/reference/engine/datatypes/RaycastParams): read every field including Margin and SizeGradient.
- [BasePart.CanQuery](https://create.roblox.com/docs/reference/engine/classes/BasePart): read the CanCollide dependency.
- [Collisions guide](https://create.roblox.com/docs/workspace/collisions): skimmed collision filtering.

## Evidence limits
Whether live characters share one parent folder was not checked.

## Next exercise
On a spawned hero with a skin, list every descendant BasePart with `CanQuery == true`; anything that is not a body part is a hurtbox bug.

Related: [K Combat Systems Engineering](INDEX.md) · [K08 Spatial query reference for melee](K08%20Spatial%20query%20reference%20for%20melee.md) · [K10 Hurtbox model for blocky R6](K10%20Hurtbox%20model%20for%20blocky%20R6.md) · [K50 Collision groups for fighters](K50%20Collision%20groups%20for%20fighters.md)
