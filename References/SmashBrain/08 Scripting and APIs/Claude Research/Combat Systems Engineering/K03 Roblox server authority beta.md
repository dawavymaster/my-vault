---
title: K03 Roblox server authority beta
tags: [research, combat, networking, server-authority, roblox]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K03 Roblox server authority beta

**Purpose:** explain Roblox's built-in server authority model (prediction, rollback, resimulation) and decide whether Smash Universe should use it now. Read before proposing any "netcode rewrite".

## Mechanism (own words)

Roblox now documents an engine-level **server authority** mode. The server is the only source of truth; clients send only inputs. To hide latency, each client runs the same simulation a few steps ahead of the last server state it knows, so its own inputs show at once. When the server's state for an old step arrives and differs from what the client predicted (a **misprediction**), the client resets to the server state and quickly re-runs every step since then with its stored inputs (**rollback and resimulation**). Mispredictions are normal: a client cannot know another player's inputs.

To switch it on, `Workspace.AuthorityMode` must be `Server`, which also requires next-generation replication, the Input Action System for player scripts, deferred signals, fixed simulation and streaming.

Code that affects the game must live in functions registered with `RunService:BindToSimulation()` inside a ModuleScript required by **both** server and client. Those functions run at a fixed rate (30 Hz by default through `Enum.StepFrequency`) and are re-run during resimulation. Inside them only properties and methods marked "simulation access" may be touched, and `time()` is the synchronized fixed-step clock; `tick()`, `os.time()` and `os.clock()` are not synchronized and do not rewind.

Debug signals: `RunService.Misprediction` (which instances and properties diverged, plugin capability), `RunService.Rollback` (to rewind custom state), `RunService:IsResimulating()` (to avoid duplicate sounds or requests). Studio has a visualizer (Ctrl+Shift+F6) showing prediction success, input accept rate, step delta and server heartbeat FPS.

## Application to Smash Universe

Do not migrate now:
- The security guide still labels server authority a **beta** "released soon".
- Adoption flips six workspace-wide settings, including streaming and deferred signals, which would touch every map, cutscene and UI script in a 300-hero game.
- All combat timing would have to move into `BindToSimulation` callbacks and attributes (see [K04](K04%20Simulation%20access%20and%20attribute%20sync.md)); the current kits use `task.delay`, Heartbeat loops and `os.clock`.

What to take now: write new combat logic so it *could* move later. Keep the move timeline a pure function of (state, input, time), keep combat state in attributes with short names, and keep presentation in RenderStepped readers. That is the same discipline [K60](K60%20Pure%20combat%20core%20for%20unit%20tests.md) needs for tests.

Revisit when: the feature leaves beta, a duel mode or a new small game (such as the Backstretch race brief) can be built from scratch, or the owner asks for a competitive ranked mode.

## Failure checklist
- Flipping `AuthorityMode` in the live place to "try it".
- Using `os.clock()` or `tick()` inside a simulation callback.
- Playing sounds or VFX inside a simulation callback without an `IsResimulating` guard.
- Calling `task.spawn` from a simulation callback and expecting it to escape the restrictions (it does not; `task.defer` does).

## Sources
- [Server authority model](https://create.roblox.com/docs/projects/server-authority): read fully (concepts, setup list, simulation sync, attributes, input actions, remotes, effects).
- [Server authority techniques](https://create.roblox.com/docs/projects/server-authority/techniques): read fully.
- [RunService reference](https://create.roblox.com/docs/reference/engine/classes/RunService): read BindToSimulation, BindToAnimation, GetPredictionStatus, IsResimulating, SetPredictionMode, Misprediction, Rollback.
- [Network ownership, movement validation and physics](https://create.roblox.com/docs/scripting/security/network-ownership): read the beta warning.
- DevForum report "Instance stitching for fast projectile has weird rollbacks" (lead only, seen as a search result title; not opened).

## Evidence limits
Documentation only. Nothing was tested; behavior under a 16-player brawl with R6 humanoids is unknown.

## Next exercise
In a blank throwaway place (not the game), open Roblox's Laser Tag server authority template, add one melee attack, and record the visualizer numbers under the Home Wi-Fi network preset.

Related: [K Combat Systems Engineering](INDEX.md) · [K07 Choosing a netcode model](K07%20Choosing%20a%20netcode%20model.md) · [K05 Instance stitching and predicted effects](K05%20Instance%20stitching%20and%20predicted%20effects.md) · [Prediction that can be corrected without duplicate effects](../../../09%20Physics%20and%20Networking/Development%20Studies/Networking/Prediction%20that%20can%20be%20corrected%20without%20duplicate%20effects.md)
