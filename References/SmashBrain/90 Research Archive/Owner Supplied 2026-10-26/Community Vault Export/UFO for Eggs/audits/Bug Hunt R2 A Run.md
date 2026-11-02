> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
round: 2
seat: bug hunter A (Opus, READ-ONLY)
updated: 2026-10-23
---
# Bug Hunt R2 - Area A: run state machine, guardians, camera, launch

Code at HEAD 05ab431. Files read: UfoRunServer (all), UfoRunPhases (all), UfoRunCarry (carry, template, park), UfoGuardianServer (1-200), UfoRun client (camera helpers 150-330, cleanup/begin 440-520, timing 530-640, cabin 340-400, launching head 1090-1115, emerge/extract camera 1360-1730, results 1740-1900, nearPad/Launch 1920-1960, hidden chars 2125-2160, noGlow 2338-2366), UfoEscape (grace, hold cue, camera pull, connects), UfoClient tutorial steps + oneHint + goalTick, UfoSim.newGuardian, UfoWorldBuilder pads/line, UfoConfig C.RUN/C.TIMING.
Skipped: everything already in R1 A Run / R1 Verified / R1 Integration.
**Labels:** all code trace. No Studio run (I don't hold the lock).

**Result: 0 HIGH, 0 MED.** 3 LOW.

## R1 fix regression checks

| fix | verdict | evidence |
|---|---|---|
| 038abd7 A1 `R.cabinOn = nil` in cleanup | OK (code; integrator VERIFIED live) | UfoRun:456. The only writer is still :1108. The copy and its RenderStepped live in R.jan (:375-376), so the next run can't stack a 2nd copy. A Resync replay of onLaunching hits ensureUfo's early return and `cabinOn` stays true, so no duplicate. |
| 038abd7 A2 `R.timingElapsed` raw-elapsed gate | OK, one small leftover (row 3) | UfoRunPhases:160-182. Client and server use the same clock (`U.now` = `F.now` = GetServerTimeNow; UfoUI:176, UfoServer:94). The client only sends at t >= 0.15 (UfoRun:601), so the raw server elapsed is at least 0.15 plus the one-way delay, and "early" can now only fire on clock-sync error. Comp is floored at minDelay. Good. |
| 038abd7 A3 shield on Escapes 0, Launches <= 3 | OK | UfoGuardianServer:81-84, :106. Launches is counted at resolve (UfoRunPhases:262), before any chase, so it is always >= 1 here. All selftests pass explicit escapes. The same Escapes key is used by escapeGrace (:385), firstEgg (UfoRunServer:449) and the extract plan firstRun (:357). Consistent. |
| 7b67d0a launch line | OK | Server UfoRunPhases:64-65 and client UfoRun:1937-1938 use the same rule (distance <= PAD_MAX_DISTANCE 22 and hrp.Z < LAUNCH_LINE_Z 28.2). Pads are 16x16, unrotated, at z 8 (UfoWorldBuilder:1157, M.padPos), so the whole pad is on the pad side. The line is `H.safeStrip(BAND_Z + 0.2)` = 28.2 (WorldBuilder:1149), which matches. R.toPad (UfoRunServer:368-374) stands you at z -8, 16 studs out: Board is accepted after every fail/abort. No PAD_FIRST_N left (only the selftest's `== nil` check). `line0` in UfoRunTests is in scope at its restore (:499). The goalTick change (UfoClient:698) only drops a hidden target when a `where` exists. The live pad CFrame and line are still UNVERIFIED (one Studio read). |
| 5f02028 escape grace | OK live; latent LOW (row 1) | With grace > 0 the guardian stays an Emerge record. Q.tick keeps it while Escaping (Guardian:166-171) and never steps it or catches. R.later (stamp re-checked) then runs R.chaseNow, which re-checks `run.state == "Escaping"` and `chased`. Death, leave or a fail in the grace cancels it through the janitor and stamp. HOLD cue and camera pull: jan-owned, nil-guarded (`g.pos`). The client's grace clock (`t0 = U.now()` on Fx receipt) lags the server by one-way latency only: the camera eases back about 1 RTT late. Cosmetic. |
| 9d4f200 camera pickCam | OK; perf LOW (row 2) | UfoRun:200-243. The shared `camRay` filter is reset by clearCam on every use. `st.yaw = 0` is truthy, so the cache works. A focus at gFrom/bbox centre is never underground at the shot (`look = gPos or gFrom`, and the rig sits 400 studs down only before the burst, when gPos is nil). EggRunTag is gone and server CarryTag `Enabled = false` (UfoRunCarry:99). Owner removal kept. |

## Findings

| # | Sev | File:line | Trigger | What goes wrong | Confidence |
|---|---|---|---|---|---|
| 1 | LOW (latent, config-only) | UfoRunPhases.luau:410-414 (`if grace <= 0 then R.chaseNow(...)`) with :392 | Set `C.RUN.ESCAPE_GRACE` (or `_FIRST`) to 0 in UfoConfig/TUNING. Live values are 1.0 / 2.5, so it doesn't happen today. | With grace 0, R.chaseNow runs BEFORE `F.transition(p, "Escaping")` (:419). run.state is still "Extracting", so it returns nil without setting `chased`, and no R.later is scheduled (:422 only when grace > 0). The guardian stays an Emerge record for the whole escape. It never chases or catches, and every run is a free escape. Fix: in the grace <= 0 case, call R.chaseNow after the transition. Or schedule `R.later(p, run, grace, ...)` whatever the grace, and send `spawnPos` from em. | HIGH that the logic is as described (state check at :392); LOW impact while the config stays > 0 |
| 2 | LOW (perf, short) | UfoRun.luau:207-243 (R.pickCam / camClear), called every frame at :1697 and :1711 | Pickup count-up or guardian shot where every candidate is blocked, e.g. a lane between dense pines or a wall-side landing. | Each frame: 16 candidates, each with up to 6 raycasts, a `table.clone` and a GetPartBoundsInRadius, then the clearCam fallback. That is about 100 raycasts plus 16 overlap queries per frame for the ~3-5 s shot. A frame-time spike on low-end phones, with no leak and no error. A cached-angle miss also re-scans every frame. Fix: when nothing is clear, cache "none" for ~0.25 s (e.g. `st.until`) before scanning again. | MED (cost is certain; real frame impact UNVERIFIED) |
| 3 | LOW (residual of R1 A2) | UfoRunPhases.luau:182 (`tm.submitted = false; return "early"`), UfoRun.luau:602 (`sess.sent = true` for good) | GetServerTimeNow on the client runs ahead of the server's by more than the packet's one-way delay (clock-sync error), and the kid taps in the first ~0.15-0.2 s. | Server "early" still un-submits silently. The client never re-arms, so the meter stays frozen until the timeout, which gives WEAK. A2 shrank the window to clock-sync error only, but the lockout path is unchanged. Fix if wanted: on "early", resolve at minDelay anyway (the client has already committed), or fire an Fx so the client re-arms. | LOW (it needs a sync error; ASSUMED rare) |

## Hard checks (area A, new code since R1)
1. Connects: new ones are pickCam (none), HoldCue (jan), grace pull (none), CabinAvatar RenderStepped (R.jan). Guardian bone Heartbeat (UfoRun:1330) self-disconnects plus R.jan. hookChar `Died` dies with its character. hiddenChars is cleared on Destroying, or on InUfo becoming nil (R.restore clears it on death/abort). OK.
2. Remotes: Board (choice validated, plus the new line rule), StopTiming (A2 path), Resync (2 s cooldown), EscapeState: unchanged since R1. OK.
3. Yields: none in the run handlers. Grace and chase go through R.later (stamp + runs[p] check). OK.
4. Player tables: runs, lastEnd, forceBand, padOverride, suspect, saveAt, savePending, ghostOf, parked, parkedPad, parkHold and the guardian `active` are all cleared in R.leave / onLeaveFns. A Failed-state leave cancels the END_HOLD timer through `r2.janitor.clean()` (UfoRunServer:609), even though R.cleanup is already marked cleaned. OK.
5. Shown numbers: the grace length and cue come from the server Fx (`grace`, `cue`). The Launch button and server Board share one rule. OK.
6. Exits: grace adds no new stuck state. Escaping keeps its 180 s watchdog timeout and HOME_STUCK. Row 1 is the only latent hole.
7. FindFirstChild: R.board `seat` is guaranteed by R.tierModel. pickCam excludes nil-safe (`if x then`). OK.

## Looked at, not bugs
- Tutorial first escape now shows the objective line "RUN! / Hold W to RUN!" (UfoClient:322, bottom at y 0.88) plus the new centre "HOLD W ▲" (UfoEscape:318, y 0.42). They don't overlap. oneHint only hides "Help". This is a second instruction for the same thing (the R4 "one hint per moment" rule), but 5f02028 added the cue on purpose: a design call, not a bug.
- RUN! pop (y 0.3) only shows at Escapes >= 10 (HINT_RUNS), and the cue only at Escapes < 3, so they never stack.
- Server ParkGlow neon disc (UfoRunCarry:225-232) is still built, but every client hides it (R.noGlow on Runtime.UFOs and ParkedUFOs ChildAdded, plus a 1 s re-run). With StreamingEnabled, a glow part streaming in later than 1 s would show. ASSUMED fine (the place's streaming setting was not checked).
- Edge-of-reach Launch: client hrp vs server hrp lag can show the button and then toast "Walk onto your launch pad!" at exactly 22 studs. Harmless and self-explaining.
- `resynced` (UfoRun:1916) recovers a broken client run only once per session. That is a client-error path only.
- Leaving or respawning during the Succeeded cabin hold: homeNow still restores, moves and carries on the new character, or is cancelled on leave. The egg was already in PendingEggs before. OK.
