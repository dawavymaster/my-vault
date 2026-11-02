---
title: Streaming versus Persistent under the complete-world rule
tags: [roblox, performance, streaming, persistent, owner-rule, research, track-n]
date: 2026-10-25
---
# Streaming versus Persistent under the complete-world rule

## Purpose
Reconcile the owner's rule ("everything should load and stay loaded, even far away; no void at map edges") with what Roblox's docs say about Persistent models and streaming, so future optimisation choices are informed and honest.

## Mechanism (own words)
**Instance streaming (`Workspace.StreamingEnabled`)**
- Loads and unloads Workspace content around replication foci (normally the character).
- Benefits: faster joins, lower memory, better frame rate.
- With configured LOD, distant models and terrain remain visible.
- The streaming properties can only be set in Studio, not by script.

**Key settings**
- `StreamingMinRadius`: default 64 studs; never streams out.
- `StreamingTargetRadius`: default 1024 studs; keep it larger than min, as a buffer.
- `StreamOutBehavior`.
- `StreamingIntegrityMode`: PauseOutsideLoadedArea is recommended.
- `ModelStreamingBehavior` (Legacy/Improved).
- `PredictiveStreamingMode` (opt-in): anticipates movement and spawns.

**Per-model `ModelStreamingMode`**

| Mode | Behaviour |
|---|---|
| Nonatomic (default) | streams as parts become eligible |
| Atomic | all initial descendants arrive together |
| **Persistent** | sent whole after join, before `PersistentLoaded`, and never streamed out |
| PersistentPerPlayer | persistent only for chosen players |

**Docs warnings**
- Persistent models are meant for **rare** cases where a few parts must always exist for client scripts. They are "not intended to circumvent streaming", and overuse hurts performance.
- The streaming techniques guide says to minimise persistent models, because they permanently occupy memory.
- Client physics only runs in streamed areas.
- Extra replication foci cost server work.
- `RequestStreamAroundAsync` can pre-fetch a destination before a teleport.

**Duvall Drive** hid streaming limits with level design: blocking geometry along paths, winding roads, and taller trees in place of far content.

## Application to Smash Universe
**Current SMASH state (vault):**
- Metropolis, Gotham, the Hall of Justice and other maps use **Persistent** model streaming.
- Model LOD is disabled on Metropolis, which has Precise building meshes.
- Matches teleport players to the pre-placed maps, at offsets of up to 6000 studs.
- A 60 s map timeout and lobby-first reveal exist (repair 325).
- The owner explicitly rejected pop-in and blurry buildings.

**Honest assessment (proposal):**
1. Persistent-everything is the reverse of Roblox's guidance. It's a deliberate owner trade-off: visual completeness over memory. Keep it unless low-end crashes or join times show real harm, but **measure** it. Track client memory (F9 Developer Console) and join time on a baseline phone ([57](57%20Map%20performance%20measurement%20protocol.md)).
2. **Middle path that keeps the owner's promise:**
   - Gameplay-critical geometry (fight band, collision, spawns) stays Persistent or Atomic per map.
   - Far backdrop rings (skyline, dunes, pyramids) become SLIM-LOD models. They stay *visible* at distance as composite meshes even when streamed out, so there's no void and no blur pop ([53](53%20SLIM%20level%20of%20detail%20and%20the%20R6%20exclusion.md)).
   - This needs owner approval and visual sign-off, because SLIM is a different rendering of the same model.
3. **Teleport pre-fetch:** before moving players from the lobby to an arena 6000 studs away, call `RequestStreamAroundAsync` at the arena spawn (server side), or add a temporary replication focus. That removes the risk of arriving into an un-streamed area if streaming is ever loosened.
4. **Maps are spread across the world.** With 6000-stud offsets, an arena is far outside the default 1024 target radius from the lobby. Under normal streaming it would be absent until teleport. Persistent hides this today; the pre-fetch makes any future change safe.
5. **Don't nest** Persistent models inside Atomic ones; it forces the parent to behave as Persistent.

## Failure checklist
- [ ] Changing streaming modes without owner sign-off (the complete-world rule).
- [ ] No memory measurement on a phone for the all-Persistent setup.
- [ ] Teleporting into an area that may not be streamed.
- [ ] Backdrops removed instead of LOD'd, so void shows.
- [ ] Nested Persistent inside Atomic.

## Sources (what was read)
- Roblox, [Instance streaming](https://create.roblox.com/docs/workspace/streaming): read the behaviour, properties, foci, predictive streaming, model streaming controls and debugging.
- Roblox, [Streaming techniques](https://create.roblox.com/docs/workspace/streaming/techniques): model structure, minimise persistent, proactive streaming.
- Roblox, [Workspace API](https://create.roblox.com/docs/reference/engine/classes/Workspace): StreamingMinRadius 64, TargetRadius 1024.
- Roblox, [Stream in immersion (Duvall Drive)](https://create.roblox.com/docs/resources/the-mystery-of-duvall-drive/stream-in-immersion).
- Vault: [Map placement and loading](../../SMASH%20Maps/Map%20placement%20and%20loading.md), [Metropolis](../../SMASH%20Maps/Metropolis.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md), [Streaming research under the complete-world preference](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Streaming%20research%20under%20the%20complete-world%20preference.md).

## Evidence limits
- The current Workspace streaming settings weren't read live.
- No memory data exists.

## Next exercise
On a published test copy, record client memory (F9) and join time on one low-end Android device in the lobby and in each arena. Log the results in [Open issues](../../../99%20Vault%20Administration/History/Open%20issues.md) if they exceed safe levels.

Related: [53 SLIM level of detail](53%20SLIM%20level%20of%20detail%20and%20the%20R6%20exclusion.md) · [10 Edges boundaries and out-of-bounds](10%20Edges%20boundaries%20and%20out-of-bounds.md) · [57 Map performance measurement protocol](57%20Map%20performance%20measurement%20protocol.md) · [INDEX](INDEX.md)
