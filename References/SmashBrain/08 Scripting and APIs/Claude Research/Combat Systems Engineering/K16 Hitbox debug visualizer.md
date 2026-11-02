---
title: K16 Hitbox debug visualizer
tags: [research, combat, hitbox, debugging, qa]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K16 Hitbox debug visualizer

**Purpose:** make server hitboxes visible during Studio tests so hit complaints ("that should have hit", "I got hit from there?") can be checked against what the server actually tested.

## Mechanism

A visualizer draws each query the server runs as a short-lived transparent shape: boxes for overlaps, a chain of spheres or lines for sweeps, a cone outline for math tests, colored by outcome (red tested, green hit, yellow blocked, purple parried). It must be off by default and impossible to enable from a client in live servers.

Roblox Studio's own tools help: the network-owner overlay colors parts by owner during play tests; the Client/Server toggle lets you view the server's world in a solo test; multi-client simulation shows each client's view side by side.

## Luau sketch (server, Studio only)

```lua
--!strict
local RunService = game:GetService("RunService")
local DEBUG = RunService:IsStudio() and workspace:GetAttribute("HitboxDebug") == true

local function drawBox(cf: CFrame, size: Vector3, color: Color3, life: number?)
	if not DEBUG then return end
	local p = Instance.new("Part")
	p.Anchored, p.CanCollide, p.CanQuery, p.CanTouch = true, false, false, false
	p.CFrame, p.Size, p.Color = cf, size, color
	p.Transparency, p.Material = 0.7, Enum.Material.ForceField
	p.Name = "HitboxDebug"
	p.Parent = workspace
	task.delay(life or 0.4, p.Destroy, p)
end
```

`CanQuery = false` is essential: a debug part that is queryable would become a hit target or block line of sight. Draw on the server so the shape shows where the server tested; view it with the Client/Server toggle or in multi-client tests to compare against each client's picture.

## Application to Smash Universe

- Add one `drawBox`/`drawSphere` helper to `CombatAssist088` behind the Studio check and a workspace attribute, and call it from `MeleeTargets` (draw the cone samples as small spheres at each tested past position) and from every ability hit query.
- For the owner (non-programmer): a single owner-panel toggle in Studio only, with exact click instructions, so he can record clips of hit disputes.
- During [K62](K62%20Network%20condition%20test%20matrix.md) runs, record the attacker client, victim client and server view at once.

## Failure checklist
- Debug parts left queryable or collidable.
- Debug enabled by a replicated attribute in live servers (attackers learn hitbox shapes; harmless but noisy) or by a client remote (never).
- Hundreds of parts per second without cleanup.

## Sources
- [Network ownership](https://create.roblox.com/docs/physics/network-ownership): read "Visualizing ownership".
- [Studio testing modes](https://create.roblox.com/docs/studio/testing-modes): read Client/Server toggle and multi-client simulation.
- [ClientCast README](https://github.com/PysephWasntAvailable/ClientCast): read its debugging section (red sweeps, green hits, fade after one second).

## Evidence limits
Sketch not executed.

## Next exercise
Wire the helper into a copy of `MeleeTargets` and record three M1s from server view and attacker view in a two-client test.

Related: [K Combat Systems Engineering](INDEX.md) · [K61 Automated combat harness in Studio](K61%20Automated%20combat%20harness%20in%20Studio.md) · [A latency laboratory for combat disagreements](../../../09%20Physics%20and%20Networking/Development%20Studies/Networking/A%20latency%20laboratory%20for%20combat%20disagreements.md)
