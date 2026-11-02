> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
round: 3
seat: bug hunter A (Opus, READ-ONLY)
updated: 2026-10-23
---
# Bug Hunt R3 - Area A: run state machine, guardians, camera, launch

Code at HEAD 4aa1534 (+ the working tree: UfoRun.luau differs only in whitespace / line endings at 555-580, UfoIndex is not area A).
Files read: UfoRunServer (all), UfoRunPhases (all), UfoRunCarry (carry, template, park), UfoGuardianServer (1-310), UfoSim (state table, timeouts, janitor, guardianStep, side clamp), UfoConfig (FLIGHT, GUARDIANS, EMERGE, emergeOf, escapeFly, RUN, TIMING), UfoRun client (camera 150-445, cleanup/begin, timing, zone bar 697-873, launching, extracting head, results, dispatch, death hooks, Launch button, multiplayer 2158-2368), UfoEscape (input, start, HUD, phase loop, chase cam), UfoPlotServer spawn hooks, UfoRebirthServer gate, UfoServer leaveSave / push.
Skipped: everything in R1 A Run, R1 Verified, R2 A Run and R2 Verified.
**Labels:** code trace, plus one local run: `local\check.ps1` = **CHECK PASS** (config_g 1867 checks, including the R2-D1 asserts) on this tree. No Studio run (I don't hold the lock).

**Result: 0 HIGH, 0 MED.** 2 LOW.

## 4aa1534 re-check (D1 soft wall per lane, Lagoon CatchRadius 11)

| item | verdict | evidence |
|---|---|---|
| `C.escapeFly` wall from `clamp(|homeX|, 58, 70)` | OK (VERIFIED Lune: check.ps1 PASS) | UfoConfig:1497-1505. `homeX` = the first step's `st.pos.X` = the server's escape start `d.pos` (UfoEscape:101-102) = `L.landX`. It survives the frame: UfoEscape:393 reassigns `st` from the returned table (which carries `homeX`), and the correction blend (:400-404) and speed boost (:396) edit that same table. `math.clamp` min 58 <= max 70, so no clamp error. |
| other `SOFT_WALL_FROM` readers | OK | Only UfoSim.flightStep (:64, now a no-op at the 70 hard clamp), the landing clamp (UfoRunPhases:192, 215-216) and UfoRunTests:442. No server catch or validation code reads it (checkEscape keeps CORRIDOR_LIMIT 78). |
| outer-lane UFO hugging x 70 with no pull: still catchable? | OK | The guardian centre is clamped to `80 - max(Box.W, Span)/2` (UfoSim:347-369). Its box then reaches `side + Box.W/2`: Farm 74.9, Forest 68.3, Desert 73.0, Frozen 69.8, Dino 78.9, Lagoon 70.1, Jungle 80, Candy 80, ZorbMoon 80. The UFO sphere at x 70 starts at 61.5, so every zone's box can still touch it. There is no uncatchable wall-hug. |
| Lagoon `CatchRadius = 11` | OK | `guardian()` only fills nil keys from GUARD_BASE (UfoConfig:611), so 11 sticks. The fairness floor `<= 13` (run_tests:910) holds. `C.spawnMinBack` grows by 1 to 79.6, still under Lagoon's back of 99 (StartGap 165 x 0.6), so the spawn is unchanged. No client code reads CatchRadius. TUNING.md:570 is updated. Stale comment only: UfoConfig:606 still says "CatchRadius 10 ... for every zone". |
| side effect: wall-side landings are now common | see rows 1 and 2 | `LATERAL = 30` (UfoConfig:1533) from lanes 2/5 (x +-42) now reaches the clamp at 70 (it was 58), and lanes 1/6 always start at 70. This also makes R2 row 2 (pickCam scans every frame when nothing is clear) fire more often. That is not a new row. |

## Findings

| # | Sev | File:line | Trigger | What goes wrong | Confidence |
|---|---|---|---|---|---|
| 1 | LOW (cosmetic, short) | UfoEscape.luau:605-621 (chase cam: `yawCf * CFrame.new(0, camOff.Y + close, camOff.Z + close)`, no scenery check) | 1) Escape from lane 1 or 6, which since D1 starts at x +-70, or from a scattered landing at x ~70 from lanes 2/5. 2) Steer inward (A/D, up to MAX_YAW 35 deg), or free-orbit the camera (RMB, touch drag, right stick). | The camera sits `24 + close` (up to 38) studs behind the UFO along its heading. Turning 35 deg away from the wall swings it 13.8-21.8 studs outward, to x 84-92, inside or behind the strip wall (x 80-88, top y 35.5, UfoWorldBuilder:121-123). The camera is at about y 33-47. The view is filled by the wall, or the UFO is hidden behind it, until the UFO has moved about 12 studs inward (~0.2-0.4 s). An orbit can hold it there. The pickup / guardian shots already use `R.pickCam` / `R.clearCam` (owner order 22d C6), but the chase cam has nothing. Fix (UfoEscape owner): `camPos = R.clearCam(st.pos, camPos)` before `R.camTo` (one raycast a frame), or clamp `camPos.X` to +-(80 - 2). | MED (geometry from code and builder numbers; UNVERIFIED in Studio) |
| 2 | LOW (cosmetic) | UfoConfig.luau:1469-1470 (`C.emergeOf`: `top.X = clamp(escapePos.X, -side, side)`) with UfoRunPhases.luau:192 (landing clamp now 70) | Any wall-side landing (row "side effect" above), in a zone whose `Span` is wide. | The guardian "pops up right behind the egg" (owner 2026-10-17) at `side`, not at the egg x. Side values: Desert 48.75, Dino 49.45, Lagoon 51.7, Frozen 52.05, Jungle 52.15, Forest 53.45, Candy 57.7, Farm 60.9, ZorbMoon 68.6. At landX 70 the crack and burst sit 10-21 studs inward and the chase starts on a diagonal. Before D1 the clamp at 58 kept this to <= 9 studs. Not a fairness issue (spawnMinBack is along z, and the offset only adds distance). Fix if wanted: keep the 58 landing clamp only for the egg site / emerge, or accept it as the wall rule (owner "guardians stuck in the walls" wins). | HIGH (code); impact cosmetic |

