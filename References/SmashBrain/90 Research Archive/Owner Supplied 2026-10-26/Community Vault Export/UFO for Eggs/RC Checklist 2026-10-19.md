> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# RC Checklist 2026-10-19 (seat: rc)

Status (turn 2, 20:43-20:55 PDT): Studio turn taken (seat rc, lock released, studio.next re-queued as rc). Install 66 files OK, HttpEnabled false. UfoFreshTest TRUE. Saved.
Earlier status: BLOCKED on Studio. At 20:08 PDT studio.lock = "guardfix" (taken 20:01) and studio.next = "guardfix", so seat rc is not next. No Studio step has run. Nothing published.
Local check: `local\check.ps1` = CHECK PASS (tests pass, selene 0 errors) on the working tree, 20:08 PDT. Working tree has uncommitted hunks from other seats (AGENT_BRIEF.md, STATUS.md, UfoConfig.luau, UfoRun.luau, UfoWorldBuilder.luau); not touched by rc.
Known leads from STATUS.md (older logs, NOT re-verified by rc): selftest 7 FAIL (pass-ownership, AutoHatch, BiggerPen, VIP, Coins2x, gift) on 2026-10-19 glitch seat; guardian "starting fins" row FAIL (cabin seat, 631/635); cabin screenshots and landing glide not done.

Labels: PASS / FAIL / UNVERIFIED (+ how). Every row below is UNVERIFIED until an rc Studio session runs.

## A. Systems (fresh test profile, UfoFreshTest TRUE)
| # | Item | Result | Evidence |
|---|---|---|---|
| A1 | Tutorial start to finish, white chevrons only | UNVERIFIED | - |
| A2 | Launch bar and flush look | UNVERIFIED | - |
| A3 | Flight: wind streak behind UFO, avatar seated, no head out of dome, nothing above dome | UNVERIFIED | - |
| A4 | Landing: egg in the zone's own model | UNVERIFIED | - |
| A5 | Guardian chase: Speed L0 caught on contact | UNVERIFIED | - |
| A6 | Guardian chase: escape after buying Speed | UNVERIFIED | - |
| A7 | Return glide home, avatar seated (landing glide known open per STATUS) | UNVERIFIED | - |
| A8 | Carry egg on head, ghost placement, timer, hatch pop | UNVERIFIED | - |
| A9 | Pen: gate, Equip Best pad, walkers inside fence, pen expansion | UNVERIFIED | - |
| A10 | Upgrades: Thrust any order, 18 levels; Speed in order | UNVERIFIED | - |
| A11 | Shop and offers; Friend Boost row; Helper UFO trip; Auto Place toggle | UNVERIFIED | - |
| A12 | Wheel; index; rewards chest; leaderboards; rebirth | UNVERIFIED | - |
| A13 | Zone travel to zone 9 with Zorblax | UNVERIFIED | - |
| A14 | Escape timeout | UNVERIFIED | - |
| A15 | Selftest all PASS (ServerStorage.UfoTest "selftest") | VERIFIED (fresh session, Play, server Invoke) | PASS 649, 0 FAIL, 2026-10-19 ~20:50 |

## B. Animals
| # | Item | Result | Evidence |
|---|---|---|---|
| B1 | Grid of every species from every zone in empty Edit spot (builders) | UNVERIFIED | - |
| B2 | Broken / floating / missing-part / inside-out / tiny-huge flags | UNVERIFIED | - |
| B3 | Index shows all species | UNVERIFIED | - |

## C. Decorations and world
| # | Item | Result | Evidence |
|---|---|---|---|
| C1 | Floating scan of all decor incl. flags | UNVERIFIED | - |
| C2 | Hub Safe Zone lane | UNVERIFIED | - |
| C3 | Stalls without spinners | UNVERIFIED | - |
| C4 | Empty outskirts | UNVERIFIED | - |
| C5 | Wall decorations | UNVERIFIED | - |
| C6 | Every zone strip at flight height (one screenshot per zone) | UNVERIFIED | - |

