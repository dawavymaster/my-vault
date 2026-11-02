> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Verify Batch 2026-10-19 (seat: VERIFY, batch integrator)

Status: STARTED. Waiting for the Studio lock (held by seat "playtest", studio.next = "playtest"). Static checks done; Studio checks pending.

## Static checks (code and git, no Studio) - ASSUMED until Studio run
- 769ae18 fill idempotence: test now compares F.fill(F.fill(x)) with F.fill(x) (UfoServer.luau selftest). Code present; Studio run pending.
- 38ab2bb / 0301563 / 736965b Helper: files present (UfoHelper, UfoHelperClient, UfoHelperUI, UfoHelperConfig, UfoHelperSim); Install.luau and UfoConfig C.Features.Helper = true; UfoServer F.OPENED.Helper set. Trip interval BASE 600 s, MIN 300 s (UfoHelperConfig.luau). A trip needs a shorter interval for the test (no harness verb found yet).
- 6d58761 / 409a600 Friend Boost: pill "Friends +N%" (UfoHud.luau), C.FRIEND_BOOST PER 0.10 CAP 0.50, F.FRIEND_FAKE via UfoTest "friends". Expected for 2 friends: +20%, x1.2.
- 06a9e2b pen gate: UfoPlot.luau opens within 8 studs, closes beyond 9 studs. Studio pending.
- 558bddf visual polish: commit present. Studio pending.
- 215fcb4 tutorial gold strip (UfoClient.luau, step "Launch your UFO!"): committed by another seat. Studio pending.
- Notifications: UfoNotify.luau asks once after FirstHatch (d.NotifyShown stored by UfoNotifyServer). Code path looks right. Studio pending.
- Pro Pack ad: UfoHud.luau shows only when U.S.Rebirths >= 1 and not bought. Code path looks right. Studio pending.

## Studio results (seat verify, one turn, fresh profile UfoFreshTest=true, lock 18:24-18:30 PDT)
- 1. Selftest: PASS 628/628 (was 1 FAIL "fill() is idempotent"). VERIFIED (Studio, Server selftest). Two real causes fixed: (a) fresh profile lacked Owned, which MIGRATE[3] writes (commit 4ea1283); (b) Helper.Next / Helper.Seen are clock-minted when missing, so the test now gives them one value (commit 2eb0eb8). Note: 769ae18 alone did not fix it.
- 6. Tutorial path: owner ordered the yellow beam removed; coordinator reverted it (2a2f9b2). Dropped from this batch. Step 1 "Launch your UFO!" shown; no yellow strip visible in VERIFY_06_tut_step1.jpg; white chevron trail not clearly visible in that shot = UNVERIFIED.
- 2 Helper, 3 Friend Boost, 4 Pen gate, 5 Visual polish, 7 Notify, 8 Pro Pack: NOT run this turn (lock time spent on item 1 and 6). UNVERIFIED.

## Bugs
- Studio console has many "User is not authorized to access Asset" sound failures (owner reference guard sounds, not C.SFX). Known, not fixed here.


## Bugs
(none yet)

## Turn 2 (verify, 18:33-18:40 PDT, lock released to playtest2)
- Selftest with 8c26dd5 + 9b4b5a5 installed: PASS 628. VERIFIED (Studio Server selftest).
- 6 chevron trail at step 1: NOT CONFIRMED. The second play shot (Screenshots/VERIFY_07_tut_complete_not_step1.jpg) showed "TUTORIAL COMPLETE!" instead of step 1, so the test profile was already past the tutorial. Need a truly fresh profile to check.
- 2 Helper, 3 Friend Boost, 4 Pen gate, 5 Visual polish, 7 Notify, 8 Pro Pack: still UNVERIFIED (not run).
- 9b4b5a5 kid-proof placement (green ghost, one click): not run, UNVERIFIED.

