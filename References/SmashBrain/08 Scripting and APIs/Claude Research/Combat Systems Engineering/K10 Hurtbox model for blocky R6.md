---
title: K10 Hurtbox model for blocky R6
tags: [research, combat, hitbox, hurtbox, r6]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K10 Hurtbox model for blocky R6

**Purpose:** decide what "the target's body" means for a hit test, so every hero is equally hittable regardless of costume, size or Lantern constructs.

## Mechanism

Fighting games separate **hitboxes** (where an attack can connect) from **hurtboxes** (where a character can be hit); an attack lands when a hitbox overlaps a hurtbox. Hurtboxes are usually simple shapes close to the model, sometimes changed per move (a low attack shrinks the upper hurtbox, an invincible move removes it).

On Roblox there are three practical hurtbox choices:

| Model | What is tested | Pros | Cons |
|---|---|---|---|
| A. Root capsule (math) | Distance from the attack to the HumanoidRootPart, with a height band | Costume-proof, cheap, rewindable from a position history | Ignores limbs and crouch poses |
| B. R6 body parts | Overlap with Head, Torso, arms, legs | Matches the visible blocky body | Animated limbs widen or shrink the target; rewinding needs limb history |
| C. Dedicated hurtbox part | One invisible `CanQuery` box welded to the root, sized per hero | Explicit, per-hero tunable, one part per fighter in queries | Must be kept in sync with scale and crouch |

## Application to Smash Universe

Smash heroes share the blocky R6 body (owner rule 2026-10-24: same body for female heroes too), but costumes add capes, armor shells, wings and mesh hair. The existing `MeleeTargets` already uses model A with scale (`c:GetScale()`) and a 5-stud height band, which is why costumes do not change hittability.

Recommendation:
- Keep **model A** for M1 and fast melee (with rewind history, [K22](K22%20Server%20rewind%20for%20melee.md)).
- Use **model C** for spatial queries from abilities: a `Hurtbox` part per character, about 2 x 5 x 1 studs times scale, `Transparency = 1`, `CanCollide = false`, `CanQuery = true`, `Massless = true`, welded to the root. Include only `Hurtbox` parts in the query params, which also removes cosmetic noise.
- Giants and shrunken heroes (Ant-Man, Godzilla) scale the hurtbox with `GetScale()`.
- Crouch and slide can lower the hurtbox height through one attribute the hit code reads, if design wants low dodges; otherwise leave it.

```lua
local function hurtboxCenter(char: Model, rootPos: Vector3): (Vector3, number, number)
	local s = math.clamp(char:GetScale(), 0.3, 3)
	return rootPos, 1.4 * s, 2.6 * s -- radius, half-height (ponytail: one size for all R6; per-hero table if needed)
end
```

## Failure checklist
- A cape or wing part counted as a hit target.
- Hurtbox not scaled with `GetScale()`.
- Hitbox tests against the attacker's own hurtbox.
- Different heroes with different effective hurtboxes because one costume left `CanQuery` on.

## Sources
- [Infil glossary: Hitbox, Hurtbox](https://glossary.infil.net/): read both definitions.
- Local code: `CombatAssist088.MeleeTargets` (export) for the existing scale and height band.
- [OverlapParams](https://create.roblox.com/docs/reference/engine/datatypes/OverlapParams) and [BasePart.CanQuery](https://create.roblox.com/docs/reference/engine/classes/BasePart).

## Evidence limits
Hurtbox sizes are proposals; no in-game comparison against the visible body was made.

## Next exercise
Show hurtboxes with a debug highlight ([K16](K16%20Hitbox%20debug%20visualizer.md)) on five heroes with bulky costumes and screenshot them from the gameplay camera.

Related: [K Combat Systems Engineering](INDEX.md) · [K11 Box overlap melee hitbox](K11%20Box%20overlap%20melee%20hitbox.md) · [K13 Math cone hit tests](K13%20Math%20cone%20hit%20tests.md) · [Cosmetic parity in competitive readability](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Combat%20design/Cosmetic%20parity%20in%20competitive%20readability.md)
