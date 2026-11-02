> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: tasks
phase: 1-6
status: ready
updated: 2026-10-15
tags: [tasks, ufo-for-eggs]
---
# Build tasks - vertical slice (1 plot of 6, Farm first 600 studs, Honkzilla, Wobblechick)
Every agent: follow `C:\Users\<user>\Notes\Roblox\.tools\UFOForEggs\AGENT_BRIEF.md`; APIs, names, Act/Fx/State, run machine, selftests = that folder's `CONTRACT.md` "GAME-SPECIFIC: vertical slice". Code in `.tools\UFOForEggs\`. Commit only your owned files.
Reference: no footage of the animal-chase Throw an Egg (DECISIONS 2026-10-15) - use its page facts + the tsunami version for layout/feel; never copy numbers/names/art.
T1-T4 run in parallel, file-only (NO Studio). T5 is the ONLY task that touches Studio. Code against the CONTRACT signatures, not against each other's files.

| Task | Owns (only these) | Forbidden | Depends on |
|---|---|---|---|
| T1 MATH | UfoMath.luau, UfoSim.luau, local\run_tests.luau, UfoConfig.luau (new section `-- ===== MATH (2026-10-15) =====` only: C.Features, C.CashName, C.WORLD, C.SLICE, C.ZONES, C.RANGE, C.TIMING, C.LAUNCH, C.FLIGHT, C.GUARDIANS, C.EGGS, C.ANIMALS, C.UPGRADES, C.TRAINING, C.RUN) | every other file; Studio | nothing |
| T2 SERVER-PLOT | UfoTrainServer.luau, UfoPlotServer.luau, Install.luau (plug-in lists: add Train/Plot/Run/Guardian server + Train/Plot/Run/Escape client + `UfoMath`/`UfoSim` into ReplicatedStorage; drop Loop), UfoServer.luau (ONLY the loader `C.Features` skip line; core Setting whitelist + QuickBoarding) | UfoRun*/UfoGuardian*, all client files, UfoConfig, Studio | contract (T1 APIs) |
| T3 SERVER-RUN | UfoRunServer.luau, UfoGuardianServer.luau | Plot/Train servers, UfoServer, Install, client files, UfoConfig, Studio | contract (T1 APIs, T2 seams F.plotOf / F.padOf / F.addPendingEgg / F.stopTraining) |
| T4 CLIENT | UfoTrain.luau, UfoPlot.luau, UfoRun.luau, UfoEscape.luau, UfoHud.luau (Features gating, Cash label, top-centre Thrust + Range bar), UfoClient.luau (loader `C.Features` skip, tutorial steps = F.ONB names) | all *Server.luau, UfoServer, Install, UfoConfig, UfoUI.luau (read only), Studio | contract (Fx/State/Act tables) |
| T5 WORLD + INTEGRATION | UfoWorldBuilder.luau (rewrite), studio.lock, the place file `UFO for Eggs.rbxlx` | every other .luau | build: none; integration: T1-T4 CHECK PASS |

## T1 MATH - pure modules + tests
Write UfoMath + UfoSim exactly per CONTRACT signatures (`--!strict`, no Instances/services/yields). Config values = TUNING.md (Farm only, but tables keyed by zone). Add Lune suites `math`, `sim`, `timing_sim`, `guardian_sim` (fast mode = math + sim).
Accept: `check.ps1` CHECK PASS; suites print: landing <= maxRange over 10k random cases; band edges 0.35/0.70/0.90/1.0 exact; s(u) monotonic, s(0)=0, s(1)=1; checkEscape rejects teleport / overspeed / altitude / NaN; gateCrossed no tunnelling at 2,000 st/s; guardian earliest catch >= 4 s, shield once; Farm egg odds within 1 % (100k); first egg = Wobblechick Common Normal Normal; RUN table == MASTER_DIGEST 4; timing_sim STANDARD PERFECT 10 % +- 2 (report ASSIST); guardian_sim FS 0 bot escapes sites 250 + 450 >= 95 % (report table into STATUS.md, label VERIFIED-Lune).

## T2 SERVER-PLOT - training, plots, eggs, animals, income, upgrades, flags
Plot claim/release (Plot1; no plot = toast), RespawnLocation, OwnerSign, owner-only ProximityPrompts (stations, HatchSpot, UpgradePads). Train: one 0.5 s loop for all trainees, revalidate every tick (14 studs, alive, Training state, owner), stop after 2 bad ticks, Fx "Train", milestone Fx. PlaceEgg / hatch / Animals spawned from UfoAssets.Wobblechick into Runtime.Animals on Pens slots, income 1 Hz with carry, Upgrade (3 ids). F.fill/F.view fields per contract. F.ONB names. Seams F.plotOf / F.padOf / F.hatchSpotOf / F.addPendingEgg / F.stopTraining / F.isTraining.
Accept: CHECK PASS; `F.selftests.Train` + `F.selftests.Plot` cover every Train/Plot row of the contract selftest table; grep shows no number literals for tuning values (all from C.*); Install.luau compile-checks the new files.

