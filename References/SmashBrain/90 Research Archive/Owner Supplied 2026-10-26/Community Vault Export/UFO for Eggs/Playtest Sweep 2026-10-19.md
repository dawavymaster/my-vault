> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Playtest Sweep 2026-10-19 (seat: playtest)

Status: IN PROGRESS. Turn 1 done (tutorial start, first board, first launch tap). Not yet done: egg pickup/carry, ghost placement, hatch, pen gate, upgrades, guardian chase, shop, wheel, index, chest, settings, leaderboards, zone travel, 0/90/180 camera turns.

## Session setup
- Fresh profile: workspace UfoFreshTest = true set in Edit, server scope _StudioFresh. Profile read: Coins 0, Tut 0, Items ItemA/ItemB, FirstJoin set this session. VERIFIED (execute_luau get).
- Selftest: 624/625 - FAIL "fill() is idempotent" (UfoServer.luau, another seat's uncommitted edit, as noted in a998e02). VERIFIED (1 run, 23:59).
- Owner profile (3744109040) not touched. VERIFIED (no reset/write calls).

## Turn 1 results
- Tutorial step 1 "Launch your UFO!" shown with "Tap LAUNCH UFO to board your UFO". VERIFIED (screenshot PT_01_fresh_start).
- Board via harness (VisCmd tp:pad, then board): tutorial moved to "Tap on the green!" with timing meter. VERIFIED (PT_02_boarded_launch_ready). Note: this is the harness, not a real tap on the LAUNCH button. Real LAUNCH button was not found as a visible TextButton ("launch buttons: none") - UNVERIFIED how a kid taps it.
- Timing: Space tap at meter -> "Your UFO is digging up an egg / Grabbing an egg...", zone bar shows 9 zones. VERIFIED (PT_03_after_tap_green).
- Next text after ~6 s: tutorial banner gone, HUD shows "Launch!" and "Gold Rush! 5:52" event, Money still $0, no egg on hand observed. UNVERIFIED what happened to the run (not captured).

## Sound assets (coordinator request)
- Console during Play (partial, output head truncated by the tool): 23 unique failing asset ids seen in the visible part, all "User is not authorized to access Asset" / "experience doesn't have access permission".
- Traced all 23 ids (execute_luau, Server): every one is a Sound under ServerStorage.OwnerReference.Animals.<Zone>.Guard.HumanoidRootPart (AfterWakeSound, FootstepSound, Hit, SleepSound, Detected) - the owner's reference guard models, not our C.SFX table. grep of UfoConfig/UfoUISound/UfoModel*/UfoAnimate found none of the 23 ids. VERIFIED (ids/paths), full count UNVERIFIED (console head truncated).
- Sound key-level check of C.SFX (the 135 claim) not yet done.

## Label / notification checks (coordinator requests)
- Thrust/Speed stands + a998e02 label hide: "Speed Upgrade" sign was visible at left, not overlapping HUD in PT_02. Full check (near stands and in pen, with overlap) NOT done yet.
- UfoNotify opt-in (first hatch once, not on second hatch): NOT done yet.

## Bugs / glitches logged
- B1 (minor, UNVERIFIED cause): after the tap the tutorial banner disappeared while Money stayed $0 and no egg was visible - run outcome not captured. Repro: fresh profile, board, tap on green.
- B2 (test-harness only): LAUNCH button not found as visible TextButton on the client; the board path only works via harness command. UNVERIFIED whether a real kid can tap it.

## Turn 2 (00:03-00:09)
- Run 1 with the fresh profile: "Grabbing an egg..." then "Fly to the gate: 190 m" and "Hold W to RUN!". Holding W for 8 s ended the run with the egg on the head carry, "Common Egg x1.0", tutorial "Place your egg!". VERIFIED (PT_05). Egg pickup and head carry seen. Escape/guardian NOT seen. Run was short, cause UNVERIFIED.
- Eggs count 1, Money $0. VERIFIED.
- BUG B3 (open): Ghost placement after tapping "Place Egg": the ghost egg ring stays RED on every spot tried (under the player, near the fence, open floor at x 1450). "Place Here" (UfoHUD MainButton, center ~983,684 GUI) did nothing: still in placement mode after click. Repro: fresh profile, finish run 1, tap Place Egg, tap floor, tap Place Here. Cause UNVERIFIED (possible no-room rule: profile ActiveSlots 0 / Active [] / PenCapacity 0). Screens PT_06..PT_09.
- Dark empty bar with a red X sits at top-centre during placement (no text). Looks like a blank toast or panel. Logged as B4 (UNVERIFIED what it is).
- Still not done: hatch, pen gate, expansion, upgrades, guardian chase, shop, wheel, index, chest, settings, leaderboards, zone travel, 0/90/180 camera turns, label-hide check (a998e02), UfoNotify check, sound key check.

## C.SFX key check (file side, coordinator request)
- UfoConfig.luau C.SFX block (lines 1007-1083) has 66 sfx() rows (keys listed below); 3 ids are used by two alias keys (9113263647, 9113959343, 9126073001). The whole config file has 135 sfx() rows. VERIFIED (grep of the file).
- None of the 23 failing ids from the Play console appear in any .luau file in the repo (0 of 23). VERIFIED (grep).
- All 23 failing ids are Sounds under ServerStorage.OwnerReference (owner's reference guard models). VERIFIED (Studio Server read, turn 1).
- So the C.SFX rows are not the source of the "not authorized" lines seen in Play. Full console count and whether each C.SFX id loads in Play = UNVERIFIED (console head truncated; not counted in Studio yet).
- Keys: IgnitionBoom LaunchWhoosh LaunchWhooshLoop ZonePass AirBrake UfoEngineLoop GuardianScreech_Farm GuardianWings ChaseWarnClose ChaseWarnDanger GuardianTelegraph ShieldHit ShieldDing EggLost EggLostThud EggLostTail SafeStinger EggCrack1-3 RevealCommon RevealRare RevealLegendary RevealFanfare IndexNew MeterChargeLoop MeterTick MeterTap ResultWeak ResultGood ResultGreat ResultPerfect ResultPerfectDing ScannerHum BeamOn GroundRumble GroundBreak EggRise EggCapture EggCapturePop TrainTick TrainRumbleLoop StatMilestone BoardClunk DomeClose PlaceThunk UpgradeBuy CashTick UiClose HubMusic EscapeMusic AnimalCry_Wobblechick BandTick GroundCrack CapturePop NewBest RunMusic GuardianScreech_Forest GuardianScreech_Desert GuardianScreech_Frozen GuardianScreech_Dino Click Whoosh Cash EggPop Crack.

## Shop checks to run (offers seat commit 0a5ff8d, coordinator request)
- S1: Starter Pack shows a 24 h countdown starting at first sight.
- S2: X2 Cash and Starter appear first; Pro Pack ad hidden before the first rebirth.
- S3: during an event (harness event verb), the Event Egg tile shows its odds and reads "Coming soon" with no prompt.
- Take screenshots for each. Not run yet.

## Turn 3 (00:33-00:41)
- Fresh session (new _StudioFresh scope). Board via harness, first tap (Space) -> run -> hold W 9 s -> egg carried, "Place your egg!". VERIFIED (PT_10).
- B3 placement: on the green pen ground, Place Egg then a floor tap placed the egg straight away ("Your egg is growing! Ready in 2s", then "Hatch your egg!"). No red ghost on this spot. VERIFIED (PT_11). The earlier red ghost (turn 2) was on the yellow pen floor. Cause and whether the fix covers that spot UNVERIFIED (one run, not repeated).
- Hatch: egg hatched by itself, Pets 1/7, Money $19 (+$2.4/s), tutorial "Upgrade your Thrust!". VERIFIED (PT_12).
- Notify opt-in: server flag NotifyShown = true after first hatch (VERIFIED, Server read). No prompt captured on screen; visual render UNVERIFIED. Second hatch NOT done.
- Not done this turn: shop checks S1-S3 (offers commit 0a5ff8d), second hatch, pen gate, upgrades, guardian chase, camera turns, wheel, index, chest, settings, leaderboards, zone travel, a998e02 label check.

## Turn 4 - shop checks (offers commit 0a5ff8d)
- Setup: fresh session, harness vis tutdone (tut 11, 3 animals, 5000 coins, one egg) on the fresh profile only. Shop opened from the Left column button. VERIFIED (PT_13 and PT_14 screenshots show the shop open).
- S1 Starter Pack countdown: Starter Pack tile in Booster Packs reads "Ends in 23:59:50" at first look, i.e. a 24 h window started at first sight. VERIFIED (text read, Client). Screenshot of that tile not taken (scroll position).
- S2 order and Pro Pack: the HUD ad rotator showed X2 CASH [15 MINUTES] and later STARTER PACK 3X VALUE. PRO PACK text exists in the GUI but its position is at the same spot as the other ad labels, so it is not clear it is hidden. Not confirmed on screen. UNVERIFIED. The "before first rebirth" wording of the check was not tested beyond one session (rebirths 0 in this profile).
- S3 Event Egg: harness event Ruby 30 (UfoTest Invoke "event", "Ruby", 30). Booster Packs shows an "EVENT EGG" tile, "Ruby Night - while it lasts", odds Rare 77% / Epic 11% / Legendary 3.3% / Mythic 1.1% / Secret 7.7%, and "Coming soon" at the bottom of the tile. Text VERIFIED (Client read). Tile screenshot not captured (scroll position); the HUD Ruby timer (29:42) was on screen (PT_16). No prompt/buy button text found on the tile (UNVERIFIED that no hidden button exists). Event then cleared (event clear).
- Note: UfoEventServer's Ruby event made the HUD show a Ruby timer and "Ruby Night! Ruby eggs can appear!" banner. Looks right; not judged.
- Not done: second hatch (notify once check), pen gate and expansion, upgrades, guardian chase and camera turns, wheel, index, chest, settings, leaderboards, zone travel, a998e02 label check.

## Turn 5 - guardian chase (priority 1, partial)
- Fresh session, tutdone + event:off. Board + tap, then VisCmd escape:25 (client). The run ended with "EGG SECURED!" and "You make $50M Offline A Day!" (the egg was collected; no guardian seen). VERIFIED (PT_17). The chase was not active during the escape hold, so this is not a caught/escape test. UNVERIFIED why the run ended that way.
- Harness "chase" (vis) started a guardian chase on the server (returned start pos -53.45, 51, -220). PT_18: the player was on foot in the pen, no escape UI and no UFO. Chase outcome and escape UI NOT observed. UNVERIFIED.
- Camera turns 0/90/180 deg during escape: NOT done (no escape ran; camera turn needs a mouse drag during escape).
- Next turn: board, then keep holding the escape while the chase runs; capture caught and escape; do 90 and 180 deg drags.

## Turn 6 - guardian chase retry (priority 1, still partial)
- Board via harness, then the Launch button (HUD MainButton, clicked at GUI 983,684) starts the run. This worked when the Space tap did not. VERIFIED (PT_19: "RUN! Hold W to fly home - A / D to steer").
- Holding W 10 s: the run returned home with the egg in the pen (Pets 4/7, Eggs 1 shown, pen hatched an egg). VERIFIED (PT_20). No guardian seen. Caught and escape NOT observed.
- Bug note (UNVERIFIED): the Space tap after boarding did not start the run in this session, while the first session it did. Timing of the tap vs. the meter is the likely cause (the tap came 1.5 s after board). The button press worked.
- Camera turns 0/90/180 deg still NOT done.
- Next turn: the chase needs a run that goes far (more flight time before home); try holding W with A/D steering for 25 s, or the chase harness verb while flying.

## Chase plan (file side, from coordinator hints + code read)
- Guardian is created by F.guardianEmerge in UfoRunPhases.luau:357 (only when the run reaches the escape with a distance dx), then F.guardianStart at UfoRunPhases.luau:377 starts the chase at the Escaping frame. So the guardian only exists on a run that reaches escape; zone 1 chase is reached by a flight with enough distance.
- C.GUARDIANS (UfoConfig.luau:555): Farm = Cluckzilla, Pursuit 135, StartGap 220, Grace 0.2, Shield = 1 (tutorial run 1 shield per coordinator). Forest (Grumblehoot) Shield 0, Grace 0.45.
- Plan: money to reach Farm, run 2+ with Speed L0 for the caught case, then buy Speed and retry for escape; camera 0/90/180 during escape.

## Turn 7 - chase on Forest (zone 2), partial
- Fresh session: tutdone, event:off, money:50000000 (dev money, fresh profile only), reachgate (reached Forest at 1000 studs). VERIFIED (text).
- Board by harness, Launch button clicked: run started, "243 m" shown (PT_21). VERIFIED.
- Hold W 15 s total: run completed, UFO returned, player on foot by a red wall, "SKIP >>" button shown, Pets 5/7, Money $50.1M (PT_22). VERIFIED. No guardian and no escape/caught UI seen. Forest guardian NOT met: the W-hold ended the run before an escape started. UNVERIFIED whether a guardian should appear on this path.
- Not done: caught case (Speed L0 at Farm), escape with camera 0/90/180, pen gate, upgrades.
- "SKIP >>" button after return is not yet identified (UNVERIFIED, could be the hatch/result skip). Next turn: read its label source before testing.
- Note: harness "chase" verb on foot started a server guardian chase earlier (turn 5) with no visible effect on foot. A caught/escape test needs a flight that stays in the escape phase, not a W-hold that returns home.

## SKIP >> identified (file side)
- "SKIP >>" is the hatch reveal skip: UfoHatch.luau:317 (52 px tap target under the hatch, jumps to the reveal, per the juice seat 2026-10-18 note at UfoHatch.luau:310). It is not a run/escape button. Seen after the Forest run (PT_22) so it was likely the hatch reveal of the pen hatch, UNVERIFIED on that frame.
- guardianStart call site: UfoRunPhases.luau:377-379 (inside the Escaping frame, pcall; a failure logs "[Run] guardianStart failed"). So a missing chase is either guardianStart erroring (warn in Output) or the escape never reaching this frame.

## Turn 8 - Farm guardian retest (escape:20, Speed L0)
- Fresh session: tutdone, event:off, money 50M. Run 1 (tutorial): board, Launch, escape:20 held. Console tail: no "[Run] guardianStart failed", no guardian warning, only asset and analytics lines. VERIFIED (console read, truncated head).
- Run 2 (Farm, Speed L0): board (HUD showed RUN! already), escape:20 held 20 s. Result: egg collected, "Your egg is growing! Ready in 8s", Pets 4/7, Money $50.3M. PT_23 (run 2 boarded), PT_24 (back home). VERIFIED.
- Guardian: NO model named Guardian/Cluck/Honk/Zorb/Zorblax in workspace (client and server reads, VERIFIED). No caught or escape UI seen.
- guardianStart / emerge calls: NOT instrumented (no server state reader for run records in this harness). UNVERIFIED whether guardianStart fires. Decision inputs (zone, run count, shield, distance) NOT read.
- Blocking condition (to confirm): the run completed to home with the egg in about 20 s. If the escape frame runs, F.guardianStart (UfoRunPhases.luau:377) should fire; no failure warn in console. So either the escape frame is not reached (run ends at Extracted) or the guardian is not spawned. Needs a server-side record read to tell which.
- Next: add a server-side read of the active run record (state, zone, guardian flags) during the run, and retry with escape held after the Extracted state.

## Re-scope (coordinator, 00:54)
- GUARDFIX seat owns the missing-guardian bug (studio.next = guardfix). Chase retest waits until GUARDFIX reports.
- Skipped by this seat (VERIFY seat covers them): pen gate, Helper, Friend Boost, notifications.
- Remaining for this seat, in order: upgrades (Thrust any order, Speed in order), a998e02 label check, wheel, index, chest, settings, leaderboards, zone travel.

## Chase retest - first item next turn (coordinator, 00:56)
- GUARDFIX could not reproduce the missing guardian: fresh profile, Farm launch 2, Speed L0, escape:20 -> Cluckzilla emerges (client model at ~14.9 s), chase runs, Caught at 21.8 s.
- My earlier read (turn 8) was likely too early, or on the wrong datamodel (I read the CLIENT workspace only after ~5 s; the guardian model may appear later), or launch count differed.
- Retest: fresh profile, Farm launch 2 at Speed L0, escape:20, watch 25 s, look in the CLIENT workspace for the guardian model. Caught and escape, plus camera 0/90/180 deg during escape.

## Turn 9 - chase retest (blocked, partial)
- Fresh session (no tutdone). Launch 1: board, Launch button, escape:20 held. Egg collected: "Place your egg!". VERIFIED (PT_25).
- Launch 2 attempt: board + Launch did not start a new run because the egg was still in hand (Place Egg state). Then Place Egg -> floor tap -> "Place Here" stayed on screen after two clicks. The egg did NOT place. Same symptom as B3 (turn 2). VERIFIED (HUD text "Place Here" still up at +6 s and +9 s).
- Result: no Launch 2, so no chase retest. The client guardian check (poll 20 s) ran on the wrong state (no run) and found nothing. Not a guardian result.
- New data for B3: placement stuck in this fresh session on the green pen floor (turn 3 it placed on the first try in a fresh session). The cause may be the tap spot (1150,620 GUI) or the placement state; UNVERIFIED. Needs PLACEFIX/guardfix info.
- Blocks the chase retest. Not yet done: 0/90/180 camera, upgrades, a998e02 label check, wheel, index, chest, settings, leaderboards, zone travel.

## Turn 10 - seat PLAYTEST2 (takes over the sweep, 18:10-18:20)
- Lock taken (studio.lock, studio.next = playtest2). Studio id eb013d86. Play, UfoTest hook is server-side only (created at server start), so harness verbs run in Play, not Edit.
- Server: vis tutdone (fresh session), vis event:off. VERIFIED (returned text).
- Client: VisCmd tp:pad, board, escape:20 on UfoWindows. Result: Cluckzilla model present in CLIENT workspace (VERIFIED, read at ~25 s). Run stayed at "RUN! Hold W to fly home" with the UFO hovering. A second escape:20 did not move the UFO (screen unchanged at +10 s). No "Caught" or escape UI seen. Chase outcome UNVERIFIED.
- Not done: the Farm launch 2 at Speed L0 (the GUARDFIX recipe), camera 0/90/180 during escape, upgrades, a998e02 label check, menus, zone travel.
- Console: 100+ "not authorized" sound lines (the owner's OwnerReference guard sounds, as in turn 1). Head only read.
- Stopped Play. Lock released at end of turn. UfoFreshTest checked (see next line).

## Turn 11 - P0 stuck-escape check (coordinator request, PLAYTEST2)
- File side: Escaping ends only by gate crossed (R.succeed), Caught/Shield via F.runEvent, or a packet failure (UfoSim S.checkEscape: no packet for V.TIMEOUT=6 s -> "Timeout"; bad packets -> "Invalid"). C.RUN.TIMEOUTS.Escaping = 180 is defined in UfoConfig.luau:853 but no code reads it (grep). So a client that keeps streaming packets while hovering (W released) is never timed out.
- Hold-to-fly: GO/W sets throttle 1 only while held (UfoEscape.luau E.input). escapeHold sets goHeld true then task.delay(secs) clears it, so a second hold can be cut short by the first hold's timer (minor, harness only).
- Repro (fresh Play, tutorial run): escape:20 from boarding, server RunState Escaping from ~12 s. At ~30 s the UFO hovered with "Fly to the gate: 190 m / Hold W to RUN!" (RunState still Escaping, packets flowing). escape:12 then took it home: RunState Idle, egg collected, "Place your egg!". VERIFIED (server attribute reads + screenshots).
- Not reproduced as a soft lock: a hover is only a stall while W is up. Possible P1: no max escape duration (a kid who walks away keeps the run open). UNVERIFIED that the phone GO path behaves the same.
- Placement (fresh run 1 egg): user_mouse_input click on Place Egg (957,742) then floor click (1000,640) did not start placement (still "Place your egg!"). UNVERIFIED cause (click position or mode). Farm launch 2 / Speed L0 / escape:20 chase NOT run this turn.
- Stopped Play, Studio saved. UfoFreshTest true (VERIFIED). Lock released at end of turn.

## Turn 12 - Farm launch 2 chase (PLAYTEST2, server path per coordinator)
- Fresh Play. Server: event:off, tutdone, money:50000000 (tut 11, 2 animals, egg test-546cc451). VERIFIED (returned text).
- Client: tp:pad, board, escape:20 = launch 2 on Farm (Pip Pasture). Cluckzilla present in the client workspace (VERIFIED, FindFirstChild at ~30 s). RunState Escaping from ~t12.
- Hold ended at ~22 s; the UFO hovered at the pad with "RUN! Hold W" (same stall as turn 11, expected: no W, no thrust).
- Re-hold escape:30: RunState Idle within ~6 s, Cluckzilla gone, player back in the pen with "Hatching!" and +$6. No "Caught" text or screen seen. Caught vs. escape is UNVERIFIED (the run returned home fast, so it likely succeeded, not caught).
- Not done: Speed purchase, escape at Speed (camera 0/90/180), upgrades, labels, menus, zones. Those need the chase to be a true caught case first.
- Stopped Play, saved Studio. UfoFreshTest TRUE. Lock released below.

## Turn 13 - camera turns during escape (PLAYTEST2, coordinator order 1)
- Fresh Play; server: event:off, tutdone, money:50M (tut 11, 3 animals, 5000 coins, one egg). Client: tp:pad, board, escape:40. VERIFIED (returned text).
- Waited until RunState Escaping (Extracting ran ~10 s first). Held W (user_keyboard_input keyDown W). CurrentCamera set Scriptable, yawed 90 deg, then 180 deg (CFrame). Screenshot Cam90_escape: UFO visible over the course, "250 m" label, HUD normal.
- Run finished within ~4 s of the W hold: "EGG SECURED! You make $50M Offline A Day!" back in the pen. VERIFIED (screenshot Cam180_escape_a). So the UFO did fly home with the camera turned.
- A/D steering during escape: a 1.2 s A press happened after the run had ended, so steering is UNVERIFIED. The escape was too short to test steering. Needs a longer escape (Speed/Thrust bought) to judge.
- Camera restored to Custom, keyUp W sent, Play stopped, Studio saved. UfoFreshTest TRUE.
- Not done this turn: upgrades (order 2), labels (3), menus (4), zones (5).
- Handoff: studio.next = cluck (round-robin playtest2 -> cluck -> verify -> placefix -> playtest2). Sweep still open: upgrades, labels, menus, zones, steering.

## Turn 14 - steering attempt (PLAYTEST2, after studio.next = playtest2)
- Fresh Play; server tutdone + money 50M + event:off. Client tp:pad, board, escape:40. Waited for RunState Escaping (about 20 s of Extracting first).
- Runtime UFO model Workspace.Runtime.UFOs.UFO_3744109040 (name uses the Studio user id) stayed at pos (-60, 4, 8), look -Z, through the escape:40 hold window (the hold had already expired by then). Held W then A: no visible motion for 1.5 s; run finished Idle with egg home ("You make $50M Offline A Day!") within a few seconds of W. VERIFIED (server attribute and screenshot Steer_b).
- A/D steering: UNVERIFIED. The return home is too fast to measure steering at zone 1 with no upgrades. Needs a longer flight (Thrust/Speed) to test.
- Not done: upgrades, labels, menus, zones.
- Stopped Play, saved Studio. UfoFreshTest TRUE. Releasing the lock and writing "cluck" into studio.next.

## Turn 15 - upgrades + label glance (PLAYTEST2)
- Fresh Play; server: event:off, tutdone, money:1e9 (1,000,000,000). VERIFIED (returned text).
- Client VisCmd buy:thrust:3 (out of order) -> HUD Thrust 0 -> 420. VERIFIED (screenshot Upg_after_buys).
- Client VisCmd buy:speed:2 (out of order, before item 1) -> HUD Speed stays 0. VERIFIED (same screenshot). Blocked as the Speed-in-order rule says.
- buy:speed:1 (in order) -> HUD Speed 0 -> 12. VERIFIED (screenshot Upg_speed1).
- Labels: "Thrust Upgrade" sign at the stand is clear of the HUD buttons in Upg_speed1. A "SPEED" sign at top-right sits next to the Starter Pack ad rotator, not over a button. a998e02 hide-on-overlap rule itself not tested. PARTIAL / UNVERIFIED.
- Not done: menus (wheel, index no-freeze, chest, Auto Place toggle, leaderboards), zone travel (reachgate / zone 9).
- Stopped Play, saved Studio. UfoFreshTest TRUE. Releasing the lock and writing "verify" into studio.next.

## Turn 16 - menus + zones (PLAYTEST2), partial, final summary
- Fresh Play; server: event:off, tutdone, money 1e9, reachgate ("reached Forest at 1000"). VERIFIED (returned text).
- Wheel: open:Wheel renders the full wheel, Spin (1) button, +3 Spins (18 gems), MEGA DEAL. VERIFIED (screenshot Menu_wheel).
- Wheel spin: a click on the Spin (1) button at (957,697) did NOT register (wheel still at rest, Spin (1) still shown after 4.5 s). FAIL/UNVERIFIED: the click may have missed, not necessarily a bug. Retry needed.
- Not done: index category switching (freeze check), rewards chest, Auto Place toggle in settings, leaderboards, zone travel to zone 9.
- Forest reached via reachgate (zone 2). Zone 9 not tried.
- Summary of the sweep so far: Upgrades PASS (Thrust any order, Speed in order, Speed out of order blocked). Labels PARTIAL. Chase: Farm chase reached with Cluckzilla; the Caught case is covered by GUARDFIX. Camera 90/180 during escape: PASS (UFO flew home). A/D steering: UNVERIFIED. P0 stuck-hover: not a soft lock while W is up, but a hover has no max duration (possible P1). Placement with mouse clicks: FAIL in turn 11 (UNVERIFIED cause; PLACEFIX owns it).
- Stopped Play, saved Studio. UfoFreshTest TRUE. Releasing the lock now and writing "verify" into studio.next.

## Turn 17 - wheel retry, index, settings (PLAYTEST2)
- Fresh Play; server: event:off, tutdone, money 1e9, reachgate (Forest). VERIFIED.
- Wheel spin: the earlier miss was the coordinate frame. Spin (1) is a TextButton at AbsolutePosition centre (956,541) in this layout. Click there -> "You got Mystery Egg" and the Spin button then shows a 23:59:33 cooldown (the free daily spin). PASS (screenshot Wheel_spin_retry). The earlier click at (957,697) was off-target.
- Index: Normal -> Gold -> Ruby -> Cosmic by clicks at the button centres; title updated to "Index: Cosmic"; client RenderStepped held ~228 fps during the switch (no freeze). PASS (screenshot Menu_index_open, title read).
- Settings: opened. Music, Sound Effects, Screen Shake, Show VFX, Show Others' Animals, Show Your Animals all visible. Auto Place is NOT in view; the list scrolls and I did not scroll to it. UNVERIFIED.
- Not done: rewards chest (the FREE REWARDS chest in the plaza), leaderboards, zone 9 (only Forest/zone 2 reached via reachgate).
- Stopped Play, saved Studio, UfoFreshTest TRUE. Releasing lock and writing "verify" into studio.next.

## Turn 18 - FINAL (PLAYTEST2): settings, chest, leaderboards, zone 9, placement
- Fresh Play; server: event:off, tutdone, money 1e9, reachgate (Forest). VERIFIED.
- Auto Place: scrolled the Settings list to Auto Place (label y=560). Click 1: On -> Off. Click 2: Off -> On (text read after each). PASS (screenshot Settings_scrolled shows the row before the toggle).
- Auto Place ON effect: after the toggle, the wheel Mystery Egg was placed by itself ("Your egg is growing! Ready in 8s"). VERIFIED (screenshot Rewards_chest).
- Rewards chest: the FREE REWARDS chest is in the plaza (in-world, glowing). The VisCmd open:Rewards opened no window. Chest NOT opened. UNVERIFIED.
- Leaderboards: the four boards (Weekly Top Spender, Time Played, Furthest Launch, Top Cash/s) render with "Be the first!". Render VERIFIED; values/refresh UNVERIFIED.
- Zone 9: not reached. reachgate only gets to Forest (zone 2). UNVERIFIED.
- Real-click placement: not run this turn (Auto Place placed the egg on its own). UNVERIFIED for PLACEFIX 9b4b5a5.
- Stopped Play, saved Studio, UfoFreshTest TRUE. Releasing lock; writing "verify" into studio.next (verify is next in the round).

## Turn 19 - FINAL 2 (PLAYTEST2): chest, zone 9, Auto Place off + real-click placement
- Chest: walking the character into the hub FreeRewardsCircle (tag UfoStandCircle, Menu=FreeRewards) opened the "Free Reward" window by itself (Buttercup Calf + WHEELSPIN; requirements "Like the Game!" and "Join the Group" ticked). PASS (screenshot Chest_walk). Claim not pressed (not tested; "Like" requirement state not checked).
- Zone 9: thrust:33000000 and zone:ZorbMoon (secured) set on the test profile. Thrust shows 33M on HUD. But BestDist is still Forest's start (reachgate only reaches Forest). The landing picker is range-limited, so a zone 9 launch was NOT run. NOT reached. Zorb Moon screenshot NOT taken. UNVERIFIED.
  - Gap: no harness verb sets BestDist past Forest. Suggest a "reachzone:<id>" verb (BestDist = ZONES[id].Start) in UfoVisServer, next to reachgate.
- Auto Place: toggled OFF (settings row y=560 after scroll; text read "Off"). PASS.
- Placement, one real click with Auto Place OFF: "Place Egg" flow: pets verb granted 3 pending eggs; in the pen the ghost ("Tap inside your pen to move your egg") was aimed over the pen grass; one real click (moveTo + mouseButtonClick) placed it: "Your egg is growing! Ready in 2s", Eggs 3 -> 2, Pets 1/7. PASS (screenshot Place_real_4_after_click). Note: a click with no moveTo first did not register (harness requirement, not game).
- Final summary of this seat: Upgrades PASS; camera 90/180 during escape PASS; index switching PASS; wheel spin PASS (free spin then 23:59 cooldown); Auto Place toggle PASS; chest PASS (window opens); placement PASS; leaderboards render only; zone 9 NOT reached; steering UNVERIFIED; label hide rule UNVERIFIED/PARTIAL.
- Stopped Play, saved Studio, UfoFreshTest TRUE. Releasing lock; writing "verify" into studio.next.

## Turn 20 - zone 9 with reachzone (PLAYTEST2, after install)
- Install: Install.luau run in Edit (pasted, HttpEnabled off after). 66 entries, ok=true. VERIFIED. Repo commit 23f11c7 (reachzone verb) is in UfoVisServer.luau.
- Fresh Play; server: event:off, tutdone, thrust:33000000, money 1e9, zone:ZorbMoon, reachzone:ZorbMoon ("reached ZorbMoon at 10750"). UfoFreshTest TRUE. VERIFIED (returned text).
- Launch 1 (tp:pad, board, escape:60): the run flew to TUMBLE JUNGLE, not Zorb Moon. Guardian seen: Workspace.Guardian_Tigerfly_Mesh (the Jungle guardian). It returned home ("You make $50M Offline A Day!"). VERIFIED (screenshots Zorb_flight_a/b, Zorb_after_run1). So the default landing (no picker choice) was NOT the furthest zone I expected.
- The zone picker (top zone bar) shows in flight; no harness verb sets the landing choice, so I could not pick ZORB MOON. Zorblax NOT seen; Zorb Moon zone NOT photographed. UNVERIFIED.
- Likely cause (UNVERIFIED): the Board default (choice nil -> R.landingChoice returns nil) uses the server's furthest-range rule, which did not pick ZorbMoon despite BestDist 10750. Needs a read of the landing range function (UfoRun landing choice / UfoMath.zoneChoices) to confirm. Or add a verb that sets the landing choice.
- Stopped Play. Studio saved. UfoFreshTest TRUE. Releasing lock; writing "verify" into studio.next.

## Turn 21 - zone 9 Zorb Moon reached (PLAYTEST2)
- Server: event:off, tutdone, thrust:100000000, money 1e9, zone:ZorbMoon, reachzone:ZorbMoon, band PERFECT via UfoTest:Invoke("band","PERFECT") ("next timing = PERFECT"). VERIFIED (returned text).
- Launch (tp:pad, board, escape:60): RunState Escaping; the zone bar highlights ZORB MOON. VERIFIED (screenshot Zorb_run2_a).
- Zorblax: Workspace.Guardian_Alien_Mesh at z -12020 (the zone 9 guardian mesh). The big green alien in the screenshot is the guardian at close range. Screenshot taken. VERIFIED (name + screenshot).
- Landing distance method (read, UfoMath.landing): landing = snapped site <= maxRange(thrust) x band mult, so Thrust 100M + PERFECT reaches zone 9 (earlier 33M band-limited run landed in Tumble Jungle).
- Stopped Play, saved Studio, UfoFreshTest TRUE. Releasing lock; writing "verify" into studio.next.
