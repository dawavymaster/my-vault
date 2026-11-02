> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Gameplay Review 2026-10-18 (new player, fresh profile)

Status: SESSION 1 of several. Steps 1-2 done. Steps 3-14 NOT YET played (8-min session cap). Studio stayed on screen; lock taken and released; save sent.

## Step table
| # | Step | Result | Evidence |
|---|---|---|---|
| 1 | Join, spawn at plot | VERIFIED: spawn at (-180, 3, 58), HUD + tutorial GUIs enabled | Studio client check, V25_play_01_spawn.jpg |
| 2 | Tutorial start | VERIFIED: "Launch your UFO!" shown, Speed 0 / Thrust 0 / Money $0. Tutorial order matches UfoClient STEPS (selfcheck PASS in console) | UfoClient.luau:245-273; console |
| 3 | First egg (place, grow, hatch) | NOT YET | - |
| 4-14 | Pen/income, speed + thrust, launch meter/flight/catch, guardian, sell/Fuse/Index/wheel/daily/rewards, rebirth, event start/end | NOT YET | - |

## Observations so far (VERIFIED from one shot)
- Top bar icons (settings, calendar, book, mail, gift) sit over the world board titles "WEEKLY TOP SPENDERS" and "TIME PLAYED" at the spawn camera. Cosmetic overlap, UNVERIFIED on phone sizes.
- Right edge: "Speed Upgrade" sign is cut off by the screen edge at the spawn view. Minor.
- Reset harness: `UfoTest reset` cleared Coins, Thrust, Onb, Stats. Profile still shows `Items {ItemA:1, ItemB:1}` after reset. UNVERIFIED whether that is a test-harness leftover or a bug for new players.
- Console: floods with "User is not authorized to access Asset" for ~40 sound IDs (rbxassetid 96609..., 129416..., 96595..., etc.). The experience lacks permission for those sounds. Likely the owner's sound kit IDs were not shared with the place. Needs owner action or a SFX pass (see Sound IDs 2026-10-17.md). Not fixed here.
- Console also: UIBlox "FoundationProvider not found" warnings (Roblox core, not our code, ignore).

## Bugs (ranked, so far)
1. (Med) ~40 sound IDs not authorized for this experience: silent SFX for players. Owner share-access needed.
2. (Low) Top bar icons overlap world board titles at spawn view.
3. (Low) Items ItemA/ItemB present on a fresh profile (check if test-only).
4. (Low) Speed Upgrade sign cut at screen edge at spawn.

## Next session
Continue from step 3 (first egg) with fresh `UfoTest reset`, then steps 4 onward. Take shots as Screenshots\V25_play_02... Append bigger items to FIX_ROUND_2026-10-17.md.

## Session 2 (step 3 attempt, NOT complete)
- Lock: waited for menu-review seat to release (it had taken it at 10:32:47). Also started Play once before checking the lock (mistake, stopped in seconds, no change to the place).
- Test bridge `UfoTest reset`, `coins 50`, `act Board`, `act StopTiming`: Board and StopTiming return the profile JSON but Stats.Launches stays 0 and no egg comes. The client shows no refusal text (UfoAnnounce/UfoFeed/UfoRun empty). So the harness launch path is silently refused. UNVERIFIED why; a real player launches from the pad prompt, which was not found within 40 studs of spawn (only TRAIN and PLACE EGG prompts).
- Finding (Med): a refused Board gives no visible feedback on the client after the harness call. Need to confirm with a real pad tap.
- Steps 3-14: still NOT PLAYED. Next session: walk to the pad (parked UFO ParkBox) and tap LAUNCH from the UI, then continue.

## Session 2 update (real input, steps 3-5 partial)
- Harness Board/StopTiming was not the real path. A REAL click on the in-game LAUNCH button (MainButton, shown once the player is at the parked UFO) works: VERIFIED. Tutorial then says "Tap on the green!" and the timing meter appears on the right.
- A second click (timing tap, early/late) launched with power "WEAK", distance 0m: VERIFIED. Zone progress bar (Pip Pasture to Sugarpop Land) appears at the top.
- Shots: Screenshots\V25_play_02_launch_click.jpg, V25_play_03_after_tap.jpg.
- Gap noted: the "WEAK" power label gives no clear reason to the new player (it is also the first tap). UNVERIFIED how a first-time tap is judged; to check with a deliberate green-zone tap.
- Steps 3 (first egg hatch), 4-14 still NOT PLAYED.

