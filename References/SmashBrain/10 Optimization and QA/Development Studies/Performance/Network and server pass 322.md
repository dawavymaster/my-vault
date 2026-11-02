---
title: "Network and server pass 322"
tags: [development, performance, audit, network, server]
date: 2026-10-22
status: done-pending-play-check
implementation: true
---

# Network and server pass 322 (2026-10-22, pass 322n)

Related: [Discipline index](INDEX.md) · [Memory audit 322](Memory%20audit%20322.md) · [Client heap pass 322](Client%20heap%20pass%20322.md) · [Render and physics pass 322](Render%20and%20physics%20pass%20322.md) · [Network payload and audience cost](Network%20payload%20and%20audience%20cost.md) · [Event frequency and work scheduling](Event%20frequency%20and%20work%20scheduling.md)

## Why

The owner asked for "the biggest greatest optimization ever seen". After the client heap pass and the render/physics pass, this pass covered server CPU per frame and the bytes every client receives per second. The rule was zero gameplay change. All work was in Edit mode: Play was never started, and nothing was saved or published.

## Method

- **Inventory.** The source of every script in ServerScriptService, ServerStorage (backups excluded), ReplicatedStorage and StarterPlayer was exported (1,165 scripts). A require graph from the 38 enabled server Scripts, plus the name lists that ExpansionCombat089 and Kit135 load, gave the live server code. A small tokenizer found every Heartbeat/Stepped/PreSimulation connection, every `while` loop and every write (SetAttribute, CFrame, PivotTo, tweens, FireClient/FireAllClients), and classified each one as a permanent loop, a per-character loop, or a per-ability loop (588 loop sites).
- **Unit costs (Edit, i9-14900KF; a live server core is slower).** GetAttribute 0.09 µs; SetAttribute with the same value 0.14 µs and **0 change events**; SetAttribute with a new value 0.71 µs (1 change event each); Humanoid.WalkSpeed write with the same value 0.06 µs and 0 events, and each write of a different value is 1 change event; RaycastParams.new plus a filter 0.36 µs; Raycast 0.6–0.9 µs; Spherecast/Blockcast 0.8–1.4 µs; GetPartBoundsInBox (torso) 0.3–0.5 µs; GetPartBoundsInRadius 65 studs 53 µs in Metropolis (155 parts) and 36 µs in Kahndaq.
- **Evidence from the last Studio play log:** every `[SrvProbe]` line printed three times (three probe copies running). Steady heartbeat was 0.2–0.8 ms with one player. The instance count was stable at 165.3–165.4k for 3 minutes, so effects are cleaned up at that scale.
- **Arena bots only exist below 6 humans** (`ArenaBotPolicy.TargetPopulation = 6`, minus humans). At the 6–12 player target load, the server's per-frame work is per player.

## Before and after

At 12 players, per frame (60 Hz). "Changes/s" are replicated property or attribute changes, and every client receives all of them.

| System | Rate | Cost per run (Edit) | Changes/s, before → after | Remote fires/s |
|---|---|---|---|---|
| **CityCharacterController.apply** | 60 Hz × every player, even idle in the lobby | 4.3–4.9 → 3.9–4.1 µs | WalkSpeed: 2.0 changes per frame per player while just walking or sprinting, 3.9 in a mixed combat state → 0 at steady state. **1,440–2,800 → ~0** | 0 |
| ArenaBotBrain think (bots, below 6 humans) | ~15 Hz per bot | unchanged | Facing constraint off→on, 2 per think, → 0. Unread telemetry ~5.7/s per bot → 0. **About 36 → ~1 per bot** (5 bots: ~180 → ~5) | 0 |
| CombatAssist088 hit history | 60 Hz × every rig | 1 table per rig per frame → 0 (5,000-frame test: 5,000 → 16 tables) | 0 | 0 |
| GroundGuard311 | 5 Hz | 2 filter objects + list per body → 2 per pass (12 players: 120 → 10 objects/s) | 0 | 0 |
| Flight097 | 60 Hz × fliers | 1 RaycastParams per frame → 1 per flight | unchanged (already throttled in 138) | 0 |
| ServerProbe147 | 60 Hz + every 20 s | 3 running copies → 1 | 0 | 0 (log lines ÷3) |
| SpiderCombat Heartbeat (wall crawl, jumps) | 60 Hz × characters | ~1–2 µs per character, unchanged | 0 (its per-frame writes repeat the same value, which costs nothing on the network) | 0 |
| Swing310 server clamp | 60 Hz × swinging characters | under 1 µs; not changed (out of scope unless it costs) | 0 | 0 |
| UltimateService101 Heartbeat | 60 Hz × players | under 1 µs, unchanged | 0 | 0 |
| ArenaBotService | 25 Hz tick; think 15 Hz (3.8 Hz with no human watching) | already bucketed and staggered | — | — |
| Isagi metavision scan | 8 Hz while active | 53 µs (radius 65), unchanged | 0 | 0 |
| FallGuard207 / HideHead191 / Leaderboards187 / Keybinds flush / economy autosave | 4 Hz / 1 Hz / 90 s / 20 s / 55–67 s per profile | small; saves are within the DataStore budget | — | — |
| ScoreboardService | 2 Hz, only when the JSON changes | unchanged | — | FireAllClients ~2/s, ~2.2 KB each with 12 rows: **~4.4 KB/s per client** (candidate 1) |

