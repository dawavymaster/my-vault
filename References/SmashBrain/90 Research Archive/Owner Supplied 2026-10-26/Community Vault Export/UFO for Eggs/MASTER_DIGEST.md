> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: digest
phase: 0
status: draft
updated: 2026-10-15
source: "[[MASTER_PROMPT_FULL]]"
tags: [digest, ufo-for-eggs]
---
# UFO for Eggs - master digest

Read this + ONE relevant Part of [[MASTER_PROMPT_FULL]] (line ranges below). Never reload the whole prompt (Part 0.8, lines 213-255).
Conflicts with the existing design / Swoozy template: [[CONFLICTS]]. Index: [[00_INDEX]].

## 1. Locked sequence (top, lines 5-7; never change, C.3 line 3886)
TRAIN -> BOARD UFO -> TIMING MINIGAME -> AUTOMATIC LONG-DISTANCE LAUNCH -> UNDERGROUND EGG EXTRACTION -> MANUAL AERIAL ESCAPE -> RETURN TO START -> CARRY EGG TO PLOT -> HATCH ANIMAL -> EARN MONEY -> UPGRADE -> REPEAT.
No crane, no "hold to extend outward" (obsolete, Part 3.1 line 433). Plots clustered at the START of the strip, never along it (Part 5, line 625).