## D. HUD
| # | Item | Result | Evidence |
|---|---|---|---|
| D1 | Eggs and Pets plates | UNVERIFIED | - |
| D2 | Other buttons transparent | UNVERIFIED | - |
| D3 | Zone bar | UNVERIFIED | - |
| D4 | Labels hiding over HUD | UNVERIFIED | - |
| D5 | HUD at 1080p | UNVERIFIED | - |

## Fixes made by rc
None. No tiny obvious bugs found, because nothing was run in Studio.

## Open items for the owner
- Studio queue: guardfix holds the lock and is next. rc will take the lock only after guardfix releases and deletes studio.next. Owner to confirm whether rc should wait or take over.

## E. Upgrade Pen sign buy button (3D SurfaceGui; mouse tool cannot reach it, so checked another way)
Equip Slots and Helper signs skipped (GROWALL seat removes them).
| # | Item | Result | Evidence |
|---|---|---|---|
| E1a | Code: SurfaceGui "UfoPenSign" in PlayerGui, Adornee = the PenUpgradeSign part, Face Front, ResetOnSpawn false, Active true, LightInfluence 0 | PASS (read) | UfoPlot.luau ~L362-363 (make SurfaceGui, p.PlayerGui); builder sign UfoWorldBuilder.luau L1198 (H.P "PenUpgradeSign", CanQuery default) |
| E1b | Code: buy button is a TextButton (U.tile) wired with U.tapConnect (Activated + InputBegan/Ended) | PASS (read) | UfoPlot.luau ~L372-389; UfoUI.luau U.tapConnect L200 |
| E1c | Code: tap sends Act "Upgrade","PenCapacity" only when cost is known and cash covers it | PASS (read) | UfoPlot.luau ~L378-388; server H.Upgrade UfoPlotServer.luau L2141 -> P.upgrade |
| E2 | Play: button Activated/InputBegan connections > 0 on the live SurfaceGui | UNVERIFIED | needs Studio turn (execute_luau in Play, client side) |
| E3 | Play: call the same tap handler (or the server Upgrade act) and see a pen step bought, cash down, cell unlocked | UNVERIFIED | needs Studio turn |
| E4 | Screenshot of the sign with the buy button and price | UNVERIFIED | needs Studio turn |
Note: E1 are code reads only, not a Play test. A real-player click on a 3D SurfaceGui is not run by this seat.

## Turn 2 evidence (rc, 2026-10-19 ~20:50 PDT)
- Install.luau via 127.0.0.1:8766, Edit: 66 files, HttpEnabled false after. VERIFIED.
- Selftest PASS 649 (fresh session). VERIFIED.
- Console in Play: no Ufo errors seen in the truncated log. Sound errors "User is not authorized to access Asset" (~40+ asset ids, owner-side access; see audits Sound Access 2026-10-18). Selftest warnings are expected. Still UNVERIFIED for the full console.
- Equip Best label: workspace.World.SafeArea.Plots.Plot1.EquipLabel BillboardGui Label Size {6.4 studs, 1.25 studs} (property read, Server). VERIFIED by property; on-screen look UNVERIFIED.
- Luck x2.0 vs Index tile in a run: NOT checked (UI2 fix pending per coordinator). UNVERIFIED.
- Upgrade Pen sign E2-E4: NOT run this turn (no time left in the 5-min Play budget). UNVERIFIED.
- Sections A1-A14, B, C, D: NOT run this turn. UNVERIFIED.
- Save sent (SaveStudio.ps1). Lock released; studio.next cleared and re-written as rc.