## Fix: first launch WEAK (committed cf6ff46, Studio verify PENDING)
- Cause (VERIFIED in code): the first 3 launches use ASSIST timing (UfoMath.timingProfile). Its WEAK band was 0.00-0.20 of a 2.4 s period (~0.48 s). A new player's first tap lands in that band = 0.5x.
- Fix: ASSIST bands(0.00, 0.40, 0.75), so the floor is GOOD (0.75x). Also applies to the WEAK-streak recovery. TUNING 7.2 updated.
- Tests: local/run_tests.luau ASSIST edge expectations updated; check.ps1 math and zone_guardian_sim pass in my run.
- Not changed: the "Tap on the green!" tutorial text already exists (no new copy added).
- Still open: sfx_lint currently FAILS (65 problems) from the sound seat's in-progress work, not from this change.
- Studio verification of the first launch (expect GOOD or better, distance > 0 after ~5 s): PENDING, needs studio.lock.

## Fix verified in Studio (commit cf6ff46)
- Install (Edit, 51 items, HttpEnabled off) VERIFIED. Reset, then real clicks: an EARLY timing tap (0.4 s after the launch click) now grades GOOD (was WEAK before the fix). Shot V25_play_04_first_launch_good.jpg.
- The first launch then flew and landed at Pip Pasture on a Common Egg 1x (Launches 1, Tut 2 -> "Hold W to RUN!"). Shot V25_play_05_first_landing.jpg. VERIFIED.
- Note: a Meteor Shower event was running during this session (purple sky, event bar) - it does not change the tutorial path.
- Gap for the report: the escape step asks for "Hold W" (keyboard). Touch players need the GO button (code does this; not checked on touch).
- Steps 3 (hatch) onward: still NOT PLAYED in session 3. The tutorial stopped at the RUN step at the end of this session.

## Session 4 (hatch + escape) - HANDOFF
- Run 1: the first launch landed on a Common Egg, but no escape was held. Stats.Fails = 1 (egg lost). The tutorial then sat at step 3 "Hold W to RUN!". Gap: the egg is lost by doing nothing (expected by the design, but the new player gets no reminder before the loss). UNVERIFIED how long the window is.
- Run 2 (reset, then real clicks): launch GOOD, flight 11 m (V25_play_06). Landed over the Common Egg with "Hold W to RUN!" still shown. A keyDown W for 4 s via user_keyboard_input did NOT trigger the escape (Fails 0, Escapes 0, Pending 0). UNVERIFIED: whether keyboard injection reaches the game, or the escape needs another input. V25_play_07_hold_w_stuck.jpg.
- Step 3 (hatch) NOT reached. Steps 5-14 NOT played. Touch GO button NOT checked.
- Lock released, saved. Local file server on 127.0.0.1:8766 still running.

## Session 5 (review seat, code-side fixes; NO Studio run yet)
Honesty: fixes below are VERIFIED in code only (Lune suites). Studio verification of both fixes is PENDING (needs studio.lock; not taken this session).

### Root cause: run 1 lost the egg (Fails = 1)
- VERIFIED in code: `UfoGuardianServer.Q.applyShield` gave launch 1 the Farm one-hit shield. The passive player's first contact was absorbed (Shield), then the second contact caught the egg. So the shield WAS applied; it just ran out. That breaks the owner ruling (DECISIONS 2026-10-17b): the tutorial's first run must not be losable.
- Fix (commit 44b8d2d): launch 1 gets a shield of 1000 hits (not a tuning number). Each contact still bounces with the shield hit; the player must hold W to escape. Launch 2+ unchanged (shield 0, instant catch). Test 2a updated.
- UNVERIFIED in Studio: that a passive first run now stays in "Chasing" and the escape still works on hold W.