## Turn 3 (verify, 18:35 PDT, lock released to playtest2)
- Fresh Play: a new Play shows tutorial step 1 "Launch your UFO!" with the TUTORIAL TEST MODE tag and Pets 0/5. VERIFIED (Screenshots/VERIFY_08_play_fresh_step1_chevrons.jpg). So the second Play's "TUTORIAL COMPLETE!" was not reproduced here.
- 6 chevron trail: VERIFIED in that shot. White chevron arrows run from the player toward the right, and no yellow strip is visible.
- Added a SCOPE print (commit a2e1f39, "[Store] SCOPE=..."). Its line was not captured in the console tail, so SCOPE is not read directly. Open: reproduce the two-Play case if it returns.
- Selftest on this build: PASS 628 (verified last turn).
- 2, 3, 4, 5, 7, 8 and 9b4b5a5 placement: still UNVERIFIED, not run.

## Turn 4 (verify, 18:38 PDT, lock released to playtest2)
- Pet cap 0/5 -> 0/7 (pass bonus). Cause: the join ownership check ran once, with no retry, and the HUD was never re-pushed after it resolved. Fixed in c1a7330 (3 tries per pass + F.push when a pass is found). VERIFIED: a fresh Play after install shows 0/7 (Screenshots/VERIFY_09_pets_cap_0of7.jpg).
- Earlier "TUTORIAL COMPLETE!" on the second Play: most likely the selftest run in the same Play (it finishes the tutorial on the profile), not a FRESH_SCOPE leak. The first Play of this turn showed step 1 before the selftest ran. Not fully proven; the per-Play SCOPE print is still not captured.
- Selftest PASS 628 (c1a7330 installed).
- 3 Friend Boost: VERIFIED pill "Friends +20%" under Money Boost after invoke friends 2 (Screenshots/VERIFY_10_friend_pill.jpg). Income rate before/after not measured: UNVERIFIED.
- 8 Pro Pack hidden before rebirth: shop offers show X2 Cash only, no Pro Pack, Rebirths 0. Seen in VERIFY_10, PASS by absence (weak).
- 2 Helper, 4 Pen gate, 5 Visual polish, 7 Notify, 9b4b5a5 placement: still UNVERIFIED (not run this turn).

## Turn 5 (verify, 18:42 PDT, lock released to playtest2)
- 2 Helper: saucer VISIBLE after tutdone: client workspace HelperSaucer at -204,16,108 (screenshot VERIFY_12_helper_saucer_close.jpg). Hovers still for 30 s (no trip yet). Trip NOT observed: server Helper.Next was set at the 600 s interval before I shortened BASE_INTERVAL_S to 20 at runtime, so the first trip is not due yet. Sign and panel not checked. Helper = PARTIAL / UNVERIFIED for trip, sign, panel.
- 4 Pen gate, 5 Visual (soft grass, hatch pop), 7 Notify, 9b4b5a5 placement: NOT run this turn.
- Next step for Helper: start a fresh Play with the 20 s interval set BEFORE tutdone (and read the Helper view), so Next is scheduled short.

## Turn 6 (verify, 18:47 PDT, lock released to playtest2)
- 2 Helper trip: VERIFIED. Interval set BEFORE tutdone (config BASE 20 s, MIN 10 s, temporary file edit; the runtime require from the command bar does NOT reach the server copy). Client sign reads "Trip every 1 min" and the saucer flew out (Y about 170) and returned (Y 16) at 20 s, 40 s, 60 s. Config restored to 600/300 (git clean) and reinstalled.
- Sign and panel (item 2b): NOT checked this turn (the Helper sign is not in the view). UNVERIFIED.
- Gate opening (item 3, the one in my list): NOT run. Stopped on time.
- Turn 5 saucer and sign shots: VERIFY_11, VERIFY_12, VERIFY_13 in Screenshots.
- Visuals, notify, placement click: NOT run. The SOUNDCLEAN seat owns the asset-error flood; skipped as asked.
- Tooling note: execute_luau require from the Server command bar does not reach the server's module instance. Config changes need a file edit + install.