## Corners checked (no bug found)

**Death / reset in each state** (server `R.died`, UfoRunPhases:123-128; client `hookChar` + `Died` -> `R.cleanup`, UfoRun:1909-1915):

| state | server | client | result |
|---|---|---|---|
| Boarding / Timing | `Died` / `CharacterRemoving` -> `F.abortRun("Died")`. Janitor: the timers are cancelled, connections cut, the seat weld removed (LIFO: Seated is disconnected before `Sit = false`), the UFO destroyed. `toPad` is a no-op on a dead body (`R.body` needs Health > 0). | cleanup, the camera is restored, CAS binds go | OK. A StopTiming still in flight hits `stale` (runs[p] is nil after Idle). |
| Launching | abort; `InUfo` is cleared by `R.restore`. The egg was rolled and Launches +1, but no reward. | cleanup, CabinAvatar destroyed | OK |
| Extracting / Escaping | `R.fail("Died")`. `R.cleanup` -> `F.guardianStop`, so the Emerge or Chase record goes. Grace `R.later` is cancelled by stamp + janitor. | "Oops! Try again." feed, cleanup | OK |
| Succeeded / Delivering (cabin hold) | The janitor already ran in `R.succeed`, so there is no Died hook (on purpose). `R.homeNow` at CABIN_HOME 1.2 s: `restore` on the dead body, `toPad` / `toPen` / `carry` return on `R.body` = nil. The egg is already in PendingEggs. Finish -> Idle at max(DELIVER_IDLE, 1.4) s, before the 5 s respawn. On respawn: Plot `spawnAtPlot` (Idle), and the watchdog re-carries the egg (`runs[p] == nil` and pending > 0). | cleanup on Died | OK |
| Failed | The END_HOLD finish stands. | nothing left | OK |

**Leaving mid-run** (`R.leave` via onLeaveFns before the release save, plus the deferred PlayerRemoving backup): Boarding .. Escaping abort "Left" (Escaping -> Aborted is legal, UfoSim:17). Others get RunCast Aborted, then Gone, and `dropGhost`. Succeeded / Delivering keep the egg (already pending, saved by leaveSave), and `r2.janitor.clean()` cancels the homeNow / finish timers. Failed: the timer is cancelled and runs[p] is nilled by hand. The guardian `active`, ghostOf, focus, parked UFO and every R.* Player table are cleared. Running the second R.leave again is idempotent. The parked-UFO 0.5 s loop can't re-park a leaver (`R.park` checks `p.Parent`). OK.

**Two players' runs ending at once:** No shared mutable run state. Every table is per Player, and names carry the UserId (UFO_, Focus_, Parked_, Replica_). In the guardian loop, A's `R.fail` / `guardianStop` only nils A's key during the `pairs` walk (legal), and B's record is untouched. The watchdog loop is the same: the only additions to `runs` come from H.Board, never from inside a loop. A ghost index is freed only at Idle, so A's index can't be reused while A's replica is still drawn, and `dropGhost` clears `byIndex` only if it still points at that uid. A same-frame gate crossing vs a guardian catch is sequential Lua: whichever runs first changes the state, and the other sees `state ~= "Escaping"` and returns. Saves are per player (`R.save` throttle). OK.

**Zone transitions mid-flight:** The landing never leaves its zone (M.scatterLanding assert, plus the zone re-check in `R.landingOf`). The guardian keeps its landing-zone cfg across zones, as designed, and the lane walls are the same width everywhere. Rebirth, spawnAtPlot, toHub and autoPlace are all gated on runState Idle / Training (UfoRebirthServer:45, UfoPlotServer:637-645, 969). The zone bar `place()` / `highlight()` treats dist < 0 ("Safe", not in C.ZONES) as no zone without indexing it. The escape distance only goes down (escapeHomeYaw), so each border is crossed once and there is no highlight / ambience thrash. The streaming focus part follows the server position across zones. OK.

## Hard checks (area A, delta since R2)
1. Connects: nothing new since R2 (4aa1534 adds no connections in area A). OK.
2. Remotes: Board / StopTiming / Resync / EscapeState unchanged. OK.
3. Yields: none in the run handlers. OK.
4. Player tables: re-walked in R.leave (above). OK.
5. Shown numbers: the soft wall and CatchRadius are not shown anywhere. The client and server use the same `C.escapeFly` / UfoSim. OK.
6. Exits: every state is covered on death and leave (tables above). Timing timeout ASSIST = 0.25 + 0.25 + 6 + 0.5 = 7.0 s, under the 8 s watchdog limit. OK.
7. FindFirstChild: no new unchecked uses. OK.

## Not checked
- Whether the run clone `UFO_<UserId>` collides on the pad while it is hidden (`Flying`). It keeps the template's CanCollide (UfoRunPhases:83-89 never clears it). `UfoModelBuilder B.finish` sets `CanCollide = false` on built models, but the `_Mesh` tiers and the `UFO_<skin>` templates were not checked. If either collides, other players hit an invisible 17x7x17 box on that pad for the whole flight. One Studio read of `UfoAssets` resolves it.