### Escape input: W hold did not start the escape
- Code read: UfoEscape reads Enum.KeyCode.W / Up / ButtonR2 / ButtonA / touch GO (`goHeld`). The input path itself looks right, so the MCP keyboard injection (user_keyboard_input) is the prime suspect (tooling limit). UNVERIFIED: not tested with a real keyboard or with a second input method this session.
- Touch GO and gamepad: code paths exist (touch via `goHeld`, gamepad ButtonA/R2). NOT tested on device.

### Platform-aware prompt (commit 8485002)
- Tutorial line: touch "Hold GO to RUN!", gamepad-only "Hold A to RUN!" (new), keyboard "Hold W to RUN!".
- Escape pill (UfoEscape): "Hold GO" / "Hold A" (gamepad, left stick steer) / "Hold W" (keyboard). Lune: check.ps1 suites not affected; full CHECK FAIL was from other seats' uncommitted work (see below).

### Check state at commit time (NOT mine)
- check.ps1 FAIL from other seats' uncommitted working copy: run_tests "lunge Candy" + zone_guardian_sim "Candy Hyper mood 50% < 95"; sfx_lint "trigger ... not in C.SFX" (GuardianScreech_*, Land, IgnitionBoom, UiClose); UfoPetsPanel `PSUB` undefined. My hunks add no failures.

### Step table (session 5)
| # | Step | Result |
|---|---|---|
| 3 | First egg hatch | NOT PLAYED (run 1 loss root-caused, fix in code, Studio pending) |
| 4 | Pen income | NOT PLAYED |
| 5 | Buy speed / thrust | NOT PLAYED |
| 6 | Full run with escape + catch | NOT PLAYED (escape input open, see above) |
| 7 | Sell | NOT PLAYED |
| 8 | Fuse | NOT PLAYED |
| 9 | Index claim | NOT PLAYED |
| 10 | Wheel | NOT PLAYED |
| 11 | Daily | NOT PLAYED |
| 12 | Free rewards | NOT PLAYED |
| 13 | First rebirth | NOT PLAYED |
| 14 | Event start / end | NOT PLAYED |

### Bugs (this session)
1. (High, fixed in code, Studio pending) Passive tutorial run 1 loses the egg: shield spent on first contact (44b8d2d).
2. (Med, open) Escape input did not register from MCP W hold; tooling vs bug UNVERIFIED.
3. (Low, fixed in code) No gamepad prompt text; now "Hold A" (8485002).
4. (Med, open) Tutorial gives no "you will lose the egg" warning before the loss on later runs (design gap, see FIX_ROUND).

### Handoff for next session
- Next: take studio.lock (check studio.next first), Install, reset, real clicks: launch, DO NOTHING to confirm run 1 stays alive; then hold W (real keyboard, not MCP) to confirm escape; then steps 4-14. Keep sessions <= 8 min; park/screenshot as V26_play_*.

## Session 6 (Studio, short lock session 10:53-10:58)
- Lock: waited on coder-hud-offers (released 10:53:50), took it, released after save.
- Install (Edit, 51 items, HttpEnabled off) VERIFIED. Includes UfoGuardianServer with the shield fix (44b8d2d).
- Fresh Play, no tutdone: selftest PASS 531 VERIFIED. Console: no PlaceEgg / claimed-id failures. Only known sound-ID authorization spam, UIBlox FoundationProvider warnings, and selftest negative-case warnings.
- Save sent after Play stopped (SaveStudio.ps1, "save sent"). Note: the previous seat's "could not focus Studio" failure did not recur.
- Shield fix in play: NOT YET VERIFIED. A passive run 1 (no escape held) needs a reset + launch + wait ~20 s on the Farm guardian. Not done in this session.
- Escape input (real keyboard) and steps 3-14: NOT PLAYED. Next session starts with the passive run 1 check, then real W hold.

## Session 7 (Studio, short lock session)
- Lock: security-coder held it 10:54:55; released 10:55:36; taken by me 10:55:39. One mistake: I started Play a few seconds before my lock write failed (lock race); I stopped Play at once, no edits, no harness calls.
- Retook the lock, Play, `UfoTest reset` OK (clean profile, "Launch your UFO!", Speed 0 / Thrust 0 / Money $0; screen_capture VERIFIED). Stopped Play, saved, lock released.
- Passive run-1 check: NOT DONE. Needs a walk to the parked UFO and real clicks on LAUNCH and the timing tap, then hold still ~20 s on the Farm guardian. Next session: do this first.
- Escape test and steps 3-14: NOT PLAYED.