## Turn 7 (verify, 18:52 PDT, lock released to playtest2)
- Helper SIGN: VERIFIED. The "Helper / Trip every 10 min / Open" sign stands beside "Equip Slots" (Equips 7 -> 9) at about -220,4,41 (VERIFY_14_helper_sign.jpg). Trip text shows the real 600 s config.
- Helper PANEL: NOT OPEN. Clicking the sign's Open (instance path and screen coords) left UfoWindows.Helper.Visible = false. Open is unverified; probable cause: the 3D SurfaceGui click not reaching the button. Needs a harness open or a second try.
- Pen gate opening while walking up: NOT run (time).
- Soft grass and hatch pop: NOT run.
- Notify and placement click: NOT run.

## Helper panel opening: file-side comparison (verify, 18:58 PDT)
- Helper sign (UfoHelperUI.lua:95-111): SurfaceGui "UfoHelperSignGui" in PlayerGui, Adornee = its own part in workspace, Face Front, MaxDistance 90, then U.tapConnect(open tile, U.open("Helper")).
- Upgrade Pen sign (UfoPlot.lua:337): SurfaceGui "UfoPenSign" in PlayerGui, Adornee = sign part, same props, U.tapConnect on its buy tile.
- Active / Equip Slots sign (UfoPlot.lua:381): same pattern ("UfoActiveSign").
- So the Helper sign already uses the SAME mechanism as the Upgrade Pen and Equip Slots signs. No code change needed; no hunk to commit.
- U.open("Helper") works if U.panels.Helper exists (it does: UfoWindows.Helper). U.tapConnect ignores the Activated event for mouse-button-1 (it relies on InputBegan/InputEnded), so a synthetic click that only fires Activated does nothing.
- The failed open was most likely my synthetic click missing the 3D SurfaceGui. Next turn: click the Upgrade Pen sign and the Helper sign the same way (control), and read UfoWindows.Helper.Visible after each. If the Upgrade control also fails, the bug is in my click method, not the Helper sign.

## Turn 8 (verify, 18:58 PDT, lock released to playtest2)
- 3 Pen gate: VERIFIED by sampling (Plot1.PenGate, leaves GateLeafA / GateLeafB, client). Walking in from 17.2 studs: the leaves stayed at 0 deg until 9.3 studs, then swung to 22 deg at 5.8 studs and 90 deg by ~1.0 s. Walking out to 17-19 studs: leaves back to 0 deg. Matches the spec (open within 8, close beyond 9). Shot VERIFY_17 is camera-clipped, so the numbers are the evidence.
- Helper panel: same mechanism as Upgrade Pen / Equip Slots (no code change, no commit). Re-test not done this turn: the sign is off screen from the real camera. Next: click the Upgrade Pen sign as a control, then the Helper sign, reading UfoWindows.Helper.Visible.
- Soft grass, hatch pop, notify, placement click: NOT run this turn.

## Turn 9 (verify, 19:00 PDT, lock released to ui; rotation ui -> verify)
- Helper panel control test: NOT completed. Projected screen positions were on screen (Upgrade Pen sign about 439,352; Helper sign about 89,352), but the camera clipped into the hatch building (VERIFY_18), so the buttons were not visible for a click. Next: move the player out of the building first (e.g. MoveTo the pen gate area at -180,49), then click the Upgrade Pen sign, then the Helper sign, reading UfoWindows.Helper.Visible.
- Soft grass, hatch pop, notify opt-in: NOT run.
- Placement click: dropped per coordinator (verified by playtest2).

## Turn 10 (verify, 19:05 PDT, lock released to ui; rotation ui -> eggfix -> verify)
- Camera cleared: moved the player to (-199,3,58). Both signs on screen (Helper at about 524,336; pen sign at about 858,336).
- Upgrade Pen control click (mouse, x 858 y 362): no visible reaction (no toast, no panel). The coordinate may not be on the sign's button. UNVERIFIED. Helper panel click NOT run.
- Mouse clicks on the 3D SurfaceGui signs are unreliable from this tool. Better method: a harness verb on UfoWindows, or fire the tile's MouseButton1 path. Not built yet.
- Soft grass, hatch pop, notify opt-in: NOT run (time).
