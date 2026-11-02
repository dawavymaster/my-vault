---
title: K35 Combat state machine reference
tags: [research, combat, state-machine, reference, luau]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K35 Combat state machine reference

**Purpose:** the reference model of a Smash fighter's combat states, priorities and legal transitions, with the owner's current timing rules, so every kit, bot and test uses one definition. This is the track's main reference note.

## Mechanism

Flag soup ("isAttacking", "isBlocking", "isStunned" set independently) produces impossible combinations. A finite state machine allows exactly one state per machine and lists the legal transitions; enter and exit actions own setup and cleanup. Two refinements matter for fighters:
- **Concurrent machines** instead of one giant machine: locomotion (ground, air, flying, dashing) and action (idle, attacking, blocking, stunned...) are separate, so N + M states instead of N x M.
- **Deadlines instead of timers**: each timed state stores the server time it ends, so the state is a pure function of `(stored deadlines, now)` ([K36](K36%20Deadline-based%20state%20timers.md)).

## Action machine (server-authoritative)

Priority: higher number wins when two requests compete in the same step.

| State | Priority | Entered by | Ends | Can act? | Notes and current owner numbers |
|---|---|---|---|---|---|
| Idle | 0 | default | n/a | Everything | |
| Startup | 1 | accepted intent | startup deadline | Cancel only per [K39](K39%20Cancel%20windows%20and%20action%20priority.md) | Cannot hit yet |
| Active | 1 | startup end | active deadline | No | Hit windows open ([K14](K14%20Active%20windows%20and%20multi-hit%20rules.md)) |
| Recovery | 1 | active end | recovery deadline | Buffered next M1 only ([K38](K38%20Input%20buffering%20for%20M1%20strings.md)) | Punishable |
| Blocking | 1 | Block held, not locked | Block released, guard broken, stunned | No attacks | Block speed reduced (export `BlockSpeed=7`); parry window at raise |
| PostString | 1 | full M1 string completed | +1.1 s (owner 2026-10-25) | Abilities and movement yes; M1 no | `M1RecoveryUntil` |
| HitStun (M1) | 2 | M1 hit not blocked | +0.3 s (owner 2026-10-17) | No | Short M1 exception to G-only rule; cannot refresh into an endless lock |
| ParryStun | 2 | attacker got parried | +0.35 s (owner 2026-10-17) | No | |
| Held (X/C/V grab/pull) | 3 | grab hit | at most +0.35 s freeze (owner 2026-10-17) | No | Drag may continue; control returns fast; Spider-Man X carry is a scoped approved exception |
| Stunned (G) | 3 | G ability | G-defined | No | Only G may stun beyond the exceptions above |
| KnockedDown (G) | 4 | G ability | knockdown deadline (export 1.2 s) + getup | No | Only G may knock down |
| Cinematic | 5 | G cutscene | director ends | No | Both participants immune to outside hits |
| Dead | 6 | health 0 | respawn | No | Closes every window, clears every timer ([K45](K45%20Death%20respawn%20and%20mid-move%20cancellation.md)) |

## Locomotion machine (concurrent)

`Grounded`, `Airborne`, `Flying`, `Dashing` (Q dash, 2 s base cooldown, no damage), `Grappling`, `WallCling`, `Slide`. The action machine reads it for rules such as "no M1 while wall-clinging or sliding" (from the export's `punch` guard) and "aerial M1 variant".

## Legal transitions (summary)

- From Idle: Startup, Blocking, any higher-priority control state.
- From Startup/Active/Recovery: higher-priority control states (interrupt), Idle on recovery end, Startup of a cancel target only inside its cancel window.
- From Blocking: Idle on release; ParryStun is applied to the **attacker**, not the blocker; HitStun only if guard is broken or the hit is unblockable.
- From HitStun/ParryStun/Held/Stunned/KnockedDown: Idle when the deadline passes (KnockedDown via getup); never directly into Startup on the same step unless a buffered reversal is allowed by design.
- Anything to Dead; Dead only to respawn (new generation).
- Cinematic blocks all incoming transitions except Dead.

## Luau sketch (pure resolver)

```lua
--!strict
export type Deadlines = { startup: number, active: number, recovery: number, hitstun: number,
	parrystun: number, held: number, stunned: number, knocked: number, cinematic: number, postString: number }
export type ActionState = "Idle" | "Startup" | "Active" | "Recovery" | "Blocking" | "HitStun" | "ParryStun"
	| "Held" | "Stunned" | "KnockedDown" | "Cinematic" | "Dead"

local function actionState(d: Deadlines, now: number, blocking: boolean, dead: boolean): ActionState
	if dead then return "Dead" end
	if d.cinematic > now then return "Cinematic" end
	if d.knocked > now then return "KnockedDown" end
	if d.stunned > now then return "Stunned" end
	if d.held > now then return "Held" end
	if d.hitstun > now then return "HitStun" end
	if d.parrystun > now then return "ParryStun" end
	if d.startup > now then return "Startup" end
	if d.active > now then return "Active" end
	if d.recovery > now then return "Recovery" end
	if blocking then return "Blocking" end
	return "Idle"
end

local function canStart(state: ActionState, action: string, now: number, d: Deadlines): boolean
	if state == "Idle" then return not (action == "M1" and d.postString > now) end
	if state == "Recovery" then return action == "M1" and d.postString <= now end -- string continuation; refine with cancel table
	return false
end
```

## Application to Smash Universe

The export's `locked()` and `busy()` functions are this resolver in disguise (StunnedUntil, KnockdownUntil, PulledUntil, BusyUntil). Making it explicit gives: one place for admission, one thing to unit-test, one thing for Training AI and bots to read, one HUD source. Migrate by wrapping existing attributes, not renaming them.

## Failure checklist
- A new kit adding its own "is busy" check instead of calling the resolver.
- Control states from X/C/V beyond the documented exceptions (HitStun 0.3 s, ParryStun 0.35 s, Held 0.35 s, Spider-Man X carry).
- Leaving Startup without opening Active (move cancelled by a stale `task.delay`).
- Dead not clearing deadlines (respawned fighter still stunned).

## Sources
- [Game Programming Patterns: State](https://gameprogrammingpatterns.com/state.html) (read: FSM, enter/exit, concurrent, hierarchical, pushdown).
- [Infil glossary](https://glossary.infil.net/): Startup, Active, Recovery, Hitstun, Hard Knockdown, Armor, Invincible (read).
- [DevForum: Combat state machine for block/attack/stun](https://devforum.roblox.com/t/combat-state-machine-for-block-attack-stun-system/4660683) (community lead; priority-based design with token-guarded timers).
- [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md): 2026-10-10 Q dash, 2026-10-12 G-only, 2026-10-17 timings, 2026-10-25 1.1 s pause.
- Local export `SpiderCombat.lua` `locked`, `busy`, `punch`.

## Evidence limits
Live numbers must be re-read before implementation; the Spider-Man X carry exception details are in the hero note, not reproduced here.

## Next exercise
Write unit tests for `actionState` covering every row (one deadline set in the future at a time), then a test that Dead overrides everything.

Related: [K Combat Systems Engineering](INDEX.md) · [K36 Deadline-based state timers](K36%20Deadline-based%20state%20timers.md) · [K37 Stun stacking and alternation locks](K37%20Stun%20stacking%20and%20alternation%20locks.md) · [K39 Cancel windows and action priority](K39%20Cancel%20windows%20and%20action%20priority.md) · [Control denial audit for regular attacks](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Combat%20design/Control%20denial%20audit%20for%20regular%20attacks.md)