## Session 8 (gameplay-r3 seat, Studio, lock ~10:58-11:10, released, saved)
Harness added (commit on UfoVisClient/UfoVisServer/UfoEscape): tp:ufo|pad|plot|stall, board, escape:<s>, money:<n>, event:off. Verified in Studio (install OK, selftest PASS 531, reset OK).

| # | Step | Result | Evidence |
|---|---|---|---|
| 3a | Run 1 passive shield fix (44b8d2d) | VERIFIED: tp:ufo + board + one timing tap; 20 s passive on the Farm chase (ZORBLAX Fast) keeps the Common Egg 1x; "Hold W to RUN!" shown; egg not lost | V27_play_01..03 |
| 6a | Escape + catch | VERIFIED via harness escape:8 (goHeld path): egg safe, returned to plot, egg count 1 in HUD. Real W key still UNVERIFIED | V27_play_04_escape_8s.jpg |
| 3b | Hatch / Place Egg | NOT PLAYED: prompt "Place your egg!" + Place Egg button shown on return | V27_play_04 |
| 4-5, 7-14 | pen, buy, sell, fuse, index, wheel, daily, rewards, rebirth, event | NOT PLAYED | - |

Gaps seen (UNVERIFIED depth): run-1 guardian chase was visible within ~20 s of boarding with no warning text beyond "Grabbing an egg..." and "250 m"; the "Hold W" line does not say a loss is possible.
Harness notes: `act Stats` is not a handler; read stats via the profile or HUD. Client gate: UfoWindows.VisCmd on PlayerGui.
Handoff: next seat starts at Place Egg (step 3b), then pen income (4), buy speed/thrust (5).

## Session 9 (gameplay-r3, Studio, 11:00-11:04, lock released, saved)
Plot client was failing ("client plug-in Plot failed: require invalid argument") until a re-install with UfoAnimate in the set (Install.luau from disk at 11:00). Re-check after any PetWalk commit.
Verified (how): run 2 timed tap + escape:14 (catch fail on first try: escape starts only after landing; escape:10 after "Hold W to RUN!" worked, egg home, count 1).
| # | Step | Result | Evidence |
|---|---|---|---|
| 3 | Hatch | VERIFIED via harness: "Place Egg" button does nothing on its own; needs ghost ("Click the ground to place - Q to cancel", button "Place Here"). Hatch = ProximityPrompt HATCH (hold 0.4 s), driven by InputHoldBegin/End; real E key injection does NOT reach the game (same as W). Result: 4/6 pen. "Claim your egg!" after hatch. | V27_play_08..13 |
| 4 | Pen income | VERIFIED: money $0 -> $45.5K -> $64.9K, +$1.9K/s (tutdone seat, Ruby Night event x2 cash) | V27_play_13, 14 |
| 5 | Buy speed/thrust | NOT PLAYED (speed/thrust buttons visible at 9-tier cost $15/$250) | - |
| 6 | Full run + catch | escape VERIFIED via harness; "Caught!" not seen | V27_play_05..07 |
| 7-14 | sell, Fuse, Index, wheel, daily, rewards, rebirth, event | Index opens (VERIFIED); event start seen ("Ruby Night! 2:01" banner, X2 HATCH 15 min). Others NOT PLAYED | V27_play_14 |

Gaps / bugs (new):
1. (Med) "Place Egg" button press gives no feedback; the tutorial should say to place on ground first (two-step, no hint). "Place your egg!" + button is misleading.
2. (Med) Index shows "0/25 Collected" for Normal with 4 animals in pen. Index counts only sold/claimed? UNVERIFIED which.
3. (Low) Top bar icons overlap the event banner and "YOUR UFO" sign at the plot view; the PLAYER/REBIRTH/THRUST board is clipped at the right edge.
4. (Med, tooling + design) hatch requires a held key; E hold does not reach the game through the MCP keyboard tool. Harness suggestion: `hatch` verb (ProximityPrompt InputHoldBegin/End) for tests.
Handoff: next seat from step 5 (buy speed/thrust via the 3D stations TRAIN prompts), then 7 sell, 9 index claim, 10 wheel, 11 daily, 12 free rewards, 13 rebirth, 14 event end.

