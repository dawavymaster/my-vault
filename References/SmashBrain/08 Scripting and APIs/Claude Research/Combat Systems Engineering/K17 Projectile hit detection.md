---
title: K17 Projectile hit detection
tags: [research, combat, projectiles, spherecast, luau]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K17 Projectile hit detection

**Purpose:** a server projectile loop that never tunnels, keeps visuals client-side, and gives a fair hit for moving targets.

## Mechanism

A server projectile is a position, a velocity and a radius advanced each step. Each step casts a sphere from the old position along `velocity * dt`. A hit ends (or pierces) the projectile. The visible bolt is a client effect that follows the server's launch data; it never decides hits. Because remote targets are shown slightly in the past, a fast projectile can either be given a small rewind (test against target positions from about one interpolation delay ago) or be given a slightly larger radius ("fat shot").

Roblox's shapecast announcement lists fast projectiles with volume as an intended use. The export already has `CombatAssist088.FatShot` (first enemy within a radius of the shot line before cover) and a stepped Spherecast loop with `dt` clamped to 0.05 s.

## Luau sketch (server)

```lua
--!strict
local RunService = game:GetService("RunService")

local function fly(origin: Vector3, velocity: Vector3, radius: number, maxTime: number,
	rp: RaycastParams, onHit: (RaycastResult) -> boolean)
	local pos, t = origin, 0
	local conn: RBXScriptConnection
	conn = RunService.Heartbeat:Connect(function(dt)
		dt = math.min(dt, 0.05) -- ponytail: clamp hides server hitches; projectile slows instead of skipping
		t += dt
		local step = velocity * dt
		local r = workspace:Spherecast(pos, radius, step, rp)
		if r then
			if onHit(r) then conn:Disconnect() return end
			rp:AddToFilter(r.Instance:FindFirstAncestorOfClass("Model") or r.Instance) -- pierce
		end
		pos += step
		if t >= maxTime then conn:Disconnect() end
	end)
end
```

Start the projectile with a start-position overlap check too (a point-blank shot begins inside the target).

## Application to Smash Universe

- Server launches with `(origin, direction, speed, seed, serverTime)`; clients draw the bolt from that data and advance it by `GetServerTimeNow() - serverTime` so it appears in the right place ([K32](K32%20VFX%20cue%20replication.md)).
- Visual lifetime and hit lifetime are separate (existing vault note). The impact flipbook plays where the server says it hit.
- Non-mesh rule: bolts are Beams, Trails or flipbook billboards on an attachment; only Lantern constructs may be meshes.
- Clamping `dt` slows projectiles during server hitches; that is preferable to tunnelling, but measure hitch frequency first.

## Failure checklist
- Projectile moved by a client-owned physics part (exploitable, ownership-dependent).
- No start overlap check.
- Visual bolt and server bolt using different speeds.
- Projectile list never cleaned when the caster leaves.

## Sources
- [WorldRoot:Spherecast](https://create.roblox.com/docs/reference/engine/classes/WorldRoot) (read).
- [Introducing Shapecasts](https://devforum.roblox.com/t/introducing-shapecasts/2320655) (read; intended uses).
- [Gambetta: Entity interpolation](https://www.gabrielgambetta.com/entity-interpolation.html) and [Lag compensation](https://www.gabrielgambetta.com/lag-compensation.html) (read).
- Local export: `CombatAssist088.FatShot`, `Sweep`; `SpiderCombat` projectile loop near line 703.

## Evidence limits
Not executed; pierce behavior is a sketch.

## Next exercise
Fire 100 test projectiles at a strafing dummy in a throwaway place at 60 and 30 server FPS (use a busy-loop to drop FPS) and count misses.

Related: [K Combat Systems Engineering](INDEX.md) · [K12 Swept melee hitboxes](K12%20Swept%20melee%20hitboxes.md) · [Projectiles with separate visual and hit lifetimes](../../../09%20Physics%20and%20Networking/Development%20Studies/Networking/Projectiles%20with%20separate%20visual%20and%20hit%20lifetimes.md)
