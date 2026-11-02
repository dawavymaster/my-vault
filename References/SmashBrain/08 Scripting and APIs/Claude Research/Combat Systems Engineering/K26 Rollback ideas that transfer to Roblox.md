---
title: K26 Rollback ideas that transfer to Roblox
tags: [research, combat, networking, rollback, ggpo]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K26 Rollback ideas that transfer to Roblox

**Purpose:** Smash cannot run GGPO, but several rollback-netcode practices are worth copying. This note separates the portable ideas from the ones that need a deterministic engine.

## Mechanism (GGPO in own words)

GGPO keeps a full copy of the game on every peer. Each frame it collects the local input, predicts any missing remote input from what it saw last, and advances. When the real remote input arrives and differs, it reloads a saved state from the frame of divergence and re-runs every frame up to now without drawing. The game must provide three things: save the whole state, load it, and advance one frame without rendering; and the simulation must be fully deterministic. The guide warns about random number generators (same seed, generator state saved with the game), wall-clock time in game logic, and pointers in saved state. It recommends choosing as much fixed input delay as the game can stand, because long rollbacks look glitchy, and running a **SyncTest** session constantly during development: it forces a one-frame rollback every frame and compares checksums to catch nondeterminism the moment it is introduced.

SnapNet adds: predict remote players as "doing what they did last"; prefer wrongly predicting inaction to wrongly predicting an action (a vanished punch is worse than a late one); input decay for movement; remote players may skip anticipation frames during a rollback but still see the decisive frames.

## What transfers to Smash Universe

| Idea | Portable? | How |
|---|---|---|
| Inputs as the only client contract | Yes | Already the remote rule |
| Fixed-step simulation | Partly | Combat timeline driven by deadlines, independent of frame rate ([K55](K55%20Frame-rate%20independence%20in%20combat%20code.md)) |
| Saveable, serializable combat state | Yes | Keep all combat state in plain tables or attributes so it can be logged and replayed ([K63](K63%20Replay%20logs%20and%20sync%20tests.md)) |
| SyncTest | Yes, for pure code | Run the pure combat core twice from the same log and compare results |
| Seeded randomness | Yes | `Random.new(seed)` per activation for any random spread, seed sent in the cue so clients draw the same pattern |
| Skip anticipation on late arrival | Yes | Remote viewers start a late animation part-way through ([K54](K54%20Late-start%20animation%20for%20remote%20viewers.md)) |
| Effects tracked as "triggered" and cancellable | Yes | [K05](K05%20Instance%20stitching%20and%20predicted%20effects.md) |
| Predict remote inputs and resimulate the world | No | Roblox physics and Humanoids are not deterministic across machines; 16 players |
| Peer-to-peer | No | Roblox is client-server |

## Failure checklist
- Calling something "rollback" when it is only server rewind.
- Random VFX spreads that differ per client for a gameplay-relevant pattern (danger zones must match).
- Combat state hidden in closures and `task.delay` callbacks (cannot be saved, logged or tested).

## Sources
- [GGPO developer guide](https://github.com/pond3r/ggpo/blob/master/doc/DeveloperGuide.md) (read: state/inputs, callbacks, frame delay, determinism pitfalls, SyncTest).
- [GGPO site](https://www.ggpo.net/) (read).
- [SnapNet part 2](https://snapnet.dev/blog/netcode-architectures-part-2-rollback/) (read).
- GDC "8 Frames in 16ms: Rollback Networking in Mortal Kombat and Injustice 2" identified; GDC Vault was in maintenance and the YouTube page gave no description; **not reviewed**.

## Evidence limits
No rollback code was written; portability judgments are reasoning.

## Next exercise
Pick the duel engine (`Duel170Core`) and list every place its step function reads something other than (state, inputs, dt).

Related: [K Combat Systems Engineering](INDEX.md) · [K07 Choosing a netcode model](K07%20Choosing%20a%20netcode%20model.md) · [K56 Determinism limits on Roblox](K56%20Determinism%20limits%20on%20Roblox.md)