## Turn 3 (rc, 20:45-20:58 PDT) findings
- A1 tutorial start: VERIFIED by screenshot Screenshots/RC_A1_tutorial_start_2026-10-19.jpg (fresh profile Tut 0; objective "Tap LAUNCH UFO to board your UFO / Launch your UFO!"; white chevrons visible; HUD Speed/Thrust/Money; Eggs and Pets plates coloured; "TUTORIAL TEST MODE (fresh profile)" tag). The tutorial was NOT completed in this turn: the walk to the launch pad was not finished (VisCmd tp:pad moved the character to (-180,3,84), which is still at the gate, not the green pad at the right). UNVERIFIED: start-to-finish steps, chevron-only check.
- Note: the Launch objective text says "Tap LAUNCH UFO" but no GUI LAUNCH button exists in PlayerGui (only the tutorial text labels); the board path is the 3D pad. UNVERIFIED how a player boards on a touch device.
- Screenshot Screenshots/RC_A1_at_pad_2026-10-19.jpg shows the same gate spot, not the pad.
- Equip Best animals sign: "EQUIP BEST ANIMALS!" visible on the pen fence.
- Saved, lock released, rc re-queued.

## Turn 3b (rc, 20:46-21:00 PDT) A1 detail
- My lane is Lane 1 (Plot1); own launch pad = Pad1 at x=-60 (LaunchPad tag, LaneIndex 1). Pad3 (x=0) is NOT mine: standing there gives no LAUNCH button. Not a bug.
- On own pad: UFO shown, "Launch!" MainButton visible (rainbow), tutorial arrow + "Launch your UFO!". Screenshot Screenshots/RC_A1_own_pad_launch_2026-10-19.jpg. VERIFIED.
- Real click on UfoHUD.Frame.Main.MainButton (user_mouse_input): boarded; the timing meter appeared with "Tap on the green!". Screenshot Screenshots/RC_A1_after_launch_click_2026-10-19.jpg. VERIFIED (boarding + meter appear). Flight and timing tap NOT yet done.
- A1 overall: still PARTIAL (tutorial steps after the meter not yet walked; chevron-only check on the final steps not done).
- Saved, lock released, rc re-queued.

## Turn 4 (rc, 20:47-20:56 PDT) A1 / A3 progress
- A1 launch: real click on Launch! boarded; timing meter ("Tap on the green!") appeared; a second real click at screen centre started the launch: HUD "Your UFO is digging up an egg / Grabbing an egg..." at 250 m. Screenshots RC_A1_meter_tap_2026-10-19.jpg. VERIFIED (launch step), timing grade NOT checked (which tap was green was not measured).
- Zone bar at top shows 9 zones (PIP PASTURE highlighted). VERIFIED by screenshot.
- Luck x2.0 label: centre top, under the zone bar, NOT over the Index tile (index book icon at top left). VERIFIED in these frames (RC_A1_meter_tap, RC_A3_flight). Guardian label CLUCKZILLA "Extra Fast" shown above a guardian at 250 m.
- A3 flight: screenshot RC_A3_flight_2026-10-19.jpg shows "Fly to the gate: 190 m / Hold W to RUN!" with the UFO on the ground. Wind streak, seated avatar and the dome head check NOT confirmed (the avatar was not visible in this shot). UNVERIFIED.
- A1 tutorial not finished (the rest of the steps not walked). PARTIAL.
- Saved, lock released, rc re-queued.