**Bytes.** A float property change costs about 10–14 bytes on the wire. The WalkSpeed churn was therefore about **8–17 KB/s received by every client at 12 players** (8 if Roblox coalesces a property to one send per frame, 17 if it sends every change). After the pass it is under 1 KB/s. The bot changes were about 3–4 KB/s per client in bot rounds; attribute names make those changes larger. Both numbers are estimates: Edit mode cannot measure replication, so the lead's Play check below confirms them.

## Changes

1. **CityCharacterController: one WalkSpeed write per frame** (`SSS.CityCharacterController`). `apply()` ran every frame for every player and wrote `Humanoid.WalkSpeed` up to ~10 times: the base speed, the catalog speed, then the SpeedPolicy135 speed, then modifiers. Sprinting went 26→25→26 every frame, busy went 8→16→8, and heavies went 13→16→13. Each write of a different value is a property change the server replicates. The chain is now built in `s.ws` and written once, only when it differs. `f32` keeps the property's float precision (and its clamp at 0) at every step, so the result is bit-identical. **Test:** 141 heroes × 24 randomized states (sprint, crouch, busy, block, stun, slow, boosts, metavision, scope, Flash boost, flight, ability motion, wall): 3,384 trials, **0 mismatches** in WalkSpeed, HipHeight and MovementState; the kill switch reproduced the old change counts exactly. Steady-state change events: old 26,176 → new 0 over the same frames.
2. **ArenaBotBrain** (`SSS.ArenaBotBrain`). Each think switched the facing AlignOrientation off and back on. The think never yields (its header says so), so physics only ever saw the last value. It is now decided during the think and written once at the end. Test: 2,000 random think paths, 0 final-state mismatches. The debug attributes `BotLastAction155`, `BotActionAt155`, `BotState155`, `ArenaBotActions` and `ArenaBotPathFailures` have no reader in any script (server or client), so they are written only when `BotTelemetry322n=true`. `ArenaBotState` and `ArenaBotTarget` stay, because the bots and the snapshot read them.
3. **CombatAssist088** (`SSS.CombatAssist088`). The lag-compensation history now reuses the sample that falls off the end. Before, it allocated a table per rig per frame. Test: 5,000 frames and 30,000 `past()` queries, 0 differences.
4. **GroundGuard311.** One RaycastParams/OverlapParams pair is built per 5 Hz pass instead of one per body. Every checked body is a player character or sits in `ArenaFillerBots`, so the filter list is identical; the pass never yields.
5. **Flight097.** The flight collision RaycastParams is built once per flight. Before, it was rebuilt every frame.
6. **ServerProbe147 duplicates.** The copies in `SSS.Update148/149.Modules.ServerScriptService` ran as two extra probes. They now carry the same inert guard as the FemaleBody151 copies. The root probe is unchanged.
7. **Leaks.** `GreenLantern.walls` was a plain table keyed by character, so every Lantern character was kept forever; it is now an `InstanceMap315`. `Leaderboards187.pending` kept one row for every player who ever joined; a leaver's row is now dropped once all of it has saved, and unsaved rows stay for the 90 s retry. No data format or session-lock code was touched.

## Kill switches (attributes; Edit or the Server view in a test)

| Switch | Where | Effect when set |
|---|---|---|
| `OneWrite322n` = false | SSS.CityCharacterController | Every step writes WalkSpeed again, as before (it can be flipped live) |
| `OneWrite322n` = false | SSS.ArenaBotBrain | The facing constraint is written false then true every think, as before |
| `BotTelemetry322n` = true | SSS.ArenaBotBrain | The five debug attributes are written again |

