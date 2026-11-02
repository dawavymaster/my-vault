---
title: K18 Area abilities with line of sight
tags: [research, combat, aoe, spatial-query, luau]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K18 Area abilities with line of sight

**Purpose:** a standard server routine for radius attacks (ground slams, shockwaves, G bursts) that respects walls, teams, the lobby and falloff.

## Mechanism

1. Collect candidates with `GetPartBoundsInRadius` (bounding boxes, cheap) or by looping the fighter registry.
2. Map each part to a character once.
3. Check eligibility: alive, enemy, not in lobby, not protected (spawn ForceField, cinematic immunity).
4. Check exact distance from the blast center to the target root (bounds results can be slightly outside).
5. Check line of sight with one raycast from the blast center (slightly raised) to the target, excluding fighters and VFX.
6. Apply falloff and resolve through the shared `Hit` path so block, parry and armor apply.

## Luau sketch (server)

```lua
--!strict
local function blast(center: Vector3, radius: number, attacker: Model,
	los: RaycastParams, hit: (Model, number) -> ())
	local seen: { [Model]: boolean } = {}
	local op = OverlapParams.new()
	op.ExcludeInstances = { attacker }
	for _, part in workspace:GetPartBoundsInRadius(center, radius, op) do
		local m = part:FindFirstAncestorOfClass("Model")
		local root = m and m:FindFirstChild("HumanoidRootPart") :: BasePart?
		if m and root and not seen[m] then
			seen[m] = true
			local d = root.Position - center
			if d.Magnitude <= radius then
				local from = center + Vector3.yAxis * 1.5
				if not workspace:Raycast(from, root.Position - from, los) then
					local falloff = 1 - 0.5 * (d.Magnitude / radius) -- ponytail: linear 100% to 50%; curve per move if design asks
					hit(m, falloff)
				end
			end
		end
	end
end
```

The export's G code (near line 684) already follows this order (radius, distance, LOS raycast, then `Hit`, then knockdown and impulse only for the knockdown-flagged move).

## Application to Smash Universe

- Only G abilities may knock down or stun (owner rule 2026-10-12). The blast function itself never applies control; the move data decides ([K58](K58%20Move%20data%20lint%20against%20owner%20rules.md)).
- Crater or destruction effects go through the existing `DamageEnvironment`/`BlastEnvironment` bindables, not this function.
- Campaign arenas keep their fight lane (local Z = 0); radius checks should still use 3D distance.

## Failure checklist
- AoE hits through walls because LOS was skipped.
- AoE hits lobby players or cinematic-immune fighters.
- Same target hit twice because two of its parts were in range.
- AoE that applies knockdown on an X/C/V.

## Sources
- [WorldRoot: GetPartBoundsInRadius, Raycast](https://create.roblox.com/docs/reference/engine/classes/WorldRoot) (read).
- Local export `SpiderCombat.lua` lines 679-692 (AoE with LOS and knockdown flag).
- [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md): 2026-10-12 G-only knockdown line.

## Evidence limits
Not executed; falloff curve is a placeholder.

## Next exercise
Audit three G abilities for the six steps above and note any missing step.

Related: [K Combat Systems Engineering](INDEX.md) · [K08 Spatial query reference for melee](K08%20Spatial%20query%20reference%20for%20melee.md) · [Projectile cover and line-of-sight rules](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Combat%20design/Projectile%20cover%20and%20line-of-sight%20rules.md)
