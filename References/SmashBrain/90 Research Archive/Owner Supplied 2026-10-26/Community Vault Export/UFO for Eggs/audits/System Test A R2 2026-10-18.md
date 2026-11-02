> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# System Test A round 2 2026-10-18 (PARTIAL)

Seat: system-test-a-r2. Lock taken 00:32:27Z after shop-verify released it; studio.next (invisible-pen) had cleared. Studio "Ufo For Eggs" stayed on screen. Shots: Screenshots\V57_A_01..04 (saved in scratchpad, see tool results).

| Step | Result | Evidence |
|---|---|---|
| Fresh profile (reset + event:off) | PASS | Tutorial at "Launch your UFO!", 0/6 pets |
| Board from spawn | FAIL (not a bug, wrong order) | Board does nothing off the pad; needs tp:pad first |
| tp:pad + board | PASS | Meter "Tap on the green!" shown |
| Meter tap (Space, Client) | PASS | Launch, "Your UFO is digging up an egg", 250 m, zone strip shown |
| Selftest | PASS 592 | ServerStorage.UfoTest:Invoke("selftest") |
| check.ps1 | CHECK PASS | selene 0 errors, luau-lsp 166 pre-existing warnings |
| Save | PASS | SaveStudio.ps1 |

## Not done (UNVERIFIED)
Tutorial steps 3 to 8, stand buys (buy:/money: verbs), grades and assist, landings per zone, egg pickup, escape vs caught, run-1 shield, carry home, ghost placement (6/14 cap), grow, hatch (normal/SKIP/Golden), pen income, rebirth, zone unlock.

## Console (open, unchanged)
1. Many "User is not authorized to access Asset" for sound ids (e.g. 129416806869914, 96595477884583, 109513647043767). Owner must share asset access or swap ids.
2. Third-party `cloud_2971874773.Atmos.PluginUpdates` requiring asset 6738245247. Owner says audited benign; ignored.
3. UIBlox "FoundationProvider not found" warnings. Pre-existing.

## Fixes
None this session.

## Session 2 (2026-10-19 00:33Z, same seat)
| Step | Result | Evidence |
|---|---|---|
| Reset, pad, board, meter tap | PASS | Shots V57_A_05..06 |
| Flight, landing back on plot | PASS (watch) | "Grabbing an egg" held ~10 s at 250 m before the UFO returned to the plot ("Hold W to RUN!"), see V57_A_06..07. Tut 2 to 3 |
| Tutorial to done | PASS via tutdone (Tut 11/11) | `tut` did not advance past 3; tutat/tutdone used. Steps 4-10 captions NOT individually checked |
| Stand buys (speed, thrust) | PASS | Server: FlightSpeed 12, Thrust 15. HUD Speed 12 / Thrust 15 (V57_A_09) |
| Income | PASS (display) | HUD $73.6K, +$5.7K/s |
| Rebirth button, Spin, pets 3/6 | visible | V57_A_09 |

Open: `vis tut` does not complete the tutorial when Tut is 3 (uses H.Tut, which expects the client to step). Money after tutdone + buys read 39606 server side. Not checked whether that is right.

Not done this session: landings per zone, escape vs caught, carry/ghost/grow/hatch, pen income check, rebirth action, zone unlock.
Fixes: none. No code changed, so no commit.

## Session 3 (tutorial stuck at step 3, 2026-10-19 00:35-00:40Z)
- Fresh profile (`reset`, no tutdone), tp:pad, board, meter tap: Tut 2 after ~9 s, Tut 3 after ~20 s (the 10 s "Grabbing an egg..." hold is the designed C.extractPlan timeline: COUNT_AT + count + HOLD + SHOT, not a stall). Shots V57_A_10, V57_A_11.
- "Stuck at step 3" was a test error on my side, not a code bug: step 4 "RUN!" (Done = hasEgg) needs a real escape. A 4 s W hold did not reach the UFO; an 8 s real W hold (keyDown W) took Tut 3 -> 4. `escape:6` also took Tut 3 -> 4. Verified on a fresh profile with no tutdone.
- Open UX note (not a code bug): the RUN! step gives no distance feedback, so a short W tap looks stuck. Consider a "keep holding W" pulse after N seconds (the existing HINT_LATE hint may already cover this; not checked).
- Fixes: none. No code changed, no commit.
- NOT covered this session: escape vs caught, carry/ghost/grow/hatch, pen income, rebirth, zone unlock. Egg is not in PendingEggs after the escape (PendingEggs match returned nil); placement not reached.

## Session 4 (2026-10-19 ~00:45Z)
1. Missing egg after escape: NOT A BUG. The egg is in PendingEggs (escape -> Pending has 1 egg, Eggs HUD 1, "Place your egg!" shows; V57_A_12). The earlier "nil" came from my probe pattern: a non-empty PendingEggs is an object, and the probe only matched [].
2. RUN! feedback: DONE. UfoEscape sets U.escapeLeft each frame; RUN! step Sub = "Fly to the gate: N m" (V57_A_13 shows 4 m). Committed a1ad6bf (only my hunks).
3. Loop, verified in play:
   - Escape to home: PASS (EGG SECURED!, Escapes 1).
   - Ghost placement: PASS (ghost, then Place Here via UfoHUD MainButton click), pet 1/6.
   - Normal hatch: PASS (Tut 6, Animals 1, Growing cleared).
   - Pen income: PASS (+$2.4/s with 1 animal; V57_A_15).
   - Caught/fail, SKIP hatch, Golden hatch, grow verb, rebirth, zone unlock: NOT RUN.
Install: Install.luau via local http on 8766 (server stopped after). check.ps1 FAIL in config_g (R4 pen scale, another seat's uncommitted UfoConfig change), not mine.

## Session 5 (2026-10-19 ~00:50Z)
- Escape vs caught: NOT CAUGHT in test. vis chase started (guardian at -60,51,-220); at Hold W the escape counter read 190 m. An 8 s escape:8 still brought the egg home (EGG SECURED, Eggs 1, V57_A_18). Guardian chase did not catch the player in this run. Shots V57_A_16..18. Guardian code not touched (other seat).
- Not run: SKIP and Golden hatch, grow, rebirth, zone unlock.
- Studio handed to invisible-pen seat (studio.next), then resumed; now released.

## Session 6 (2026-10-19 ~00:55Z): SKIP, Golden, grow, rebirth, zone
- SKIP hatch: PASS via new `vis skiphatch` (= F.skipHatch, the SkipHatch product effect). Egg -> Acorn Squeak, Index, pen 4/6 (V57_A_19). The Robux prompt itself not exercised.
- Golden: PASS via `vis grant:Wobblechick:Golden` (save shows Mutation Golden). This grants an animal directly; a Golden EGG hatch was not run.
- Grow: PARTIAL. Growing entry set with Ready = At + timer (AcornSqueak 15 s, Epic Lagoon 150 s, V57 Epic shot shows 2m16s). Hatch-on-ready by timer NOT observed (needs waiting out the timer).
- Rebirth: PASS. Act Rebirth with BestDist at Forest (reachgate) and Thrust 1e9: Rebirths 1, Thrust reset 0, HUD Money Boost +350%, "Upgrade your Pen!" (V57_A_20).
- Zone unlock: NOT VERIFIED. Zones unlock by a secured egg in a zone (UfoRunServer zoneFunnel -> ZonesSecured). "Unlock $500" boards are pen cells, not zones. ZonesSecured key not seen in the save dump.
Commit: ae5cc4a (vis skiphatch). check.ps1 hook noise from other seats (SFX names, pen-scale test) not mine.