The other changes are pure refactors with identical output, so they have no switch. **Full revert:** every edited script has a copy in `ServerStorage.UltimateBackups.<Name>_pre322n` (the probe copies are `ServerProbe147_Update148_pre322n` and `ServerProbe147_Update149_pre322n`). The before and after sources are in `RobloxGames/StudioBackups322` (`<Name>_pre322n.lua` and `<Name>.lua`). Edited scripts: CityCharacterController, ArenaBotBrain, CombatAssist088, GroundGuard311, Flight097, GreenLantern, Leaderboards187, and both ServerProbe147 copies.

## Play check (lead, partly done)

First Studio play on 2026-10-22, 1 player, about 4 minutes: every `[SrvProbe]` line printed once; heartbeat 0.2–0.6 ms; steady fps 60; the instance count stayed at 165.3–165.4k. Tutorial (Joker, step 1 and step 2) and free training (wooden dummies) ran. Still to do: the network A/B, MicroProfiler, bots, a 2-player match and the speed checks below.

Measure for 60 s each. In a Studio test, use the Server view to flip a switch on the running server.
1. **Network.** Use F9 (or Shift+F3) to read each client's received KB/s. Run once with `CityCharacterController.OneWrite322n=false`, then once with `true`. Expect roughly 8–17 KB/s less per client at 12 players, and a visible drop even with 2 players (both standing in the lobby counts too).
2. **Server.** Read the F9 Server Stats heartbeat (ms). `[SrvProbe]` lines must now print once, not three times. In the MicroProfiler (Ctrl+F6, server), compare the Heartbeat script work for CityCharacterController, SpiderCombat, CombatAssist088, GroundGuard311 and ArenaBotService.
3. **Scenarios:**
   - Bots fighting: 1 player in an arena round with 5 bots. Bots turn to face, chase, block and use abilities as before. Toggle `ArenaBotBrain.OneWrite322n` for an A/B.
   - A 2-player match. Walk and sprint speeds match the old ones: SpiderMan 16/26, Hulk 13/21, Sonic 21/36, Vader 12/18, Flash 16/26 and 25/40 boosted. Block is 7, busy is 8, the punch slow applies, Isagi metavision and the Deathstroke scope cap at 6 still work.
   - Ultimates as caster and as target.
   - The tutorial (Batcave and Joker).
   - Also check: a Green Lantern RMB wall replaces the previous one; fliers (Homelander, IronMan) still stop at walls; GroundGuard still lifts an embedded body and rescues a void fall; leaderboards update after a KO.
4. **Output:** no new warnings from these scripts.

## Next candidates (not done; each changes clients or behaviour)

1. **Scoreboard snapshots to viewers only.** The board shows only while TAB is held, but `FireAllClients(snapshot)` reaches everyone up to twice a second: ~4.4 KB/s per client at 12 players. It needs a close signal from ScoreboardClient, and a re-opened board would show a stale frame for about one round trip.
2. **`RS.UniverseRound.Previews` on demand.** The server builds one costumed rig per hero and per catalog item in ReplicatedStorage at start. The play log shows +22k instances (143,165 → 165,412) during that build, and every joining client downloads all of them. Building previews on demand for the menus would cut join bytes and client memory.
3. **Server-side ability visuals.** About 40 server modules move or tween visual parts every frame during abilities: SpiderCombat 51 sites, Superman 23, NewHeroes084 19, Rework116C/D 14–16, Kratos 14, Gojo 13 and so on. Each moved part replicates its CFrame every frame. Moving those visuals to clients needs work per hero wherever the server also reads the part.
4. **Pose triplets.** `CombatPose`, `CombatPoseAt` and `CombatPoseUntil` are three attribute changes per action (plus `BusyUntil`, and PunchSlow213's two). One packed attribute would need about 100 client readers changed.
5. **Eight `workspace.DescendantAdded` listeners** look for Humanoids: KnockdownGuard206, CooldownScale214, PunchSlow213, KOKind310, Ragdoll216, NoDefaultOverhead217, CombatAssist088 and CityDestructionBridge. Measured: adding 5,000 parts took 8.18 ms with 8 listeners against 1.21 ms with none, before dispatch. A 7.5k-instance map swap therefore spikes by tens of ms. One shared dispatcher would fix it.
6. **Per-frame attribute writes during some abilities.** `StunnedUntil` is re-written every frame in some holds (SpiderCombat, DarthVader, GreenLantern), as are `FlashPresentationSpeed`, `SupermanFlightPitch`, `ChannelPitch090` and `FlightPitch090`. These are bounded by ability length; thresholding them would change visuals slightly.
7. In Studio, check that `Workspace.PlayerCharacterDestroyBehavior` is Enabled. Plugins cannot read it. When it is enabled, Roblox destroys old characters, so per-character connections cannot outlive them.