## Turn 5 (rc) C floating scan (Edit, geometric, local/float_geom_scan.luau logic)
- Scan: 11,227 visible objects under World. FAIL (fixed): 8 StripFun flag models (pole bottom y=23.5, nothing under them in the outskirts, x=+-84, z 1012..10762) were floating in the void. Destroyed in Studio. Before/after: Screenshots RC_C_flag_before_far / RC_C_flag_after_far (void, flag gone) and RC_C_flag_before_near / after_near (zone-1 flag on the lawn). VERIFIED by screen_capture + property read.
- Zone-1 StripFun flag (-84, 4.5, 12): pole bottom moved from 23.5 to 0 (on Ground). VERIFIED.
- Root cause: UfoWorldBuilder H.stripFun placed every flag at H.wallTop() (23.5) where no wall exists. Builder fixed: only zone 1, at ground level. Commit 2b88ed2 (own hunk only). check.ps1 CHECK PASS.
- Still flagged by the strict rule (NOT fixed, needs decision): about 1,300 loose decor parts (Leaf 413, Arm 150, Coral 168, Drip 76, Branch 122, Rock 74, Bunch 66, Hull 22, Eye 42, Nose 21, Hook 14, Beam 12, Lava 9, Ring 19 (Sky), FloatRock 3, Tiger 1, Loft/LoftIn, Door, Knob, Window). Most are canopy or hanging pieces that rest on a trunk or prop, not on a box below. The rule needs prop-level grouping, which is not in the spec. Also Border (-1.4), SideWall, BackWall (Backdrop, below 0 by design). Balloon/Planet/Anchor/Bob excluded per owner.
- Ground-type slabs (Ground, Stream, Floor, Lane, Strip, Road, Path, Pond, Water) are skipped as support-only (their own bottoms are below 0 with nothing beneath).
- Saved, lock released, rc re-queued.

