---
title: K55 Frame-rate independence in combat code
tags: [research, combat, timing, determinism, luau]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K55 Frame-rate independence in combat code

**Purpose:** make combat outcomes the same whether the server runs at 60 FPS or dips to 40 during a 16-player fight with destruction, and whether a client renders at 30 or 240.

## Mechanism

Code that does "per frame" work assumes a frame length. If the frame rate drops, per-frame movement slows, per-frame damage ticks change, and hit sampling becomes coarser. Fixes:
- **Deadlines** for durations (never count frames) ([K36](K36%20Deadline-based%20state%20timers.md)).
- **Multiply by dt** for continuous motion, and **clamp dt** so a hitch does not teleport things.
- **Fixed-step accumulator** where exact repeatability matters: accumulate real time and step the simulation in fixed increments, possibly several per frame; clamp the accumulator (Gaffer uses 0.25 s) to avoid the spiral where catching up costs more than real time. Render interpolates between the last two states with `alpha = accumulator / dt`.
- **Sweeps** for hit tests so coarse frames do not skip contacts ([K12](K12%20Swept%20melee%20hitboxes.md)).
- **Tick intervals** for sustained damage measured in time, not frames ([K14](K14%20Active%20windows%20and%20multi-hit%20rules.md)).

Roblox specifics: `task.wait` and `task.delay` resume on a Heartbeat after at least the requested time, so they quantize to server frames. `Workspace.UseFixedSimulation` makes character controller and joint updates run at a fixed frequency and enables `BindToSimulation`; it is part of the server authority setup.

## Luau sketch (fixed-step server loop for a sustained hitbox)

```lua
--!strict
local STEP = 1 / 30
local acc = 0
game:GetService("RunService").Heartbeat:Connect(function(dt)
	acc = math.min(acc + dt, 0.25) -- avoid spiral of death
	while acc >= STEP do
		acc -= STEP
		CombatCore.step(STEP) -- advances projectiles, sustained hitboxes, tick damage by exactly STEP
	end
end)
```

## Application to Smash Universe

- The export's projectile loop clamps `dt` to 0.05 s (good); the M1 window loops on Heartbeat for a duration (fine because it is time-based); tornado damage should be tick-interval based.
- Measure server FPS during the worst scene (city destruction plus several G effects) before choosing between per-frame code and a fixed-step core.
- Clients: camera shake, hitstop and VFX must use dt, not frame counts, or 240 Hz monitors shake four times as fast.

## Failure checklist
- Damage per Heartbeat.
- Movement per frame without dt.
- Unclamped dt after a server hitch (projectiles skip walls).
- Camera shake frequency tied to render rate.

## Sources
- [Gaffer On Games: Fix your timestep](https://gafferongames.com/post/fix_your_timestep/) (read).
- [Schedule code](https://create.roblox.com/docs/scripting/scheduler) (read).
- [Workspace.UseFixedSimulation](https://create.roblox.com/docs/reference/engine/classes/Workspace) (read).
- [Edgegap Overwatch summary](https://edgegap.com/blog/game-backend-deep-dive-overwatch-2016-netcode-architecture-rollback): secondary claim of fixed 16 ms command frames and a server "death spiral" warning (read).

## Evidence limits
Server FPS under load was not measured.

## Next exercise
Run a 4-client Studio test with the worst G effects and log server Heartbeat dt percentiles.

Related: [K Combat Systems Engineering](INDEX.md) · [K56 Determinism limits on Roblox](K56%20Determinism%20limits%20on%20Roblox.md) · [EP47 Bounded catch-up with explicit time debt and replay effects](../../../10%20Optimization%20and%20QA/Studio%20Mastery/Engineering%20and%20Performance/EP47%20Bounded%20catch-up%20with%20explicit%20time%20debt%20and%20replay%20effects.md)
