---
title: K51 Wall and ground impacts during launches
tags: [research, combat, physics, knockback, luau]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K51 Wall and ground impacts during launches

**Purpose:** detect when a launched fighter hits a wall or the ground, so G launches can end cleanly, trigger wall-splat presentation, feed destruction, and never pass through geometry.

## Mechanism

During a server-controlled launch, each step sweeps the victim's body (a sphere about torso size) from the current position along the step. A hit with a steep normal is a wall; a hit with an upward normal is ground. Fighting games use **wall bounce** and **ground bounce** as combo extenders and usually limit them to once per combo; a **wall splat** freezes the victim against the wall briefly. In Smash, the impact matters more for readability and city destruction than for combo extension.

## Luau sketch (server, inside the launch loop)

```lua
--!strict
local function stepLaunch(root: BasePart, velocity: Vector3, dt: number, rp: RaycastParams): (string?, RaycastResult?)
	local step = velocity * dt
	if step.Magnitude < 1e-3 then return nil end
	local hit = workspace:Spherecast(root.Position, 1.2, step, rp)
	if not hit then return nil end
	if hit.Normal.Y > 0.6 then return "Ground", hit end
	if math.abs(hit.Normal.Y) < 0.45 then return "Wall", hit end
	return "Slope", hit
end
```

On "Wall": remove the launch mover, place the root just off the wall (`hit.Position + hit.Normal * 1.3`), fire a `WallImpact` cue with the contact point and normal, and optionally call `BlastEnvironment`/`DamageEnvironment` for destructible city pieces. On "Ground": end the airborne phase and start the knockdown timer.

## Application to Smash Universe

- The export already uses a similar ground test (`Normal.Y > .45` and small vertical speed) and sweeps pulls against walls with `Spherecast`.
- Campaign arenas keep the fight lane at local Z = 0; launches there should be planar.
- Wall impacts are a natural place for non-mesh dust and debris particles at the contact point, oriented by the normal (track D).
- Limit impact damage, if any, to G moves, once per launch.

## Failure checklist
- Launch with no sweep (victim tunnels through thin walls at high speed).
- Wall impact cue without position and normal (clients guess).
- Destruction triggered every frame while pressed against a wall.
- Ground detection by velocity alone (fails on slopes and moving platforms).

## Sources
- [WorldRoot:Spherecast](https://create.roblox.com/docs/reference/engine/classes/WorldRoot) (read).
- [Infil glossary: Wall Bounce, Ground Bounce](https://glossary.infil.net/) (read).
- Local export `SpiderCombat.lua` lines 239-241 (ground test), 337 and 350 (pull sweeps); [Destruction](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Destruction.md) note for the environment API.

## Evidence limits
Normal thresholds are guesses; sphere radius not matched to costume bulk.

## Next exercise
Launch a dummy into a thin wall at 150 studs/s with and without the sweep and count pass-throughs.

Related: [K Combat Systems Engineering](INDEX.md) · [K48 Knockback recipes for finisher and G](K48%20Knockback%20recipes%20for%20finisher%20and%20G.md) · [K12 Swept melee hitboxes](K12%20Swept%20melee%20hitboxes.md)
