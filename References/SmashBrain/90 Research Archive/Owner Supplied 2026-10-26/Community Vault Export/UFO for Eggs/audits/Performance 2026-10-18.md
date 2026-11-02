> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Performance 2026-10-18 (PERF seat, Studio Edit counts, before-state)

Seat: performance (TAE Compare R10 scored performance 4/10). Studio: `Ufo For Eggs`, Edit mode, studio.lock held by PERF 14:50:10 and released after the counts. No place or code changes this session: the trim and LOD work is planned below, not done.

## 1. Before numbers (VERIFIED: Studio Edit counts, execute_luau, read-only)

| Scope | Count | Note |
|---|---|---|
| Workspace BaseParts | 14,289 | TAE R10 quoted 14,094 (Map Pass R6). My count includes invisible holders and anchors, so the two methods differ by ~195 parts. Budget is 14,000 (TAE). Over by 289 on this count, 94 on TAE's. Target <= 13,500 still holds either way |
| Workspace MeshParts | 188 | |
| Workspace Textures | 0 | Checker textures are not in the Edit world (H.BAKE_ALL on or stripped). Not a fill-rate problem in Edit |
| Workspace Particles / Lights | 1 / 1 | Negligible |
| ReplicatedStorage.UfoAssets BaseParts | 7,157 | 150 models, average 47.7 parts, largest SnowtailKitsune 96 parts |
| UfoAssets MeshParts | 2,179 | |
| UfoAssets Textures | 30 | |
| UfoAssets bevel "Frame" parts | 2,060 | Brief said 2,056. About 29 % of all animal parts |
| StarterGui instances | 0 | UI is built at runtime; Play count not measured |
| StreamingEnabled | false | Whole ~10,750-stud strip resident on every client |

## 2. Not measured this session (UNVERIFIED)

- Client frame time with 5 plots x 14 animals in Play.
- Client and server memory (Stats / GetTotalMemoryUsageMb).
- Low graphics preset frame time.
- Heartbeat cost of the income and run loops with 5 players.

These need a Play session (under 5 min, selftest first). Not run in this 10 min seat.

## 3. Biggest costs (ranked, from the counts)

1. Animal frame parts: 2,060 parts, all drawn for every animal in view and in every pen (StreamingEnabled off).
2. World decor and walls: 14,289 world parts, over budget.
3. Animal part count: 7,157 parts / 150 models. SnowtailKitsune (96) and the other heavy models are the first LOD candidates.
4. UI, particles, lights: negligible in Edit (1 particle, 1 light in the world; 0 StarterGui).

## 4. Plan (next seat, with the numbers above as the before state)

- World trim to <= 13,500 parts (about 800 parts off on this count): merge static decor per tile, drop hidden and inside faces, fewer far trees (lite pines already exist), CastShadow off on small decor (H.DECO already has it; check the rest).
- Animals: hide the Frame bevel parts on animals beyond LOD_NEAR (60 studs, UfoConfig.PET_WALK) and cull at CULL (120). Pets already have the LOD_HZ path in UfoPetWalk, so the frame toggle goes beside it.
- Measure in Play: 5 plots x 14 animals, low graphics preset, Stats memory, Heartbeat timings. Write the after numbers into this file.
- Streaming: keep off for this game size; revisit only if memory measures high.

## 5. After numbers

Not yet. Fill in section 2 and an after table when the Play measurement and the trim are done.

## 6. Hand-off (coordinator 14:50: trim to <= 13,500, animal LOD beyond ~80 studs, Play measurements)

