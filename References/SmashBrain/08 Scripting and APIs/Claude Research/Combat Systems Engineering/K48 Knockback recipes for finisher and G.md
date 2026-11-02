---
title: K48 Knockback recipes for finisher and G
tags: [research, combat, physics, knockback, luau]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K48 Knockback recipes for finisher and G

**Purpose:** two concrete, testable knockback recipes: the M1 finisher push (no knockdown) and a G launch (knockdown allowed), both distance-consistent and cleanly removed.

## Mechanism

Distance consistency comes from holding a velocity for a fixed time rather than giving one kick that friction and the Humanoid's walking control eat differently on ground and in air. `LinearVelocity` holds a velocity with bounded force; in `PerAxis` force-limit mode the vertical axis can be left free so gravity still acts, or included for a launch arc. Distance ≈ speed x hold time on flat ground.

## Recipe A: M1 finisher push (server, victim stays client-owned)

```lua
--!strict
local function finisherPush(victim: Model, away: Vector3, speed: number, hold: number)
	local root = victim:FindFirstChild("HumanoidRootPart") :: BasePart?
	if not root then return end
	local att = root:FindFirstChild("RootAttachment") :: Attachment?
	if not att then
		local a = Instance.new("Attachment")
		a.Name = "RootAttachment"
		a.Parent = root
		att = a
	end
	local flat = Vector3.new(away.X, 0, away.Z)
	if flat.Magnitude < 1e-3 then return end
	local lv = Instance.new("LinearVelocity")
	lv.Name = "FinisherPush"
	lv.Attachment0 = att
	lv.RelativeTo = Enum.ActuatorRelativeTo.World
	lv.ForceLimitMode = Enum.ForceLimitMode.PerAxis
	lv.MaxAxesForce = Vector3.new(4e4, 0, 4e4) * root.AssemblyMass / 10 -- horizontal only; ponytail: mass scale guess, tune
	lv.VectorVelocity = flat.Unit * speed
	lv.Parent = root
	task.delay(hold, function() if lv.Parent then lv:Destroy() end end)
end
-- Starting point to test: speed 26 studs/s, hold 0.15 s -> about 4 studs.
```

The export's finisher added 13 studs/s horizontally and 7 up via a velocity write; the recipe gives the same order of distance with less dependence on ground friction.

## Recipe B: G launch (server-owned for the launch)

1. `SetNetworkOwner(nil)` on the victim root (if allowed); set `PlatformStand = true`; write `KnockdownUntil`.
2. Add a LinearVelocity with all three axes for 0.2 to 0.35 s (the launch arc), then remove it and let gravity finish.
3. Sweep each step toward walls ([K51](K51%20Wall%20and%20ground%20impacts%20during%20launches.md)); on impact remove the mover early.
4. When grounded or when `KnockdownUntil` passes: return ownership to auto, `PlatformStand = false`, play get-up on the owning client.
5. All of it inside one activation with cleanup ([K45](K45%20Death%20respawn%20and%20mid-move%20cancellation.md)).

## Application to Smash Universe

- Recipe A for M1 finishers on every hero (one shared function, numbers in move data).
- Recipe B only for moves flagged `g = true` and `knockdown = true`. The lint rejects knockdown on anything else.
- Heavy heroes: scale by hero weight class from track A ([A33](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/33%20Character%20weight%20classes%20as%20timing%20multipliers.md)) only if the owner wants weight differences in knockback; default equal distance.

## Failure checklist
- LinearVelocity left on after death or round end.
- Vertical axis included in the finisher (turns a push into a launch).
- Mover on a client-owned victim fighting the client's own humanoid (stutter); if that shows up, pair with the client `Push` cue from [K47](K47%20Ownership%20during%20knockback.md).
- Multiple pushes stacking into huge speed (destroy the old `FinisherPush` before adding a new one).

## Sources
- [LinearVelocity guide](https://create.roblox.com/docs/physics/constraints/linear-velocity) and [reference](https://create.roblox.com/docs/reference/engine/classes/LinearVelocity) (read: RelativeTo, ForceLimitMode, MaxAxesForce, VectorVelocity).
- [Mover constraints: legacy conversion](https://create.roblox.com/docs/physics/mover-constraints) (read; PerAxis replaces BodyVelocity MaxForce components).
- Local export finisher values (`Combat.Hit`).
- DevForum knockback thread (lead): client LinearVelocity accepted answer.

## Evidence limits
All numbers are untested starting points; `MaxAxesForce` scale is a guess.

## Next exercise
Measure push distance for Recipe A on flat ground, mid-air and on a slope with three hero sizes; target equal distance within 15%.

Related: [K Combat Systems Engineering](INDEX.md) · [K46 Knockback mover choice](K46%20Knockback%20mover%20choice.md) · [K49 Ragdoll on blocky R6](K49%20Ragdoll%20on%20blocky%20R6.md) · [A20 Knockback knockdown and get-up](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/20%20Knockback%20knockdown%20and%20get-up.md)