## Session 10 (gameplay-r3, Studio, lock released, saved)
- Step 5 (buy speed/thrust): NOT DONE. Walking into FlightStation / ThrustStation prompts shows "Upgrade your Thrust!" but buys nothing; clicking the "$15" and "$250" 3D board buttons with the mouse tool also buys nothing (Speed 0, Thrust 0 after ~2 min). UNVERIFIED whether the board is a SurfaceGui with clickable buttons or a visual only. Gap (High): the stations look buyable but the only feedback is the prompt text. Next: a `buy:<speed|thrust>` harness verb or find the Act name.
- Income: money +$1.9K/s with 4/6 pen (VERIFIED from HUD); "Acorn Squeak $2/s" pops. Pen income is clear.
- Hatch: "Claim your egg!" stays on screen after hatch with an egg in inventory (1). Claim path (tap the egg) NOT checked. Gap (Med): unclear what claim does.
- Event: "Ruby Night!" banner and X2 HATCH / X2 CASH [15 MINUTES] shown and counting down (VERIFIED visually at 2:01 -> 1:08).
- Free rewards gift "1:37" countdown shown; Spin (1) wheel and Daily red "!" visible (steps 10-11 NOT opened yet).
- Not reached: 7 sell, 8 fuse, 9 index claim, 10 wheel, 11 daily, 12 free rewards claim, 13 rebirth, 14 event end.

## Session 11 (gameplay-r3, Studio, lock taken 11:05 after animation-seat, released, saved)
- Wheel (10): Spin (1) click at the HUD button did NOT open the wheel; the click moved the character instead. UNVERIFIED whether the wheel is locked during the "Upgrade your Thrust!" tutorial step or the click hit the world. Next: check the wheel gate in UfoWheel.luau.
- Step 5 still open: 3D board buy buttons do nothing (see session 10).
- Steps 7-9, 11-14 NOT PLAYED.
- Tooling gap: mouse clicks on 3D or HUD targets are unreliable; add harness verbs (open:Wheel, buy:speed, claim) before the next pass.

## Session 12 (gameplay-r4, Studio, lock 11:17-11:19, released, saved)
Code: commit 8e52443 (U.buyUpgrade shared by the Speed/Thrust buttons; harness verbs buy:speed|thrust and open:<Panel> call the same handlers as the buttons; tutorial Sub lines for Place Egg / Hatch / Claim). check.ps1 CHECK PASS. Install 52 items, HttpEnabled off.

| # | Step | Result | Evidence |
|---|---|---|---|
| 1a | Speed/thrust stand buttons on mouse | Mouse path NOT re-tested. Handler confirmed via verb: `buy:speed` -> toast "Flight Training is now level 2!" (VERIFIED). `buy:thrust` sent, no toast seen (UNVERIFIED) | server toast, console |
| 1b | HUD "Spin (1)" opens wheel | `open:Wheel` opens the wheel (VERIFIED). Real mouse click on the HUD tile still UNVERIFIED; the click that moved the character in session 11 suggests a layout/hit issue, not yet found | V28_play_wheel_after_buy |
| 5 | Buy speed and thrust | Speed VERIFIED via harness verb (level 2). Thrust UNVERIFIED | - |
| 3 (hint) | Place Egg / Hatch / Claim how-to lines | Code added (Sub field), Studio UNVERIFIED | - |
| 4 | Index 0/25 with 4 pets | Likely harness artifact: harness grants skip markFound (UfoPlotServer:1113 marks on hatch-claim). UNVERIFIED | - |
| 7-14 | sell, Fuse, Index claim, wheel spin, daily, free rewards, rebirth, event end | NOT PLAYED (session cap) | - |

Gaps: none new beyond the step table. Next seat: mouse-click test of the Spin tile and a thrust buy toast check; then steps 7-14.

## Session 13 (gameplay-r5, Studio, lock 11:34-11:43, released, saved)
Lock waited ~15 min (animation-verify2, then HUD right-column seat). Test seat: tutdone (Tut 11) + 5 pen animals from the existing test profile (pen was full, grant refused).