- Done this session: counts only. No world, animal or config edit; nothing to commit (no code hunks changed).
- Not done: the trim (about 800 parts on the Studio count, or about 500 on TAE's), CastShadow sweep, far-tree thinning, animal LOD, and the Play measurements. Each needs a builder run in Edit, check.ps1, selftest, and a Play session, which does not fit one 10 min seat.
- LOD note: the existing UfoPetWalk LOD is LOD_NEAR 60 / CULL 120 (UfoConfig.PET_WALK). The ~80 stud line from the coordinator would be a new value; set it in UfoConfig, not in the code.
- Repo note: `UFO for Eggs` is not a git repo; the code repo is `.tools\UFOForEggs`. Commit there.

## 7. Session 2 (PERF seat, file side + Edit count)

- Studio Edit count (VERIFIED, read-only, 14:56): 14,289 world parts; 5,711 have CastShadow on, 2,395 of them on decor under 2 studs thick; 650 parts Transparency >= 1 (invisible holders / collision). Top groups: Leaves 2,395, Rock 1,925, Trunk 722, Leaf 553, Mound 387, Post 361, Pave 315, Bush 312, Arm 300, Tier 280.
- Done, committed in `.tools\UFOForEggs`: `eb39e46` animal bevel frames unparented beyond `C.PET_WALK.BEVEL_HIDE` = 80 studs (client only, parked back inside it); `de7aa21` decor under 2 studs casts no shadow (UfoWorldBuilder H.deco). check.ps1 CHECK PASS on both. Interpretation: the animal walk still slows at LOD_NEAR 60 and stops at CULL 120; the ~80 stud line applies to the bevel frames only.
- NOT done (UNVERIFIED): the world rebuild with these changes, the part trim to <= 13,500 (still 14,289 on this count), far-tree thinning, all Play measurements (frame time, memory, low graphics, Heartbeat cost). A rebuild wipes UfoAssets and needs a UfoModelBuilder run; the MODEL and POLISH seats held studio.lock during this session, so the rebuild and Play work wait for the next free lock.
- After numbers: none yet.

## 8. After numbers (PERF seat, session 3, lock 15:04-15:20)

| Measure | Before (s2) | After | Status |
|---|---|---|---|
| World BaseParts | 14,289 | 13,879 (-410) | VERIFIED (Edit count after Install WORLD=true) |
| World CastShadow on | 5,711 | 3,448 (-2,263) | VERIFIED (same count) |
| Animal parts / bevel frames | 7,157 / 2,060 | 7,157 / 2,060 | VERIFIED (UfoModelBuilder rebuilt 150 models; bevel LOD is runtime, not in the count) |
| Budget 13,500 | over by 789 | over by 379 | NOT MET |
| Selftest | 533 | PASS 533 (Play) | VERIFIED |
| Client frame (avg / worst, 4 s, 3 animals, tutdone seat) | not measured | 4.17 ms / 7.2 ms | VERIFIED once; not the 5 x 14 scenario |
| Memory (Stats:GetTotalMemoryUsageMb) | not measured | 9,513 MB | VERIFIED but this is the whole Studio process, not game-only; not comparable |
| Server Heartbeat cost | not measured | not measured (the 4.17 ms figure is the tick interval, not callback time) | UNVERIFIED |
| Low graphics comparison | not measured | not measured | UNVERIFIED |

- Trim analyzer (read-only, Edit): 0 of 8,737 opaque blocks sit fully inside another block, so there are no hidden inside parts to remove without visible change. 650 transparent parts are fence posts and rails (250 Post, 200 Rail), slots and labels; they look like collision barriers, so I left them.
- The remaining 379 parts need a visible decision: thin far Leaves / Rock prop clusters (Leaves 2,395, Rock 1,925), or the owner accepts a higher budget. Owner decision needed.
- Console during Play: sound asset permission errors ("not authorized to access Asset", about 40 IDs); pre-existing, cause UNVERIFIED; no errors from world or pet code.
- Still open: the 5 plots x 14 animals Play run (the harness fills only one player's plot; needs a multi-plot setup) and before/after shots at V46_world_*.

## 9. Session 4 (PERF seat, file side; Play measurements pending the studio.lock queue)

- Lock state at 23:55 UTC: `trainer-removal-followup` held it (fresh), `studio.next` names `invisible-hunt` next. PERF waits its turn; the watch takes the lock when it is free and the queue is clear.
- Done, committed in `.tools\UFOForEggs` `ce45475`: pet walk reads ReducedMotion at 1 Hz instead of allocating a pcall closure on every Heartbeat (UfoPetWalk.luau). check.ps1 CHECK PASS. Studio UNVERIFIED.
- Reviewed, already in place (no change needed): pet walk LOD (LOD_NEAR 60, FAR_BAND 120 at 6 Hz, CULL 200, LOW_HZ 30 at low quality), bevel frames unparented beyond BEVEL_HIDE 80, alive props and trees on a 2 Hz budget with a single Heartbeat, particles and auras capped by budget, billboards carry MaxDistance (40 to 600), autosave 60 s, income tick 1 s, ghost stream 10 Hz, guardian 15 Hz.
- Not done: StreamingEnabled (untested, needs plots/pens/runs/guardian checks, left off), bevel frame merge (visible change, owner said no noticeable change), world part trim below 13,500 (379 parts still need an owner decision), low graphics and 5 x 14 Play runs (not measured yet).
- Studio run (PERF seat, lock 00:12 to 00:2x UTC, VERIFIED): installed with Install.luau (ok, 55 files, HttpEnabled false), saved, selftest PASS 592 in Play, Play stopped and place saved again. Console: only the known asset permission errors (about 40 IDs, pre-existing) and UIBlox/AnalyticsService notices, no errors from pet walk or world code.
- Client frame, 6 s, single plot, `vis tutdone` seat (animals in pen reported 0 this run, so NOT the 5 x 14 scenario): avg 4.1 ms, worst 9 ms (1,439 frames). Stats:GetTotalMemoryUsageMb 5,101 MB is the whole Studio process, not comparable.
- Still NOT measured (UNVERIFIED): 5 plots x 14 animals (the test harness fills one plot only), low graphics preset, server Heartbeat cost with 5 players, game-only memory.

## 8. Measured 2026-10-19 (perf seat, TAE R12 row 9, Play session, 5 plots x 14 animals)

Setup: `vis fillall:14` (5 plots x 14 = 70 test animals, throwaway profiles, NoSave on, owner profile restored; a solo session has one tester, so 4 of the 5 pens are visual only). Commit `a59b056` adds the verbs. One Play session of about 4 min, selftest run after the measures, Play stopped, save sent. No code or world change for performance in this seat.

| Measure | Result | Tag |
|---|---|---|
| Client frame time, normal (QualityLevel set to 21, 25 s) | avg 4.17 ms (240 fps), p99 6.92 ms, max 14.47 ms | VERIFIED (RenderStepped dt) |
| Client frame time, lowest (QualityLevel set to 1, 25 s) | avg 4.17 ms (240 fps), p99 6.89 ms, max 11.70 ms | VERIFIED numbers, UNVERIFIED that the preset applied (the readback returned "?", and both runs are capped at 240 fps) |
| 16 ms budget on low | met with about 12 ms headroom at p99 | VERIFIED (same numbers) |
| Client memory | 4358 MB (normal), 4360 MB (low) | VERIFIED as read, but Stats:GetTotalMemoryUsageMb is the whole Studio process, not the game alone |
| Workspace BaseParts (incl. 70 test animals) | 18,197 (normal), 18,135 (low) | VERIFIED (GetDescendants count). Above the 14,000 TAE budget; this count also includes animals and the test pens |
| Server Heartbeat cost | avg 0.01 ms, p99 0.09 ms, max 0.14 ms | LIMITED: Stats.HeartbeatTimeMs looks like the engine step, not the scripts. Treat as UNVERIFIED for script cost |
| Join time | 8.67 s from PlayerAdded to the client command | ASSUMED: the stamp is at PlayerAdded and the command ran after the client was up; it is an upper bound, not a per-step timing |

Top 3 costs: NOT profiled this session (no MicroProfiler capture). The ranking in section 3 (animal bevel frames, world decor, heavy models) is still the working hypothesis, not a measurement.

Fixes: none. The frame budget is met on low (p99 6.9 ms < 16 ms), so the rule "fix only if over 16 ms on low" did not trigger. The part count (18k on this count) stays open for the world trim in section 4.

Open: the low preset did not read back, so repeat with a readback before the owner relies on the low numbers. Heartbeat cost needs a MicroProfiler capture for real script numbers.
