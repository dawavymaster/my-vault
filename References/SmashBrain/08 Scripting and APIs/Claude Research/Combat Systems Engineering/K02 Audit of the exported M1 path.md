---
title: K02 Audit of the exported M1 path
tags: [research, combat, engineering, audit, smash]
date: 2026-10-25
status: code-reading
implementation: false
---

# K02 Audit of the exported M1 path

**Purpose:** a line-level reading of how an M1 currently travels from key press to damage in the exported source, with the concrete risks it exposes. Use it as the "before" picture for any combat refactor.

## What the code does (export `Blender/Cine189/src2`)

1. **Remote gate** (`SpiderCombatServer`): rejects a non-string action, then counts requests per player in a one-second window keyed on `os.clock()`. Above 40 per second every action except releasing Block or Zip is dropped.
2. **Punch admission** (`SpiderCombat.punch`): refuses if the fighter is busy, blocking, wall-clinging, sliding, before `s.nextPunch`, or before `M1RecoveryUntil099`. A gap over 0.7 s resets the combo counter. The next punch is allowed 0.37 s later.
3. **Contact window:** `task.delay(0.075)` then a loop for about 0.11 s that calls `Assist088.MeleeTargets(c, 5.9)` each Heartbeat and stops at the first confirmed hit.
4. **Target test** (`CombatAssist088.MeleeTargets`): pure math, no physics query. For every registered rig it tests up to four sample positions of the target (current, current plus 0.075 s of velocity, 0.1 s ago, 0.18 s ago) against a forward lane with a widening side allowance, a height band and a 2.5-stud "too close to miss" circle, then a line-of-sight raycast.
5. **Resolution** (`Combat.Hit`): facing test for block; parry if the defender raised block within `ParryWindow`; block multipliers; `TakeDamage`; ultimate charge; then M1 stun, hit pose, and a velocity write on the victim's root part.

## Findings

| # | Finding | Risk | Note |
|---|---|---|---|
| 1 | The export uses hitstun 0.43 / 0.66 and a fifth-hit finisher. The owner set 0.3 s hitstun and a 4th-hit finisher on 2026-10-17. | Any edit based on this export reintroduces old numbers. | Read live source first. |
| 2 | Rewind uses fixed ages (0.1 and 0.18 s) and accepts a hit if **any** sample is inside. | Generous to attackers at low ping, too small at high ping; never tied to the attacker's real delay. | [K22](K22%20Server%20rewind%20for%20melee.md) |
| 3 | Rate limit is one global counter for all actions. | A spammed cheap action can lock out a legitimate Block press; reliable remotes over the engine throttle are delayed, not dropped. | [K29](K29%20Token%20bucket%20rate%20limits%20per%20action.md) |
| 4 | Knockback writes `AssemblyLinearVelocity` on the victim root from the server while the victim's client usually owns its character. | The push may be ignored, delayed or double-applied depending on ownership. | [K47](K47%20Ownership%20during%20knockback.md) |
| 5 | Knockdown recovery calls `Humanoid:ChangeState(GettingUp)` from the server after ownership returns to automatic. | The reference says server calls only work when the server owns the character. | [K47](K47%20Ownership%20during%20knockback.md) |
| 6 | State lives in many `...Until` attributes and is merged with `math.max`. | Good: deadlines stack safely. Missing: a single transition table, so new kits add ad-hoc checks. | [K36](K36%20Deadline-based%20state%20timers.md) |
| 7 | `FX:FireAllClients` fires right after attributes are written. | Clients may receive the cue before or after the attribute change. | [K33](K33%20Attributes%20versus%20remotes%20for%20combat%20state.md) |
| 8 | Hit loop uses `task.delay` and Heartbeat waits. | Contact timing jitters by up to one server frame; acceptable but should be measured. | [K55](K55%20Frame-rate%20independence%20in%20combat%20code.md) |

## Application
Before any M1 change: read the live `SpiderCombat`, confirm the current numbers against [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md), and keep the approved feel (0.3 s hitstun, 4th-hit finisher, 1.1 s post-string pause, no endless lock when attackers alternate).

## Failure checklist
- Editing from the export without diffing against live.
- "Fixing" finding 2 by shrinking hits so the approved M1 feels worse; any change needs paired attacker/defender tests at several pings ([K62](K62%20Network%20condition%20test%20matrix.md)).
- Changing knockback without checking who owns the victim at that moment.

## Sources
- Local export files above (read lines 1-30, 100-215 of `SpiderCombat.lua`, lines 51-100 of `CombatAssist088.lua`, all of `SpiderCombatServer.lua`, `Config.lua`).
- Roblox [Humanoid:ChangeState](https://create.roblox.com/docs/reference/engine/classes/Humanoid) reference: read the ownership paragraph.
- Roblox [RemoteEvent](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent) throttling section and [Remote events guide](https://create.roblox.com/docs/scripting/events/remote) delivery guarantees.

## Evidence limits
Code reading only; nothing was run. Live scripts may have fixed some findings.

## Next exercise
Run a read-only diff (live `SpiderCombat` against this export) and strike out each finding that live code already fixes.

Related: [K Combat Systems Engineering](INDEX.md) · [K01 Combat architecture map](K01%20Combat%20architecture%20map.md) · [Control denial audit for regular attacks](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Combat%20design/Control%20denial%20audit%20for%20regular%20attacks.md)