| # | Step | Result | Evidence |
|---|---|---|---|
| 7 | Sell | VERIFIED NOT A BUG in the normal path: one-id SellAnimals via the real Act remote removes the animal and pays. A two-id list removes both. A second SellAnimals sent 0.3 s after the first is dropped by the server cooldown (F.cooldown.SellAnimals 0.5 s, UfoPlotServer:1425). The client sell lock (C.PETS_FIX SELL_LOCK 0.8 s) stops the UI from doing this, so the reported "did not remove" is a rapid double fire, not a UI path. Gap (Low): a dropped sell gives no feedback. | Server profile before/after (get) |
| 8 | Fuse | NOT PLAYED (lock time) | - |
| 9 | Index claim | NOT PLAYED | - |
| 10 | Wheel | open:Wheel VERIFIED (wheel window opened in the harness). Real HUD "Spin (1)" click still UNVERIFIED | V29_play_wheel_thrust.jpg (HUD view, Spin (1) visible) |
| 10b | Daily countdown | NOT PLAYED | - |
| 11 | Daily | NOT PLAYED | - |
| 12 | Free rewards | NOT PLAYED | - |
| 13 | First rebirth | NOT PLAYED | - |
| 14 | Event start/end | NOT PLAYED (event banner seen earlier, end not checked) | - |
| 5 | buy:thrust | VERIFIED via server profile: Upgrades.ThrustTraining = 2 after buy:thrust. Gap (Med): HUD still shows "Thrust: 0" and "Speed: 0" right after the buy, so the HUD stat does not reflect the level | server get |
| 3-tutorial | Tutorial how-to lines | NOT CHECKED (Tut was already 11) | - |
| - | Default leaderboard | UNVERIFIED on screen; code check: no PlayerList/Leaderboard CoreGui disable and no custom list (grep). | code grep |

Harness notes: `vis grant:<species>` returns "pen full" on a long-lived test profile; use `tutdone` on a fresh reset. `vis get` returns profile JSON (JSON-decodable).
Handoff: next seat from step 8 (Fuse), then 9 Index claim, 10b-11 daily, 12 rewards, 13 rebirth, 14 event end. Fix the HUD Speed/Thrust display (gap above) first.

## Session 14 (gameplay-r6, Studio, lock 11:37-~11:52, released, saved, studio.next deleted)
Code: commit 883f4f9 (UfoHud.luau only). Root cause of "Speed 0 / Thrust 0": the HUD stats are accumulated training values (Thrust, FlightSpeed in state); buying a trainer raises its LEVEL (Upgrades.*), which the HUD did not show. Fix: the row shows "Lv N" (Thrust on the range tag, Speed after the value) and pulses on a level change. check.ps1 CHECK PASS. Install 52 items, HttpEnabled off.

| # | Step | Result | Evidence |
|---|---|---|---|
| 1 | buy:thrust -> HUD progress | VERIFIED: Thrust row "Lv 3", Speed row "Lv 2" after buy; stat values still 0 until training (by design: stat grows by training) | V30_play_01_stats_lv.jpg |
| 8 | Fuse | PARTIAL: Fuse Machine window opens; a leftover "OK!" result popup sits over it. Slots need 3 same pets by mouse; NOT completed | V30_play_08_fuse.jpg |
| 9 | Index claim on real hatch | NOT DONE: Index Normal shows 0/25 with all "???" for the 6 pen animals. Harness grants skip markFound (see session 12), so this is the harness artifact, not verified on a real hatch | V30_play_09_index.jpg |
| 10 | Wheel, real Spin tile click | NOT DONE (open:Wheel only, session 13). Spin (1) tile visible on the right | V30_play_01 |
| 10b | Daily countdown after spin | NOT DONE | - |
| 11 | Daily | PARTIAL: Daily window shows "Ready!" with Claim for day 1; Day 2-5 rewards and locks listed. Claim not clicked | text read |
| 12 | Free rewards | NOT DONE | - |
| 13 | First rebirth | NOT REACHED: Rebirth window locked, "Reach Mossy Hollow to Rebirth!", Thrust 0 / 800 | text read |
| 14 | Event start/end + Lighting restore | NOT DONE: event:off returned "event off" but X2 CASH / X2 HATCH banners stayed on the HUD (UNVERIFIED whether that is a boost or an event) | V30_play_01 |
| 3-tut | Tutorial how-to lines | NOT CHECKED (profile already tut 11) | - |
| - | Default leaderboard | VERIFIED: client PlayerList core GUI enabled; leaderstats Money / Rebirths / Thrust present on the server. No code disables PlayerList | client + server probe |