## T3 SERVER-RUN - run state machine, timing, launch, extraction, escape, guardian
F.transition as sole writer (asserts S.canTransition), Board -> Boarding (seat in UFO_Tier1 clone) -> Timing (Part 11.2 protocol, submitted before yield, early tap ignored, timeout = WEAK) -> Launching (wait duration, character anchored + InUfo) -> Extracting (egg rolled with F.rng, 3.0 s) -> Escaping (EscapeState via S.unpackEscape + S.checkEscape, Correction, gate + min time) -> Succeeded/Delivering (rewardClaimed first, F.addPendingEgg, carry egg, throttled save) / Failed / Aborted; janitor on every terminal state; death + leave + BindToClose; 5 s watchdog. Guardian plug-in: one 15 Hz loop, S.guardianStep from server positions only, `Snap` to owner, F.runEvent. Studio-only test cmds: `thrust n`, `band PERFECT|WEAK`, `skip` (timers), `escape` (fake packets to gate).
Accept: CHECK PASS; `F.selftests.Run` + `F.selftests.Guardian` cover every Run/Guardian row (illegal transitions, StopTiming double/stale/early, Board refusals, success once per runId, no Runtime children after death/leave, catch only from server pos, shield once, GaveUp at gate).

## T4 CLIENT - render only, sends only contract Act kinds
Train: owner-only prompt display, local ThrustCradle/HoverRing, floating +THRUST (#FF9A1F) / +SPEED (#2DA8FF), STOP button. HUD: top-centre Thrust + "Range: N", Cash bottom-left, gating per C.Features. Run: boarding view, timing meter (Part 11.1 geometry, ContextActionService, one StopTiming per session, server band wins), launch replica from Fx data + camera, extraction FX (EggLid). Escape: UfoSim.flightStep locally, S.packEscape at 15 Hz on `EscapeState`, Correction rubber-band, chase cam (Part 14.4), SAFE IN distance, guardian rendered from `Snap`, threat DANGER <= 60 / CLOSE <= 130, EGG SECURED / EGG LOST (<= 1.5 s). Plot: PLACE EGG button within 30 of HatchSpot, hatch reveal card, pens-full message, upgrade pad price labels. Hide characters with attr InUfo. Full Part 16.6 cleanup (camera, binds, HUD, clones) on every terminal Fx.
Accept: CHECK PASS; grep: every `FireServer(` kind is in the contract Act table; no client file decides an outcome or writes a stat; one cleanup function per run reachable from Failed/Aborted/Idle; all tap targets >= 44 px.

## T5 WORLD + INTEGRATION - the only Studio task
Build: rewrite UfoWorldBuilder.luau to make the CONTRACT World tree + ReplicatedStorage.UfoAssets placeholders as real, named, anchored instances (MP 2.3 method 1: run in EDIT through MCP execute_luau, crash-safe build-new-then-swap, never installed into the game, no runtime map generation). Remove template Gachas/Leaderboards pieces. StreamingEnabled false (D-11 PROPOSED). Lighting untouched (owner). Save after the build.
Accept (build): a name-audit script in Edit prints PASS for every contract name/tag/attribute; Plot1 door -> Pad1 <= 200 studs; corridor |x| <= 300 flat and empty above Y 2; `roblox-map-checker` on SafeArea + Farm strip has no top-rank issue; screenshot (Studio parked off-screen) saved to the vault; saved.
Integration (after T1-T4 CHECK PASS): take studio.lock, install via Install.luau (Edit), HttpEnabled false after, play < 5 min: `ServerStorage.UfoTest selftest` PASS, console clean, one scripted run Idle -> Train 10 s -> Board -> Timing -> ... -> PlaceEgg -> income ticks (log the first-minute times), stop play, save, delete lock. Then `roblox-ui-checker` on phone + PC. Report VERIFIED/UNVERIFIED per item in STATUS.md.

## Order
T1, T2, T3, T4, T5-build at once -> each CHECK PASS + commit -> T5 integration -> fix round (owners fix their own files) -> SLICE GATE report, wait for the owner.
