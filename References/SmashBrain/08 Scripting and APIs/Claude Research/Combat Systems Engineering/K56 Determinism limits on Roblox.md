---
title: K56 Determinism limits on Roblox
tags: [research, combat, determinism, roblox, luau]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K56 Determinism limits on Roblox

**Purpose:** say exactly which parts of Smash combat can be made deterministic (same inputs, same result, every run and every machine) and which cannot, so tests and replays target the right layer.

## Mechanism

Determinism needs: identical starting state, identical inputs, identical step function, identical arithmetic, and no hidden inputs (wall clock, unseeded randomness, iteration order, frame timing). GGPO's guide lists the usual leaks: unseeded random number generators or generator state not saved with the game, wall-clock time in game logic, and pointer-like references in saved state.

On Roblox:
| Part | Deterministic? | Why |
|---|---|---|
| Pure Luau math on numbers and Vector3 | Yes on one machine; very likely across machines for the same Luau version | IEEE doubles; avoid relying on bit-exact cross-platform results anyway |
| `Random.new(seed)` sequences | Yes for the same seed | Explicit generator object |
| `math.random` without a fixed seed | No | Shared global state |
| Table iteration with `pairs`/generalized iteration on dictionaries | Not guaranteed order | Sort keys when order matters (e.g. choosing which target is hit first) |
| Physics (assemblies, humanoids) | No | Distributed simulation, ownership, variable steps |
| Animation playback timing | No | Per-client, throttled |
| Network arrival times | No | |
| Server-authority simulation | Designed to be resimulated, with rollback when it diverges | Engine compares state rather than assuming determinism |

## Application to Smash Universe

- Make the **combat core** deterministic: state machine resolution, hit resolution order, damage, stun budget, combo counter, cancel rules. Inputs to it: fighter states, target positions (from history), actions, server time. That core is unit-testable and replayable ([K60](K60%20Pure%20combat%20core%20for%20unit%20tests.md), [K63](K63%20Replay%20logs%20and%20sync%20tests.md)).
- Sort candidate targets deterministically (the export sorts by distance; tie-break by a stable id).
- Seed any gameplay-relevant randomness per activation and send the seed in the cue (scatter patterns, random crit if ever added).
- Accept that physics outcomes (exact knockback distance) vary; test them statistically, not exactly.

## Failure checklist
- `math.random()` used for a gameplay decision.
- Target choice depending on dictionary iteration order.
- Core functions reading `workspace` or `os.clock()` directly instead of receiving them as arguments.
- Expecting exact knockback distances in tests.

## Sources
- [GGPO developer guide: determinism pitfalls](https://github.com/pond3r/ggpo/blob/master/doc/DeveloperGuide.md) (read).
- [Random datatype](https://create.roblox.com/docs/reference/engine/datatypes/Random) (read description and constructor).
- [Server authority model](https://create.roblox.com/docs/projects/server-authority) (read; rollback compares state).
- [Network ownership](https://create.roblox.com/docs/physics/network-ownership) (read; distributed physics).

## Evidence limits
Cross-device Luau float determinism was not tested and is not claimed.

## Next exercise
Run the same recorded M1 exchange through the pure core 1,000 times and confirm identical output hashes.

Related: [K Combat Systems Engineering](INDEX.md) · [K26 Rollback ideas that transfer to Roblox](K26%20Rollback%20ideas%20that%20transfer%20to%20Roblox.md) · [K55 Frame-rate independence in combat code](K55%20Frame-rate%20independence%20in%20combat%20code.md)
