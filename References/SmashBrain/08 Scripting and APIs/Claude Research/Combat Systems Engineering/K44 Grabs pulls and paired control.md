---
title: K44 Grabs pulls and paired control
tags: [research, combat, grabs, physics, luau]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K44 Grabs pulls and paired control

**Purpose:** a safe server pattern for moves that move two characters together (grabs, pulls, carries), within the owner's 0.35 s freeze cap, with guaranteed cleanup.

## Mechanism

A paired move takes temporary authority over both bodies: the server owns both assemblies (so the client cannot fight the motion), disables the victim's own control, moves both along a path that is swept against walls, then restores everything. Throws in fighting games are usually unblockable but can be teched (escaped by a timed input); the owner's rule here is simpler: control returns quickly (freeze at most 0.35 s), while drag/motion may continue.

What the export's pull does (as read): saves `WalkSpeed` and `AutoRotate`, sets `WalkSpeed = 0`, `AutoRotate = false`, `PlatformStand = true`; calls `SetNetworkOwner(nil)` on both roots if allowed; each Heartbeat moves the victim toward the attacker with `CFrame` writes and zero velocity, stopping if a `Spherecast` along the step hits a wall; at the end restores values and returns ownership to automatic.

## Pattern with guaranteed cleanup

```lua
--!strict
local function withPairedControl(attacker: Model, victim: Model, maxFreeze: number, body: () -> ())
	local h = victim:FindFirstChildOfClass("Humanoid")
	local vr = victim:FindFirstChild("HumanoidRootPart") :: BasePart?
	local ar = attacker:FindFirstChild("HumanoidRootPart") :: BasePart?
	if not (h and vr and ar) then return end
	local saved = { ws = h.WalkSpeed, rot = h.AutoRotate }
	local ownV, ownA = vr:CanSetNetworkOwnership(), ar:CanSetNetworkOwnership()
	if ownV then vr:SetNetworkOwner(nil) end
	if ownA then ar:SetNetworkOwner(nil) end
	h.WalkSpeed, h.AutoRotate, h.PlatformStand = 0, false, true
	victim:SetAttribute("HeldUntil", workspace:GetServerTimeNow() + maxFreeze)
	local ok, err = pcall(body) -- body must itself stop at maxFreeze and on death
	if h.Parent then h.WalkSpeed, h.AutoRotate, h.PlatformStand = saved.ws, saved.rot, false end
	if vr.Parent and ownV then vr:SetNetworkOwnershipAuto() end
	if ar.Parent and ownA then ar:SetNetworkOwnershipAuto() end
	if not ok then warn("paired move failed:", err) end
end
```

Cleanup runs even if the body errors. `body` loops with Heartbeat, exits on either character dying, on `HeldUntil` passing, or on a wall hit.

## Application to Smash Universe

- Enforce `maxFreeze <= 0.35` for X/C/V in move data lint ([K58](K58%20Move%20data%20lint%20against%20owner%20rules.md)); only G and the approved Spider-Man X carry may exceed it.
- Saving `WalkSpeed` at grab start is fragile if another system (speed tiers, slows) changes it during the grab; prefer recomputing speed from `SpeedPolicy135` on release.
- Two grabs on one victim at once: the second must be refused while `HeldUntil > now`.
- A grabbed victim must not be hittable by the grabber's own M1 for free extra hitstun beyond the budget ([K37](K37%20Stun%20stacking%20and%20alternation%20locks.md)).

## Failure checklist
- Cleanup skipped when the body errors or yields forever.
- Restoring a stale saved WalkSpeed after a speed buff ended.
- Server CFrame writes on a client-owned victim (the owner client snaps back).
- Grab path not swept (victims pulled through walls).

## Sources
- Local export `SpiderCombat.lua` lines 316-366 (pull) and 406-436 (zip).
- [BasePart:SetNetworkOwner](https://create.roblox.com/docs/reference/engine/classes/BasePart) and [Network ownership](https://create.roblox.com/docs/physics/network-ownership) (read).
- [Humanoid.PlatformStand](https://create.roblox.com/docs/reference/engine/classes/Humanoid) (read).
- [Infil glossary: Throw, Throw Tech](https://glossary.infil.net/) (read).
- [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) 2026-10-17 grab cap.

## Evidence limits
Ownership timing (how fast `SetNetworkOwner(nil)` takes effect for a moving player) not measured.

## Next exercise
In a 2-client test with the 4G preset, grab a sprinting player and record whether the victim snaps or rubber-bands on its own screen during the first 0.2 s.

Related: [K Combat Systems Engineering](INDEX.md) · [K47 Ownership during knockback](K47%20Ownership%20during%20knockback.md) · [L5 Pose ledger - grab and throw](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/L5%20Pose%20ledger%20-%20grab%20and%20throw.md)
