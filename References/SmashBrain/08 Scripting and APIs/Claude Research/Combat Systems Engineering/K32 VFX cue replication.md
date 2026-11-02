---
title: K32 VFX cue replication
tags: [research, combat, vfx, networking, luau]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K32 VFX cue replication

**Purpose:** a single pattern for sending combat visuals to clients: the server sends a small cue, each client builds the non-mesh effect locally, culls by distance, and skips stale cues.

## Mechanism

Effects are presentation; replicating particle instances from the server costs bandwidth and arrives late. The server sends **what happened** (`kind`, `moveKey`, `attacker`, `target`, `activationId`, `serverTime`, optional `seed` and contact position) and each client decides **how it looks**, using its own budget. A cue carries its server time so a client can (a) skip it when too old, (b) fast-forward a long effect to the right phase, (c) drop duplicates by `activationId`.

The engine has no ordering between this remote and attribute changes ([K27](K27%20Remote%20delivery%20guarantees.md)); cues must be self-contained (carry the contact position rather than reading a target attribute that may not have arrived).

## Luau sketch (client)

```lua
--!strict
local seen: { [number]: boolean } = {}
local MAX_DIST = 220 -- studs; ponytail: one cull radius, per-kind if a G needs map-wide visibility
FX.OnClientEvent:Connect(function(cue)
	if type(cue) ~= "table" or type(cue.id) ~= "number" or seen[cue.id] then return end
	seen[cue.id] = true
	task.delay(5, function() seen[cue.id] = nil end)
	local age = workspace:GetServerTimeNow() - (cue.t or 0)
	local def = MoveFX[cue.move]
	if not def or age > def.maxAge then return end
	local cam = workspace.CurrentCamera
	if cue.pos and (cue.pos - cam.CFrame.Position).Magnitude > MAX_DIST and not def.global then return end
	def.play(cue, age) -- builds ParticleEmitters/Beams/Trails at the right attachment; fast-forwards by age
end)
```

## Application to Smash Universe

- Existing: `SpiderCombat.FX` fires `("Hit", target, attacker, dealt)`, `("Block", ...)`, `("Parry", ...)`, `("Slam", ...)`; `CombatFX090` bounds effects by distance, age and an instance budget. Add `serverTime` and an id to each cue, and let `CombatFX090` drop by age.
- Non-mesh rule: every combat effect is ParticleEmitters, Beams, Trails or flipbooks with real origins and directions; only Green Lantern constructs may be meshes (owner rule 2026-10-16/17).
- Random spreads that matter to gameplay (danger zones) use `Random.new(cue.seed)` so all clients match ([K56](K56%20Determinism%20limits%20on%20Roblox.md)).
- The victim's own client always plays its hit reaction regardless of distance culling.

## Failure checklist
- Server creating and parenting particle instances for every hit.
- Cue without time: late arrivals replay old impacts (see [EP24](../../../10%20Optimization%20and%20QA/Studio%20Mastery/Engineering%20and%20Performance/EP24%20Late%20assets%20must%20not%20replay%20missed%20impacts.md)).
- Effect reading the target's attribute that has not replicated yet.
- Mesh-based hit sparks on non-Lantern heroes.

## Sources
- [Remote events guide](https://create.roblox.com/docs/scripting/events/remote) and [Attributes replication order](https://create.roblox.com/docs/scripting/attributes) (read).
- [Server authority techniques: sounds and effects](https://create.roblox.com/docs/projects/server-authority/techniques) (read).
- [Code map](../../SMASH%20Production/Code%20map.md): CombatFX090, FX135Client, VFXClient181 descriptions; [VFX pipeline](../../../03%20VFX/SMASH%20Production/VFX%20pipeline.md).

## Evidence limits
Cue payload shape is a proposal; `CombatFX090` source not read in this session.

## Next exercise
Add `t` and `id` to the M1 Hit cue in a copy and log stale-cue drops under the 3G preset.

Related: [K Combat Systems Engineering](INDEX.md) · [K05 Instance stitching and predicted effects](K05%20Instance%20stitching%20and%20predicted%20effects.md) · [D Nonmesh VFX Craft](../../../03%20VFX/Claude%20Research/Nonmesh%20VFX%20Craft/INDEX.md)
