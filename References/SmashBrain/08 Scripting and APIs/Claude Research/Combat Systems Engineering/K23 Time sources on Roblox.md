---
title: K23 Time sources on Roblox
tags: [research, combat, networking, time, luau]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K23 Time sources on Roblox

**Purpose:** pick the right clock for each combat job. Mixing clocks is a common source of "stun lasted too long on my screen" bugs.

## Mechanism

| Clock | What it is | Shared between server and clients? | Use for |
|---|---|---|---|
| `workspace:GetServerTimeNow()` | Client's smoothed estimate of the server's Unix time; monotonic; runs within 0.6% of local clock rate | Yes (approximately) | Combat deadlines stored in attributes (`StunnedUntil`), cue timestamps, cooldown displays |
| `os.clock()` | High-resolution elapsed CPU-side timer from an arbitrary start | No | Benchmarks, local intervals (rate-limit buckets on the server, input-buffer ages on the client) |
| `time()` | Game run time; under server authority it becomes the synchronized fixed-step simulation time that rewinds on resimulation | Only under server authority | Logic inside `BindToSimulation` |
| `tick()`, `os.time()` | Local device wall clock | No | Avoid for gameplay; device clocks drift and can be changed |
| `workspace.DistributedGameTime` | Replicated game-time counter | Yes | Not needed for combat |
| `task.wait(n)` / `task.delay(n, f)` return values | Actual time waited, resumed on a Heartbeat | n/a | Never assume the exact delay; the scheduler resumes on the next step |

Roblox notes that `GetServerTimeNow` is fine for synchronization but not secure for timed rewards, because the client computes it; on the **server** it is authoritative.

## Application to Smash Universe

The export already uses `GetServerTimeNow()` for every combat deadline (`now()` in `SpiderCombat`), and `ClockSync150` / `GameClock150` give a presentation clock. Keep it that way, and fix the exceptions:
- `CombatAssist088` records position history with `os.clock()`; rewind code that also needs server times ([K22](K22%20Server%20rewind%20for%20melee.md)) should use one clock.
- The rate limiter uses `os.clock()` on the server, which is fine (local intervals).
- Client HUD timers (cooldown rings, stun bars) should read the replicated deadline and compare with `GetServerTimeNow()`, never count down locally from a remote's arrival.

```lua
-- Client: seconds of stun left, correct even if the attribute arrived late
local function stunLeft(char: Model): number
	return math.max(0, (char:GetAttribute("StunnedUntil") or 0) - workspace:GetServerTimeNow())
end
```

## Failure checklist
- A deadline written with `os.clock()` on the server and read with `GetServerTimeNow()` on a client.
- HUD countdown started when a remote arrives (late by RTT/2).
- `tick()` anywhere in combat code.
- Using `task.wait(0.3)` as the stun duration instead of a deadline check.

## Sources
- [Workspace:GetServerTimeNow](https://create.roblox.com/docs/reference/engine/classes/Workspace) (read).
- [Server authority model](https://create.roblox.com/docs/projects/server-authority): read the `time()` and warning paragraphs.
- [Schedule code (task library)](https://create.roblox.com/docs/scripting/scheduler) (read).
- Local export `SpiderCombat.lua` line 22, `CombatAssist088.lua` line 52, [Remotes and events](../../../09%20Physics%20and%20Networking/SMASH%20Production/Remotes%20and%20events.md) clock section.

## Evidence limits
Clock smoothing behavior during network spikes was not measured.

## Next exercise
Grep the live combat scripts for `tick()` and `os.time()` and list each use.

Related: [K Combat Systems Engineering](INDEX.md) · [K36 Deadline-based state timers](K36%20Deadline-based%20state%20timers.md) · [Clock domains for cooldowns deadlines and presentation](../../../09%20Physics%20and%20Networking/Development%20Studies/Networking/Clock%20domains%20for%20cooldowns%20deadlines%20and%20presentation.md)
