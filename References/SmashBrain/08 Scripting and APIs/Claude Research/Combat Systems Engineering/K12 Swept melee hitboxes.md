---
title: K12 Swept melee hitboxes
tags: [research, combat, hitbox, shapecast, luau]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K12 Swept melee hitboxes

**Purpose:** catch fast attacks that would skip over a target between two server frames (dash strikes, carries, flying punches) by sweeping a shape along the path, and cover the cast's blind spots.

## Mechanism

A sweep remembers where the attack point was last step and casts a sphere (or box) from there to where it is now. Anything crossed in between is found. Three blind spots must be handled:
1. **Initial overlap:** casts ignore parts already inside the shape at the start. Fix: an overlap query at the start position first.
2. **First hit only:** a cast stops at the first part. Fix: after a hit, add that character to the exclude list and cast the same segment again until nothing is returned or a cap is reached.
3. **Teleport jumps:** a sweep across a teleport or respawn would hit everything on the line. Fix: skip segments longer than a sane per-step distance.

ClientCast's README describes the same design: points remember last frame's position, each fires once per target per activation, hit characters stop blocking later sweeps, still hitboxes hit nothing, and jumps over 100 studs are not swept.

## Luau sketch (server)

```lua
--!strict
local MAX_STEP = 40 -- studs per server step; above this treat as teleport (ponytail: fixed cap; derive from move speed if needed)

-- Sweeps one segment, returning every new character hit along it.
local function sweepSegment(from: Vector3, to: Vector3, radius: number,
	rp: RaycastParams, op: OverlapParams, seen: { [Model]: boolean }): { Model }
	local hits = {}
	local function take(part: Instance?)
		local m = part and part:FindFirstAncestorOfClass("Model")
		if m and not seen[m] and m:FindFirstChildOfClass("Humanoid") then
			seen[m] = true
			table.insert(hits, m)
			rp:AddToFilter(m)
			return true
		end
		return false
	end
	for _, p in workspace:GetPartBoundsInRadius(from, radius, op) do take(p) end -- blind spot 1
	local delta = to - from
	if delta.Magnitude < 1e-3 or delta.Magnitude > MAX_STEP then return hits end -- blind spot 3
	for _ = 1, 4 do -- blind spot 2, capped
		local r = workspace:Spherecast(from, radius, delta, rp)
		if not r or not take(r.Instance) then break end
	end
	return hits
end
```

`rp` should include fighter hurtboxes only (and exclude the attacker); world geometry is handled by a separate LOS check so a wall ends the strike where design wants.

## Application to Smash Universe

The export's grab code already sweeps with `workspace:Spherecast(r.Position, .75, step, ...)` to stop a drag at walls, and `CombatAssist088.Sweep` exists for projectiles. Use the same helper for:
- Spider-Man's X Haymaker Charge carry and the jump-spin punch (the clip-matched rebuild): sweep the fist attachment path during the dive.
- Flash and Reverse-Flash dash strikes (very long steps; raise `MAX_STEP` per move from move data).
- Any lunge whose speed exceeds roughly the hitbox length times the server frame rate.

## Failure checklist
- Sweep with no start overlap (point-blank misses).
- Hit character not excluded, so the loop hits the same model four times and quits.
- Sweep across a respawn teleport.
- Sweep radius tuned on the attacker's screen, where the victim is drawn in the past.

## Sources
- [WorldRoot: Spherecast, Blockcast, Shapecast](https://create.roblox.com/docs/reference/engine/classes/WorldRoot): read the initial-overlap notes and limits.
- [RaycastParams:AddToFilter](https://create.roblox.com/docs/reference/engine/datatypes/RaycastParams): read.
- [ClientCast README](https://github.com/PysephWasntAvailable/ClientCast): read fully ("How it casts" section).
- [EP44 Swept contacts and the initial overlap blind spot](../../../10%20Optimization%20and%20QA/Studio%20Mastery/Engineering%20and%20Performance/EP44%20Swept%20contacts%20and%20the%20initial%20overlap%20blind%20spot.md): prior offline model.

## Evidence limits
Not run in Roblox; the 4-recast cap and 40-stud teleport cap are untested defaults.

## Next exercise
Fire a 120 stud/s dash through a line of three dummies and confirm three hits, then repeat with the dash starting inside the first dummy.

Related: [K Combat Systems Engineering](INDEX.md) · [K11 Box overlap melee hitbox](K11%20Box%20overlap%20melee%20hitbox.md) · [K17 Projectile hit detection](K17%20Projectile%20hit%20detection.md) · [K15 Hitbox library survey](K15%20Hitbox%20library%20survey.md)
