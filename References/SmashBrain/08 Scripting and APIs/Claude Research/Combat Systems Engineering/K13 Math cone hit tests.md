---
title: K13 Math cone hit tests
tags: [research, combat, hitbox, luau, math]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K13 Math cone hit tests

**Purpose:** document the "no physics query" hit test that Smash's M1 already uses, show a clean version, and say when it beats a box query.

## Mechanism

Instead of asking the physics engine which parts overlap, loop over the small list of living fighters and test each one's root position with vector math:
- **Height band:** vertical difference within a limit.
- **Reach:** distance along the attacker's flat forward vector between 0 and `reach`.
- **Lane width:** sideways distance within an allowance that can widen with distance (a cone or a trapezoid).
- **Point-blank circle:** anything within a small radius counts even if slightly behind, so hugging the target cannot dodge.
- **Line of sight:** one raycast with fighters excluded.

Benefits: no costume noise, no MaxParts traps, trivially rewindable (test past positions from a history buffer), cheap for 16 fighters, deterministic given positions, and unit-testable without a world ([K60](K60%20Pure%20combat%20core%20for%20unit%20tests.md)).

## Luau sketch (pure function)

```lua
--!strict
export type Cone = { reach: number, halfWidth: number, widenPerStud: number, height: number, closeRadius: number }

-- Pure: no Instances. Returns true if `target` is inside the attacker's strike area.
local function inCone(origin: Vector3, forward: Vector3, target: Vector3, c: Cone, scale: number): boolean
	local d = target - origin
	if math.abs(d.Y) > c.height * scale then return false end
	local flat = Vector3.new(d.X, 0, d.Z)
	if flat.Magnitude <= c.closeRadius * scale then return true end
	local f = Vector3.new(forward.X, 0, forward.Z)
	if f.Magnitude < 1e-3 then return false end
	f = f.Unit
	local along = flat:Dot(f)
	if along <= 0 or along > c.reach * scale then return false end
	local side = (flat - f * along).Magnitude
	return side <= (c.halfWidth + along * c.widenPerStud) * scale
end

-- Self-check (run once in Studio command bar or a test):
local C: Cone = { reach = 7.7, halfWidth = 2.4, widenPerStud = 0.3, height = 5, closeRadius = 2.5 }
assert(inCone(Vector3.zero, Vector3.zAxis * -1, Vector3.new(0, 0, -5), C, 1))
assert(not inCone(Vector3.zero, Vector3.zAxis * -1, Vector3.new(0, 0, 5), C, 1))
assert(inCone(Vector3.zero, Vector3.zAxis * -1, Vector3.new(0, 0, 1), C, 1)) -- point blank behind still hits
```

The numbers mirror the export's `MeleeTargets` (reach 5.9 + 1.8, side allowance 2.4 + 0.3 per stud capped at 4.2, height 5, close radius 2.5).

## Application to Smash Universe

Keep the cone for M1: it is what the owner approved in feel. Improvements worth testing:
- Make the sample set ping-aware instead of fixed ages ([K22](K22%20Server%20rewind%20for%20melee.md)).
- Move the cone numbers into move data so a hero with a long weapon (Kratos, Ichigo) can declare a longer reach without a new function.
- Keep the LOS raycast but use the VFX-safe LOS params from [K09](K09%20Query%20params%20configuration.md).

## Failure checklist
- Forward vector taken from the camera instead of the server root.
- Height band in unscaled studs for giants.
- Testing only the current position while the attacker sees a past one.

## Sources
- Local export `CombatAssist088.MeleeTargets` (read fully).
- [Gambetta: Lag compensation](https://www.gabrielgambetta.com/lag-compensation.html): basis for testing past positions.

## Evidence limits
The self-check asserts were written, not executed.

## Next exercise
Run the three asserts in the Studio command bar of a throwaway place, then add a fourth for a target just outside the lane.

Related: [K Combat Systems Engineering](INDEX.md) · [K10 Hurtbox model for blocky R6](K10%20Hurtbox%20model%20for%20blocky%20R6.md) · [K22 Server rewind for melee](K22%20Server%20rewind%20for%20melee.md) · [K02 Audit of the exported M1 path](K02%20Audit%20of%20the%20exported%20M1%20path.md)