Bugs / gaps (new):
1. (Med) Thrust/Speed stat values do not move on purchase (now shown as Lv N; the stat still needs training to grow). Owner may want a purchase to add immediate progress, a design call (see FIX_ROUND).
2. (Med) Index counts 0/25 with 6 pen animals because the harness skips markFound. Need a real hatch-claim pass to verify step 9.
3. (Low) Fuse result "OK!" popup stays over the Fuse window.
4. (Med) event:off does not clear the X2 CASH / X2 HATCH HUD banners; check whether they are event or boost banners.
Handoff: next seat from step 9 (real hatch + claim), then 10 real Spin click + daily countdown, 11 daily claim, 12 free rewards, 13 rebirth at Mossy Hollow, 14 event end with Lighting.

## Session 14b (gameplay-r6, Studio, lock 11:40-11:46, released, saved)
Harness: commit (UfoVisServer) adds `thrust:<n>` and `reachgate` (server, Studio only). Install 52 items, HttpEnabled off. check.ps1 CHECK PASS.
Input: the Spin tile and Spin button were clicked with the real mouse tool (user_mouse_input, client). Hatch was NOT done by a key press: fireproximityprompt is not available here, so the claim went through the same Act ClaimEgg remote the HATCH prompt uses.

| # | Step | Result | Evidence |
|---|---|---|---|
| 9 | Real hatch + Index claim | VERIFIED: placed egg claimed via Act ClaimEgg; toast "NEW! Acorn Squeak added to your Index!"; Index Normal shows 1/25 Collected with Acorn Squeak. Hatch key press (E) NOT tested | Index shot V30_play_09 |
| 10 | Real Spin tile click + wheel | VERIFIED: real mouse click on HUD Spin (1) opened the wheel; real click on Spin! spun (count 2 -> 1), money rose | V30_play_10_wheel_click.jpg |
| 10b | Countdown after the spin | The wheel has NO spin timer. The only countdown seen is the free-gift timer (HUD gift 0:56 -> 0:31 -> 0:27), which runs on its own and is not reset by a spin. Not a bug unless a spin cooldown is wanted | V30_play_10b_after_spin.jpg |
| 11 | Daily claim | VERIFIED: real click on Claim; Daily shows "Claimed", footer "Next reward in 5:17:42" countdown | text read |
| 12 | Free rewards | VERIFIED: real click on FREE Gift Claim!; label "Claimed!", spins +1. UNVERIFIED: the Like-the-Game / Join-the-Group requirement text is still listed, so the gate was not checked | text read |
| 13 | First rebirth | VERIFIED: harness reachgate (Forest, gate zone) + thrust:5000; real click on Rebirth. leaderstats Rebirths 0 -> 1, Thrust 0, Money reset to $8.7K. Note: the gate zone is Forest, not Mossy Hollow | text read + server leaderstats |
| 14 | Event end + Lighting restore | VERIFIED: Meteor Shower timer ran to 0 and the banner cleared. Lighting moved off the event values: Brightness 1.10 -> 1.50, ClockTime 19.4 -> 7.8. The exact pre-event baseline is UNVERIFIED (not stored in code) | text read |
| 3-tut | Tutorial how-to lines | NOT CHECKED (profile already tut 11; needs a reset and a walk-through) | - |
| - | X2 CASH / X2 HATCH banners after event:off | FINE: they are the always-on shop boost offers (C.Offers ORDER, UfoHud OFFER), not event UI. event:off only clears the server event slot | code read UfoConfig 1407-1411, UfoHud 412-426 |
| - | Default leaderboard | VERIFIED: client PlayerList enabled; leaderstats Money / Rebirths / Thrust live | probe |

Handoff: tutorial how-to lines (reset + walk the steps 3, 3b, 3c hints); Like/Group gate on free rewards; hatch key press (E) path; event baseline lighting.