## 2. Honesty rules (Part 0.2, lines 81-95)
1. Never claim an unverified capability (check tools first).
2. Labels everywhere: `VERIFIED` (ran it, say how) / `UNVERIFIED` (wrote it, couldn't run) / `ASSUMED` (design belief).
3. Never invent analytics, CCU, revenue, trends, competitor internals.
4. Never fail silently: `TODO(phaseN)` + Studio `warn`.
5. Never fabricate Roblox APIs; verify in docs or mark `UNVERIFIED`.
6. Never copy other games' assets, models, UI, scripts, maps, animations or exact balance numbers.
7. Never expand scope: ideas go to [[IDEAS_BACKLOG]].
8. Never leave the player stuck: clean camera, controls, character, UFO, guardian, tweens on every exit.

Priority (Part 0.3, lines 97-105): Roblox ToS/policy > locked sequence > master prompt > **owner's later chat** (says once if it breaks a non-negotiable, then obeys) > Claude's preference.
Owner = beginner, solo, Windows, wants real editable Studio map (not runtime-generated), plain English, <= 5 batched questions each with a default (Part 2, lines 358-419).

## 3. Key numbers (Part 7, lines 889-1111; all `ASSUMED`, full table in [[TUNING]])
- **Range** (7.1, 893-925): `MaxRange = 300 + 12 * thrust^0.95` (+ `rangeMultiplier` 1.0). Thrust 0 = 300, 60 = 887, 150 = 1,701, 1,150 = 10,002. Perfect needs Forest 116 / Desert 346 / Frozen 681 / Dino 1,125.
- **Timing** (7.2, 927-950): STANDARD period 1.60 s, startDelay 0.25, maxDuration 6.0, minInputDelay 0.15, latencyCompCap 0.12; bands RED 0-0.35 x0.50, YELLOW 0.35-0.70 x0.75, GREEN 0.70-0.90 x0.90, PERFECT 0.90-1.00 x1.00. ASSIST (first 3 launches, after 3 WEAK): period 2.40, bands 0.20/0.40/0.75. Triangle wave, half-open bands, 1.0 = PERFECT.
- **Landing** (7.3, 952-961): `intended = MaxRange * rangeMult * timingMult`; snap DOWN to the greatest extraction site <= max(intended, firstSite). Assert landing <= MaxRange.
- **Launch** (7.4, 963-985): duration `clamp(2.8 + d/1100, 3.2, 14)`, MAX_CRUISE 1,100 st/s, accel 0.22, decel 0.28 (trapezoid `s(u)`), cruise alt 60, hover 26, liftoff 6.
- **Escape** (7.5, 987-1017): `MaxFlightSpeed = 90 + 12 * fs^0.65`; accel 120, brake 160, turn 150 deg/s, alt 18-90, climb 40, bank 15, corridor half-width 260. Recommended FS: Farm 0, Forest 10, Desert 50, Frozen 110, Dino 200.
- **Guardians** (7.6, 1019-1031): pursuit 63 / 122 / 214 / 306 / 416 st/s; catch radius 16-13; catch = 0.20 s inside radius; Farm has 1 shield hit and no lunge.
- **Eggs** (7.7, 1033-1051): rarity weights per zone (Farm 70/22/7/1/0/0/0); mutation Normal 92 / Golden 7 / Rainbow 1 (x1/x2/x5); size Small 15 / Normal 70 / Large 12 / Huge 3 (x0.8/1/1.35/1.8).
- **Income** (7.8, 1053-1075): `RARITY_BASE {1,3,10,40,160,700,3000} * ZONE_MULT {1,2.5,6,15,40} * mutation * size`. 35 original species; slice = Wobblechick only.
- **Upgrades** (7.9, 1077-1095): ThrustTraining 50 x 1.55^L (20 lv, +0.5x/lv), FlightTraining 80 x 1.55^L, Handling 400 x 1.75^L (10 lv, +4%), PenCapacity 4 -> 12 slots {500 ... 3.5e7}, UFOTier {0, 2.5K, 25K, 250K, 2.5M}. Training: Thrust 2.0/s, Flight 0.8/s, tick 0.5 s.
- **Pacing** (7.10, 1097-1109): first Thrust <= 10 s, first launch <= 60-90 s, first hatch <= 3 min, Forest egg 8-12 min, Desert 30-45 min, Frozen 2-3 h, Dino 6-10 h. Known tension: training alone is far faster (Part 18.3, lines 1756-1767) - resolve with the sim, not gut feel.
- World (Part 5, 623-779): forward = -Z, start line z = 0, lanes x = +-20/60/100 (40 apart), Safe Gate at distance 60, zones Farm 0-1,400 / Forest -3,400 / Desert -6,200 / Frozen -9,800 / Dino -14,500; markers every 250; plot <= 9 s walk to pad.

## 4. Run state machine (Part 8, lines 1113-1171)
One server Run per player; client only mirrors (`RunStateChanged`, snapshot wins).

| State | Next | Timeout |
|---|---|---|
| Idle | Training, Boarding | - |
| Training | Idle, Boarding | - |
| Boarding | Timing, Aborted | 5 s |
| Timing | Launching, Aborted | 8 s |
| Launching | Extracting, Aborted | duration + 3 s |
| Extracting | Escaping, Aborted | 8 s |
| Escaping | Succeeded, Failed, Aborted | maxEscapeSeconds (cap 180) |
| Succeeded | Delivering | - |
| Failed | Idle | - |
| Delivering | Idle | none (persisted) |
| Aborted | Idle | - |

- `Run:transition()` is the only state writer; asserts the table; fires Signal + client message.
- Death in Boarding/Timing = abort, no penalty; in Extracting/Escaping = Failed, only the carried egg lost.
- Aborted: full cleanup, no reward. Delivering eggs are kept.
- Run record fields (8.2, 1133-1151): runId, userId, state, stateEnteredAt, laneIndex, ufoTier, timing, launch, egg, escape, result, rewardClaimed, janitor.
- One run per player, pad lock, rewards keyed to runId/eggId (8.4). Watchdog every 5 s (19.5).
- Guardian sub-machine: Dormant -> Awakening -> Chasing -> Telegraph -> Lunging -> Recovering; Caught / GivingUp / Gone (Part 15.2, 1527-1539).

## 5. Remote catalog (Appendix A, lines 3780-3823)
Client -> server (all validated + token-bucket rate-limited via `Net.onServer`, Part 19.2 lines 1828-1849):
`ClientReady` (1/10 s), `RequestTrainStart {station}` (Idle, 2/s), `RequestTrainStop` (Training), `RequestBoard` (Idle/Training; lane from plot), `RequestStopTiming {sessionId}` (Timing; NO band/score), `EscapeState` UNRELIABLE `{seq,x,y,z,yaw,speed,clientTime}` (Escaping, 20/s, < 900 bytes, buffer-packed), `RequestPlaceEgg {eggId?}`, `RequestPurchaseUpgrade {upgradeId}`, `RequestReleaseAnimal {slotIndex}` (Phase 7), `RequestSetSetting {key,value}` (whitelist), `RequestResync`.
Server -> client: `ProfileSnapshot`, `StatUpdate`, `TrainingTick`, `RunStateChanged`, `BoardingStart`, `TimingStart`, `TimingResult`, `LaunchStart`, `ExtractionStart`, `EscapeStart`, `GuardianSnapshot` UNRELIABLE ~15 Hz, `Correction`, `RunResult`, `HatchStart`, `RunBroadcast`, `RunEnded`, `Notice`, `ZoneMilestone`.
Reason codes: ok, rate_limited, bad_args, wrong_state, not_owner, cooldown, invalid. No client->server RemoteFunctions. Honeypot remote + direction check, never auto-kick/ban (19.6, 1885-1891). Threat table 19.3 (1855-1874).

## 6. Phase plan + exit gates (Part 33, lines 2626-2703)
Each phase: working feature, docs updated, tests run or honestly marked, "How to see it working" block, tag/saved version. Never start the next phase before the gate passes. Vertical slice = Phases 0-6: 1 plot, 1 lane, short strip, 1 egg zone, 1 guardian (Honkzilla), 1 animal (Wobblechick).

| Phase | Scope | Exit gate |
|---|---|---|
| 0 Inspect + plan | discovery, docs, scaffold + bootstrap, research, ARCHITECTURE, map method | Play shows server + client bootstrap log; lint runs; all docs exist; honest toolchain table |
| 1 Thrust training | 1 plot, ThrustStation, server ticks, profile (mock then real), HUD Thrust + Range, map M1-M2 | T-001..T-006; hostile harness on training remotes; Thrust persists over rejoin |
| 2 Boarding + timing | Tier 1 UFO, pad, boarding (full + Quick), meter STANDARD + ASSIST, TimingMath, LaunchMath; stop where Launching starts | T-010..T-013, T-020..T-026; unit tests; timing_sim |
| 3 Auto launch | replica spike (decision logged), s(u) flight, camera, HUD, hover, focus proxy/streaming, Farm first 600 studs (M4) | T-030..T-035; landing agreement; no stuck camera; frame time recorded |
| 4 Extraction | server egg roll (Farm), beat sheet High + Low, containment, server-timed -> Escaping | T-040..T-044; 100-extraction leak test; mobile budgets |
| 5 Escape + guardian | 3 input schemes, EscapeState validation, Flight Speed station, chase cam, escape HUD, Honkzilla + GuardianSim + shield, Safe Gate, success/fail, guardian_sim report | T-050..T-063; teleport/speed exploit tests |
| 6 Plot collection | carry, place, hatch, Wobblechick, income, cash HUD, Thrust Training upgrade, pen capacity, save animals + pending eggs | T-070..T-073, T-080..T-082, T-090..T-094; first-minute script timed |
| SLICE GATE | report, small-things list, Round 1 playtest pack (Part 35), go/no-go note | **wait for owner** |
| 7 Content | Forest/Owl, then Desert, Frozen, Dino; all animals, mutations, sizes, upgrades, tiers, index, sound/VFX, sim reconcile, retention one by one (owner approval between groups) | sim vs targets table; guardian success table; art review |
| 8 Production | multiplayer stress, touch/gamepad, data soak, hostile run, perf (24.6), analytics, monetization (Part 29) | Appendix C release checks |

Map sessions M1-M8 (33.1, lines 2688-2701). First hour protocol: Part 34 (2705-2721).

## 7. Section pointers (Part -> lines)
| Part | Topic | Lines |
|---|---|---|
| 0 | Operating contract, vault/graphify, usage, learning loop | 59-289 |
| 1 | Pitch, pillars, audience (16+ first, Part 37.2), beat map, metrics | 291-356 |
| 2 | Owner profile, machine, real-instance map rule, placeholders `PLACEHOLDER_*`, talking style | 358-419 |
| 3 | Toolchain (Rojo/Rokit/Wally/ProfileStore), repo layout, MCP split | 421-550 |
| 4 | Research protocol + first-minute observation checklist (4.4) | 552-621 |
| 5 | World: axes, zones, lanes, virtual extraction sites, Safe Area, plots, hierarchy | 623-779 |
| 6 | Art bible: palette, UFO tiers, eggs, animals, guardians, fonts | 781-887 |
| 7 | Numbers | 889-1111 |
| 8 | Run state machine | 1113-1171 |
| 9 | Training (Engine Test Cradle, Hover Ring) | 1173-1233 |
| 10 | Start line + boarding (1.2 s) | 1235-1276 |
| 11 | Timing minigame protocol | 1278-1325 |
| 12 | Auto launch: replica pattern, timeline, camera, HUD | 1327-1380 |
| 13 | Extraction beat sheet (3.0 s), perf, anti-tamper | 1382-1434 |
| 14 | Escape: tank steering, FlightModel.step, validation, camera, HUD | 1436-1516 |
| 15 | Guardians: sim, lunge, shield, tuning sim, frustration assist | 1518-1597 |
| 16 | Success/failure, PendingEgg, idempotency, cleanup checklist | 1599-1659 |
| 17 | Carry, place, hatch, animals, income, index, pens | 1661-1728 |
| 18 | Economy, upgrades, tension, economy_sim | 1730-1809 |
| 19 | Networking + security | 1811-1893 |
| 20 | Data: principles, schema v1, migrations | 1895-1955 |
| 21 | UI/UX: HUD regions, screens, visibility by state, copy | 1957-2042 |
| 22-23 | Audio list, VFX inventory + budgets | 2044-2138 |
| 24 | Performance + streaming | 2140-2191 |
| 25 | Multiplayer (6 players = 6 plots) | 2193-2217 |
| 26 | First-minute script | 2219-2258 |
| 27 | Telemetry funnels/events | 2260-2308 |
| 28 | Retention (GATED) | 2310-2336 |
| 29 | Monetization (GATED, Phase 8), offer system | 2338-2412 |
| 30 | Tests (matrix -> [[TEST_CHECKLIST]]) | 2414-2517 |
| 31 | Edge cases | 2519-2543 |
| 32 | Coding standards, quality gates, git | 2545-2624 |
| 33-34 | Phases, first hour | 2626-2723 |
| 35 | Real playtest plan | 2725-2927 |
| 36 | Mentor lessons (claims, verify) | 2929-3134 |
| 37 | Verified research (discovery, Kids/Select, MCP, paid random, net facts) | 3136-3211 |
| 38 | Research library (DataStore limits, Script Sync, receipts, references, server size, toolchain, Configs, Server Authority) | 3213-3679 |
| 39 | Reference teardown + "Planet Pip" original design, originality test | 3681-3778 |
| A-C | Remotes, glossary, final checklists | 3780-3888 |

## 8. Never-do (Appendix C.3, lines 3873-3886)
Trust the client for outcomes; save per tick; leave camera/controls modified; destroy a secured egg; claim untested results; copy assets/balance; add scope silently; skip the vault; block progress behind Robux or prompt during runs; generate the map at runtime; edit synced scripts via MCP or insert unreviewed Toolbox scripts; change the locked sequence.