## RC2 turn (seat rc2, 20:52-21:10 PDT)
- B1 PASS (partial): 100 species in C.ANIMALS.Species, all 100 models present in UfoAssets; built a labelled grid at x=3610 in Edit, shots RC2_B_grid_overview / grid_top3 / grid_rows0-2 / grid_A_c0-4_r0-4. Visual read: no broken, inside-out or missing-part model seen in the shots; close-ups of the other 5 columns/rows NOT taken.
- B2 UNVERIFIED for detail: programmatic check (unwelded parts, tiny parts, missing PrimaryPart, height out of 2..80) = 0 flags.
- B3 PASS by code: UfoIndex I.allSpecies() enumerates every C.ANIMALS.Species entry. On-screen Index not opened.
- Grid removed; camera back to Custom. Save sent.
- C2 (remainder) PASS as a scan: contact-support scan (box within 0.2 studs of another object's box) run in Edit. supports=13893, objects=11352, candidates=12541, FLOATING=77 objects.
  - Balloon 266 parts: excluded by design (owner).
  - Rock 74 parts in Zorb Moon strip, x -34..-115, z -10800..-12450, y 2.5..41: FAIL (not fixed; void rocks in outskirts).
  - FloatRock 3 parts at (99..116, 47..62, -12190): FAIL by rule (named float rock, kept unless owner says otherwise).
  - Buoy 21 objects at x=+-68, y=0, z -1263..-8763 (edge of Forest/Desert/Frozen/Lagoon/Jungle strips): FAIL (no support under them at the strip edge). Fix belongs in UfoWorldBuilder buoy placement; not changed (shared file).
  - Flag 5 objects at y=53 (Frozen z -3840..-3860, Lagoon z -6702): FAIL, wall-top height 53 with no wall. Fix belongs in UfoWorldBuilder; not changed.
- A4 (start): tutdone seat OK (tut 11, 3 animals, 5000 coins, egg). Own pad tp:pad, real click on Launch! boarded, real double-click launched: "RUN! Hold W to fly home". Zone bar shows 9 zones, Luck x2.0 under zone bar. Screenshots RC2_A4_board, RC2_A4_launch_flight. Landing in own egg model: UNVERIFIED (flight not completed this turn).
- A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, D1-D5, E2-E4: UNVERIFIED (not run this turn).
- Play stopped; Studio saved; lock released; studio.next cleared. UfoFreshTest TRUE. No reset of owner profile.

## RC2 turn 2 (rc2, queue handed to floatfix)
- A4 landing: UNVERIFIED. Re-run: tp:pad, real clicks launched the tutorial "Fly to the gate: 190 m / Hold W to RUN!" state, but the UFO stayed on the pad under escape:12 (GO input does not replace the Hold W keyboard step). Screenshot RC2_A4_flight_hold.jpg. Flight needs keyboard input (user_keyboard_input) to complete.
- A5-A14, D, E: still UNVERIFIED, not run this turn.
- Play stopped, saved, lock released, studio.next = floatfix.

## RC2 stop (owner pause, 21:36 PDT)
- Stopped at A4: real keyboard W hold (8 s) after the launch clicks; screenshot RC2_A4_keyboard_W.jpg. Flight result not yet read: A4 still UNVERIFIED.
- A5-A14, D1-D5, E2-E4: UNVERIFIED, not run.
- fillclear sent, Play stopped, Studio saved, UfoFreshTest TRUE. studio.lock deleted, studio.next empty.

## RC2 resume (2026-10-20, studio id changed to 2cb34db1)
- A4 flight: PASS (partial). Real clicks launched, then real keyboard W hold 20 s (two holds). The UFO flew the run and the avatar returned with an egg on its head: HUD "Eggs 1", prompt "Tap PLACE EGG, then pick a spot in your pen". Screenshot RC2_A4_W20s_after.jpg. Not checked: the egg's zone model (own-zone egg) and the landing glide. Note: the first 8 s hold moved only 7 m (183 m left); the flight needs the longer hold.
- A5-A14, D1-D5, E2-E4: UNVERIFIED, not run. Next step is "Place Egg" tap and the pen check.
- fillclear sent, Play stopped, Studio saved, UfoFreshTest TRUE. studio.lock deleted, studio.next empty.

## RC2 FINAL SUMMARY (2026-10-20, studio 2cb34db1)
- A4 flight: PASS (partial). Real clicks launch + real W hold 20 s; avatar returned with an egg ("Eggs 1"). Not checked: own-zone egg model, landing glide. Shot RC2_A4_W20s_after.jpg.
- A5 Speed L0 guardian catch: UNVERIFIED. Cluckzilla model present; launch + escape:20 + W 18 s; the run ended at home (pen) with no catch seen. Shots RC2_A5_chase_8s.jpg, RC2_A5_chase_18s.jpg. A "Turn on Notifications" system dialog appeared (not clicked Yes; the owner decides).
- A6 escape after Speed: UNVERIFIED, not run.
- A7 return glide with seat: UNVERIFIED, not run (only the end state seen).
- A8 carry, ghost, timer, hatch pop: UNVERIFIED, not run (egg in hand seen, no ghost check).
- A9 pen gate, Equip Best pad, walkers: UNVERIFIED, not run (pen and "EQUIP BEST ANIMALS" sign seen in shots).
- A10 Thrust order and Speed order: UNVERIFIED, not run (no client Upgrade act sent).
- A11 shop, offers, Friend Boost, Helper, Auto Place: UNVERIFIED, not run.
- A12 wheel, index, chest, leaderboards, rebirth: UNVERIFIED, not run (Index tile and chest seen on HUD).
- A13 zone 9 travel: UNVERIFIED, not run (config has 9 zones incl. Zorb Moon; no travel test).
- A14 escape timeout: UNVERIFIED, not run.
- D1-D5 HUD at 1080p: UNVERIFIED for a full pass. HUD seen at ~1936x1096 window: Eggs and Pets plates, Shop/Index/Rebirth/chest in corners, zone bar with 9 zones, Luck x2.0 under the zone bar and not over the Index tile.
- E2 sign connections: PASS (read). UfoPenSign SurfaceGui enabled, adornee Plot1.PenUpgradeSign, 3 TextButtons Active=true.
- E3 real sign buy: UNVERIFIED. The system notification modal covered the game, so the sign click did not register; client Money 50K -> 84.8K (income only, no 2.5K spend).
- E4 sign screenshot: PARTIAL. Shot RC2_E3_pre_sign.jpg shows "Upgrade Pen Slots 6->9 $2.5K". Buy not verified.
- Slip: I sent "money:0" once on the test seat (coins set to 0 on the test profile, not restored). Harmless test profile; noted.
- Stopped: fillclear sent, Play stopped, saved, UfoFreshTest TRUE, studio.lock deleted, studio.next empty.

## RC3 (seat rc3, 2026-10-20, PDT; fresh test profile, UfoFreshTest TRUE, owner save untouched)
Session 1 (15:10-15:22): studio.lock taken as rc3; Play run; harness only (tutdone, money, thrust:500, reachzone:Forest, tp:pad, Act Board, buy:speed:1-3, Act Upgrade PenCapacity). Session restarted at 15:22: Play was already stopped, lock refreshed as rc3, Studio id changed to a63b5906.
Screenshots: `UFO for Eggs\Screenshots\RC3_*.jpg`.

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Landing egg: Egg_<Zone> model + size count-up on Forest landing | UNVERIFIED | Forest run Succeeded -> Delivering -> Idle (client Fx log). Count-up not captured; no screenshot of label. Egg models live in UfoAssets (Egg_<Zone>), not Workspace. |
| 2a | Farm launch at Speed L0 caught | PASS (state only) | Client Fx log: Boarding, Timing, Launching, Extracting, Escaping, Failed. Reason "Caught" not read from payload. |
| 2b | Speed L1-L3 then escape ends Home with egg | PASS (state) | After buy:speed:1-3, HUD Speed 82 (RC3_04). Farm run: Escaping, Succeeded, Delivering, then Idle. Egg-at-Home not separately checked. |
| 3 | Return glide, avatar seated, nothing above dome, mid-glide shot | UNVERIFIED | RC3_05 shows the UFO already in the pen, avatar seated, after the glide. No mid-glide frame. |
| 4 | Hatch shake, crack, pop, screenshot | NOT RUN | Egg "Ready in 7m 30s" in pen (RC3_05). Grow All not used yet. |
| 5 | Upgrade Pen sign buy | PASS (handler route); 3D click NOT run | Sign text before: "Slots 6 -> 9 | $2.5K"; after Act("Upgrade","PenCapacity"): "Slots 9 -> 12 | $300K". Pen grew. RC3_06 before-shot. 3D click on SurfaceGui did not register via mouse tool. |

Harness note: Studio test profile left with thrust 500 and cash ~1.3M (fresh profile only). Run clean up (fillclear, stop Play) before release.
Session 2 (15:23-): Play re-run on Studio a63b5906. Forest Board via Act: Escaping -> Succeeded -> Delivering -> Idle (client Fx log). RC3_07 taken after landing, UFO not in frame, pen visible; no count-up frame.
- Item 1 still UNVERIFIED: count-up not captured. Next turn: Board Forest, poll for Run:Delivering, screenshot inside the 1 s count-up.
- Item 3 still UNVERIFIED: no mid-glide frame (Delivering to Idle is too short for the screenshot tool latency).
- Item 4 NOT VERIFIED: skiphatch returned 0 (no growing egg). A Wobblechick toast appeared (RC3_08), so an egg hatched, but shake/crack/pop not captured. vis pets granted 3 eggs; Act PlaceEgg attempts did not place any egg. Next turn: place via the ghost UI, then skiphatch, capture.
- Items 2 and 5 as in the table above.
Cleanup: fillclear (nothing to clear), Play stopped, UfoFreshTest TRUE.

## RC (seat rc, 2026-10-20 16:05-16:16 PDT, studio fe3176d6; fresh test profile, UfoFreshTest TRUE, owner save untouched)
Commit 1aa2d7c "WINDFIX: destroy wind streak in run cleanup" (UfoRun.luau, WINDFIX hunks only; whitespace-only meter hunks left unstaged). check.ps1 CHECK PASS. Install 66 files, HttpEnabled false. Selftest PASS 651, 0 FAIL.
| # | Result | Evidence |
|---|---|---|
| A4 landing egg in zone model | UNVERIFIED | not looked at this turn |
| A5 Speed L0 caught | UNVERIFIED (rc3 state-only PASS stands) | - |
| A6 escape after Speed | VERIFIED (state + frame) | buy:speed:1-3 -> HUD "Speed: 82"; real click launch, escape:25 + real W hold: Fx Escaping 775.2 -> Succeeded 780.3 -> Delivering -> Idle 782.1; "EGG SECURED!" over Safe Zone. RC3_11_escape_speed82_egg_secured.jpg |
| A7 return glide, avatar seated | UNVERIFIED | 250 ms burst across Delivering (1.8 s): only the tractor beam is in frame, UFO and avatar above the camera. No seated frame. |
| A8 hatch | PARTIAL | Burst at ~200 ms across skiphatch on 3 auto-placed eggs: eggs standing -> green-outline animal reveal -> white pop flash + "EPIC! Puffle Puffer" + "You hatched a Puffle Puffer!". RC3_09_hatch_sequence.jpg. Shake and crack frames NOT seen (eggs gone between two frames; pen full = "pet sent to your inventory" path may skip the crack). Carry/ghost not checked. |
| A9 pen | UNVERIFIED | - |
| A10 upgrades order | UNVERIFIED | only Speed 1-3 bought in order |
| A11 shop | PARTIAL | Event Egg (Meteor forced via UfoTest event): card with odds, real click -> Roblox "Buy item: Event Egg 45 (49 struck)" test prompt, closed with X, NOT bought (RC3_10_event_egg_prompt.jpg). Grow All card shows 9, live GetProductInfo = 9: VERIFIED. Faster Helper card present but shows OWNED (UserOwnsGamePassAsync = true on the Studio account), live price 180 by API (config fallback 199) - price on the card NOT seen. Auto Place: 3 granted eggs placed themselves. Friend Boost row "+0%" on HUD. Helper trip UNVERIFIED. |
| A12 wheel/index/chest/boards/rebirth | UNVERIFIED | tiles seen on HUD only |
| A13 zone 9 | UNVERIFIED | - |
| A14 escape timeout | UNVERIFIED | - |
| D1 Eggs/Pets plates | VERIFIED (look, frames) | right side, Eggs badge "1", Pets 7/7 |
| D2 other buttons transparent | UNVERIFIED | - |
| D3 zone bar | VERIFIED (frame) | 9 zones, PIP PASTURE first, ZORB MOON last (RC3_11) |
| D4 labels hiding over HUD | UNVERIFIED | - |
| D5 HUD at 1080p | UNVERIFIED | window was ~1914x838 viewport, not 1080p |
| E2-E4 pen sign | unchanged (rc3: handler route PASS, 3D click not run) | - |
Bugs found:
- UfoShop.luau:265-266 - layer.Destroying handler re-parents icons that are already being destroyed: console spam "The Parent property of FallIcon is locked, current parent: NULL, new parent FallPool" (hundreds per shop session), and dead icons go into fallPool. Not fixed (not my file).
- Analytics warning "[Analytics] not in Analytics Plan: event HelperTrip".
- Stale UfoEggTag BillboardGui left in PlayerGui after a hatch (Adornee "Shell" with Parent nil, text "Common Egg/7s"): leak, invisible. UfoPlot.luau ~L496-509 tag cleanup / UfoHatch copy. Low.
- Check (design, not proven bug): Meteor Event Egg odds show Secret 1.4% above Legendary 0.62% and Mythic 0.21% (UfoSim.eventEggOdds -> rarityTable, best zone).
- "Turn on Notifications" opt-in modal pops mid-session after a run (not clicked).
Cleanup: fillclear (nothing), event auto, Play stopped, UfoFreshTest TRUE, HttpEnabled false, saved (no publish), studio.lock deleted, studio.next empty.
