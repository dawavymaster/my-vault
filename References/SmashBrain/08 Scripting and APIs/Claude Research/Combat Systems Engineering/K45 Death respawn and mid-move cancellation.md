---
title: K45 Death respawn and mid-move cancellation
tags: [research, combat, lifecycle, cleanup, luau]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K45 Death respawn and mid-move cancellation

**Purpose:** make every in-flight combat effect (hit windows, delayed callbacks, grabs, projectiles, ownership changes) stop correctly when a fighter dies, respawns, leaves or enters a cinematic.

## Mechanism

Combat code is full of "later" work: `task.delay` hit windows, Heartbeat loops, end-of-stun callbacks, projectiles. When the character dies or the player leaves, that work may run against a destroyed model, a new model, or a different round. Two tools solve it:
- **Generation tokens:** each character spawn increments a number; every deferred job captures it and exits if it changed.
- **Per-activation cleanup lists:** each move collects its connections, created instances and ownership changes in one list (a "janitor"/"maid"); ending the move for any reason runs the list once, continuing even if one cleanup fails.

## Luau sketch

```lua
--!strict
local function newActivation(char: Model)
	local gen = char:GetAttribute("Gen")
	local cleanups: { () -> () } = {}
	local done = false
	local act = {}
	function act.alive(): boolean
		return not done and char.Parent ~= nil and char:GetAttribute("Gen") == gen
	end
	function act.add(fn: () -> ()) table.insert(cleanups, fn) end
	function act.finish()
		if done then return end
		done = true
		for i = #cleanups, 1, -1 do
			local ok, err = pcall(cleanups[i])
			if not ok then warn("cleanup failed:", err) end -- keep going
		end
	end
	local h = char:FindFirstChildOfClass("Humanoid")
	if h then
		local c = h.Died:Connect(act.finish)
		act.add(function() c:Disconnect() end)
	end
	return act
end
```

Every `task.delay` inside a move starts with `if not act.alive() then return end`.

## Application to Smash Universe

- The export guards many callbacks with `alive(c)` and deadline re-checks, which covers death, but not "respawned and alive again" within the same delay. Add a `Gen` attribute on `CharacterAdded` (server) and check it.
- Ownership changes (`SetNetworkOwner(nil)`) and humanoid property changes are prime cleanup items; a missed restore leaves a player frozen or server-owned.
- Round end and map change (`UniverseRounds`) should call `finish()` on all activations.
- Ultimate cutscenes: entering Cinematic closes the attacker's and victim's normal activations.

## Failure checklist
- Delayed hit window lands on a respawned character.
- A cleanup error stops later cleanups (frozen player).
- Projectile from a player who left keeps dealing damage with nil attribution.
- Position history ([K22](K22%20Server%20rewind%20for%20melee.md)) not cleared on respawn.

## Sources
- [EP01 Authority epochs after a predicted impact](../../../10%20Optimization%20and%20QA/Studio%20Mastery/Engineering%20and%20Performance/EP01%20Authority%20epochs%20after%20a%20predicted%20impact.md) and [EP60 Cleanup must continue after one disposer fails](../../../10%20Optimization%20and%20QA/Studio%20Mastery/Engineering%20and%20Performance/EP60%20Cleanup%20must%20continue%20after%20one%20disposer%20fails.md) (prior vault work; read headers).
- [Schedule code](https://create.roblox.com/docs/scripting/scheduler) (read).
- Local export `SpiderCombat.lua` (alive checks in `punch`, knockdown recovery).

## Evidence limits
No live reproduction of a respawn-inside-delay bug was attempted.

## Next exercise
In a test place, kill and instantly respawn a dummy during a 0.5 s delayed hit window and see whether the new body is hit.

Related: [K Combat Systems Engineering](INDEX.md) · [K36 Deadline-based state timers](K36%20Deadline-based%20state%20timers.md) · [Actor generations prevent stale network actions](../../../09%20Physics%20and%20Networking/Development%20Studies/Networking/Actor%20generations%20prevent%20stale%20network%20actions.md)
