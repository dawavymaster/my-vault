---
title: K36 Deadline-based state timers
tags: [research, combat, state-machine, timers, luau]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K36 Deadline-based state timers

**Purpose:** explain why combat states should be stored as "ends at server time T" and how to avoid the classic stale-callback bugs of `task.delay` timers.

## Mechanism

Two ways to time a stun:
- **Callback timer:** set `stunned = true`, then `task.delay(0.3, function() stunned = false end)`. If a second stun lands at 0.2 s, the first callback still clears the flag at 0.3 s and cuts the second stun short. Respawn, cancel and parry all need extra bookkeeping to defuse old callbacks.
- **Deadline:** set `StunnedUntil = max(StunnedUntil, now + 0.3)`. Anyone asks "is now < StunnedUntil?". Overlaps merge naturally, nothing needs cancelling, clients can display the remaining time, and the state survives being logged and replayed.

`task.delay` resumes on a Heartbeat after at least the requested time; the real delay varies, so callbacks are also imprecise. When an action **must** happen at the end (stand up after knockdown, return ownership), use a callback but guard it with a generation token and re-check the deadline inside.

## Luau sketch

```lua
--!strict
local function extend(char: Model, attr: string, duration: number)
	local now = workspace:GetServerTimeNow()
	char:SetAttribute(attr, math.max(char:GetAttribute(attr) or 0, now + duration))
end

-- End-of-state side effect with a stale-callback guard
local function afterDeadline(char: Model, attr: string, fn: () -> ())
	local gen = char:GetAttribute("Gen") -- incremented on respawn
	local function check()
		if not char.Parent or char:GetAttribute("Gen") ~= gen then return end
		local left = (char:GetAttribute(attr) or 0) - workspace:GetServerTimeNow()
		if left > 0 then task.delay(left, check) return end -- extended meanwhile: wait again
		fn()
	end
	check()
end
```

## Application to Smash Universe

The export already does this well for stuns (`math.max` merging into `StunnedUntil`, `M1StunUntil138`) and guards knockdown recovery with a re-check of `KnockdownUntil`. Gaps to close:
- Some kits still use `task.delay` to clear flags (e.g. restoring `WalkSpeed` and `AutoRotate` after a grab); those need the generation guard ([K45](K45%20Death%20respawn%20and%20mid-move%20cancellation.md)).
- Recovery after knockdown re-checks the deadline but not the generation; a respawn inside the window could run old cleanup on the new character if the model were reused (Roblox normally gives a new model, which is why it mostly works).

## Failure checklist
- Boolean state flags with `task.delay` resets.
- Deadline overwritten with `now + d` instead of `max` (a weak hit shortens a strong stun).
- End-of-state callback without re-checking the deadline.
- Deadlines in `os.clock()` on one side and server time on the other ([K23](K23%20Time%20sources%20on%20Roblox.md)).

## Sources
- [Schedule code: task.delay and task.wait](https://create.roblox.com/docs/scripting/scheduler) (read; resumes on Heartbeat, variable delay).
- [DevForum combat state machine thread](https://devforum.roblox.com/t/combat-state-machine-for-block-attack-stun-system/4660683) (lead; token-guarded timed states).
- Local export `SpiderCombat.lua` lines 26-30, 150-160, 356-366.

## Evidence limits
Live kits were not all read.

## Next exercise
Grep live server scripts for `task.delay` callbacks that write `WalkSpeed`, `AutoRotate`, `PlatformStand` or combat attributes, and list those without a generation or deadline check.

Related: [K Combat Systems Engineering](INDEX.md) · [K35 Combat state machine reference](K35%20Combat%20state%20machine%20reference.md) · [K37 Stun stacking and alternation locks](K37%20Stun%20stacking%20and%20alternation%20locks.md) · [EP59 Deferred callbacks can survive visual destruction](../../../10%20Optimization%20and%20QA/Studio%20Mastery/Engineering%20and%20Performance/EP59%20Deferred%20callbacks%20can%20survive%20visual%20destruction.md)
