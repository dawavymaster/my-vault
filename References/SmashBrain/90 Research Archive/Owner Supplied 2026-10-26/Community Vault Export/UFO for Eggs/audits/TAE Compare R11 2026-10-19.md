> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
seat: COMPARER (R11)
updated: 2026-10-19
tags: [ufo-for-eggs, audit, tae-compare, animations, juice, perf, first-5-minutes]
---
# TAE Compare R11 2026-10-19 (UFO for Eggs vs Throw an Egg)

Read-only seat. No Studio, no code edits. Head `09377d0`. Baseline = `TAE Compare R10 2026-10-18.md` (a7d7637). Scope = the ~60 commits since R10: leg +40 % (a88c863), Motor6D rig glue (ac23bc9, 23305bd), landing touchdown + hatch pop + SKIP (7aa0267), bevel LOD and shadow trim (eb39e46, de7aa21), event tokens (d17f910), offers order (8a9082a), trainers removed (8d9ae2e), shop finish and menus without studs (2c362c3, e6d6283, 9aa7dd5), pen look fix and guardian catch rewrite (09377d0), invisible-pen hardening (e244e0d), walker freeze fix (32e62ef).

Tags: **VERIFIED** = read in a file or viewed in a shot today. **ASSUMED** = from a commit message or doc. **UNVERIFIED** = needs Studio.

Evidence viewed today: `V44_legs_sheet.jpg`, `V48_hatch_frames\V48_hatch_contact.jpg`, `V48_landing_frames\f004_384.jpg`, `V52_pen_near.jpg`, `V48_landing_contact.jpg`, TAE `first loop 1fps 0-36s (creptiez)`. Read: Performance 2026-10-18 (sessions 1-4), System Test A R2 (6 sessions), Pen Look Fix, Animal Animation tail, Juice Spec, Juice Sound R1, Throw-an-Egg-Chase-Moments, Onboarding Timing, DECISIONS tail, STATUS tail. Code: UfoRun 870 / 921-940 / 1302 / 1526, UfoHatch 271 / 305 / 420-451, UfoConfig 779 / 1017-1024 / 1174-1210, UfoPetWalk 460 / 520 / 580, UfoWorldBuilder 2503 / 2635, UfoHud 361-388.

Owner rulings respected (DECISIONS): no trainers (stand buys only), default Roblox leaderboard, menus and window bodies without studs, keep AnimalStud, keep Thrust name, decorations outside the map, no lamp posts or corner poles, instant catch, owner decides publish. No row below proposes anything those rulings forbid.

## 1. Area scores (R10 -> R11, one line each)

| Area | R10 | R11 | What changed |
|---|---|---|---|
| First 5 minutes | 6 | 7 | Studio walked launch, escape, ghost place, normal hatch, pen income on a fresh profile (System Test A R2 s3-s4); RUN! step shows "Fly to the gate: N m" (a1ad6bf); trainers gone so the Train step is dropped. Still: ~10 s extraction hold seen, steps 7-9 only via harness |
| Core loop | 7 | 7 | Same loop, now also rebirth and SKIP hatch run in Studio (s6); guardian chase outcome still never seen (guardian rewritten 09377d0, untested) |
| Animals (look) | 5 | 5 | Pen scale x0.72, Secret cap 17, grass and owl glow calmed (ASSUMED, no pen shot); texture decision closed (keep AnimalStud) |
| Animations | 4 | 5 | V44 shows quad and mammoth legs readable after +40 % legs; hoof frame lines still flicker (V44 calf). A freeze bug (separateWalker iterated Models, froze every walker in a 2+ animal pen) was found and fixed (32e62ef) but never seen fixed in Studio; mammoth Nozzle cube still open |
| Map | 5 | 5 | Corner posts and trainer stations gone (V54), grass 9DCB52, void net at Y -60; hub density and part count (13,879, under budget) unchanged |
| HUD | 7 | 6 | Shots V48 f004 and V52 show the X2 HATCH chip over the Thrust and Eggs tiles and PRO PACK over the plot name tag at ~1600x680; phone sizes still not shot |
| Menus | 6 | 7 | Shop one scroll with TAE sections, no studs on bodies (V53 four shots VERIFIED), FREE gift tag; device shots (390x844, iPad) still not taken |
| Monetization | 6 | 7 | 7 passes + 38 products + Cash Mega live, offer order X2 Cash / Starter / Pro-after-rebirth, contextual SkipHatch / SkipPen / +2 Active buys; Cash Pack buy VERIFIED with green line. Skip prompts not exercised |
| Retention | 5 | 6 | Event tokens buy a bonus Mystery egg (d17f910), daily wheel countdown, Buy5 quest; Friend Boost and any community goal still missing |
| Events | 5 | 6 | Ground tint raised to 55-65 % then Ruby cut to 33 % (V49_7), tokens give events a purpose; meteors still not seen in a frame |
| Juice and sound | 4 | 6 | Hatch ladder by rank (cracks, FOV, big text, flash, light burst, pop-out, SKIP) and landing touchdown (puff, ring, shake, thud) are in code; V48 hatch contact shows the Golden reveal. No frame of the landing exists, and no sound was heard by anyone |
| Performance | 4 | 5 | World 14,289 -> 13,879 parts (under 14,000), shadow casters 5,711 -> 3,448, bevel frames unparented past 80 studs, far band 6 Hz, CULL 200, ReducedMotion read at 1 Hz. Only measurement: 4.1 ms avg on one plot with 3 animals. 5 x 14 and low preset still unmeasured |
| Security | 7 | 7 | Fuzz 1,196 calls 0 escapes, save-full on/off, migration fixture, receipts 200 (System Test C). Live admin and BindToClose still unrun |

Average of 13: 6.1 / 10 (R10 5.6). Lowest now: animals 5, animations 5, map 5, performance 5.

## 2. The 12 highest-impact remaining gaps vs Throw an Egg (ranked)

Columns: TAE does | we do | fix | file:line | fits our game? | confidence.

| # | TAE does | We do | Fix | file:line | Fits? | Conf. |
|---|---|---|---|---|---|---|
| 1 | Pen animals walk and read as alive from the moment you place them (FB_56, creptiez pen frames). | The walker froze in every 2+ animal pen after the pen-look WIP (loop keyed by Models, 32e62ef fixed it). Only a 4-animal shot from the pad exists, not a walk check. Calf hoof frame lines also flicker in V44. | One Studio pass: `grant` 6 animals, 3 pen shots 1 s apart, assert positions changed with `pencheck`; add the shot to V-set. Then re-shoot V44 calf at play distance. | UfoPetWalk.luau:460 (separateWalker), :489, :639 (stepFail) | Yes | high |
| 2 | Landing is the biggest beat: white light column, rarity shockwave over the screen, count-up 2-4.75 s, then hold (Chase-Moments, GX 1038-1046). | Beat is coded (touchdown puff, ring, shake, Land thud, column at COUNT_AT, count-up). No frame of it was ever captured: `V48_landing_frames` hold pen scenes (f004 = pen, not landing). R10 asked for 0 / 0.25 / 1.6 / 3.0 s frames; still open. | Harness run to a Zone 2 landing with 60 fps capture at those four times; compare with TAECHASE_03-09 and tune C.FX / C.EMERGE numbers from the result. | UfoRun.luau:870 (touchdown), :1302 (reveal), UfoConfig.luau:1022, :1179-1187 | Yes | high |
| 3 | First run: land at ~21 s, count-up, chaser cut, control back by ~29 s (creptiez first loop frames); egg home by ~36 s. | Plan for a x1.0 first egg = 0.8 + 2.1 + 0.4 + 3.0 = 6.3 s, but System Test A R2 s2 saw "Grabbing an egg" held ~10 s at 250 m. Cause of the extra ~4 s not traced. | Time Extracting start to escape start with a stopwatch log (`Fx` timestamps); if beam + scan + lid run before COUNT_AT, move them inside it; target <= 7 s on the first run. | UfoConfig.luau:1182 (FIRST), :1203-1213 (extractPlan), UfoRun.luau:1346-1392 | Yes | med |
| 4 | Caught = chaser cut 3 s, control returns, 0.75 s later "You are too slow!" at the pen, no slow-mo (GX Cycle C 1579-1583). | Catch was rewritten (no teleport, hold ring, instant catch, snapshot buffer, 09377d0) and has never run in Studio; the one chase run (System Test A R2 s5) did not catch the player. Caught pop holds 1.2 s at 1.6x scale, then a camera hold for shards. | Studio: `escape:0` with a guardian, record the caught run, and trim CAUGHT_POP_HOLD toward 0.8 s if it reads slower than TAE. Also run `snap_tests` against a live Snap. | UfoGuardianServer.luau:3, UfoEscape.luau:338-339, UfoRun.luau:1526-1558, UfoConfig.luau:1022 | Yes (instant catch is an owner ruling) | high (untested), low (hold length) |
| 5 | Plenty of animals on screen at 60 fps on phones (TAE hub, 14-animal pens, 5 plots). | One measurement: 4.1 ms avg, 1 plot, 3 animals (Performance s4). The harness fills one plot only, so 5 x 14 and the low graphics preset are unmeasured. Estimate from R10 (25-35 FPS on low-end) is still the only low-end number. | Add `vis fillall` (14 animals in each plot) to the harness, run in Play with the low preset (Studio graphics 1-3) and MicroProfiler; write the numbers into Performance 2026-10-18 section 9. | UfoPetWalk.luau:520 / :580 (one Heartbeat), UfoVisServer.luau (new verb), UfoConfig.luau:1142-1152 | Yes | high |
| 6 | Hatch is a camera-centred reveal with the animal pop and rarity colour; ours reads small from the plot (V48 hatch frames: reveal is a text strip + tags over the pen, animal not large on screen). | Ladder exists in code: crack stages, FOV zoom, big text, light ball, flash, confetti by rank, pop-out scale 1.2, SKIP. In the V48 frames the Epic Golden Puffle Puffer is the text, with no large animal visible. | Shoot an Epic and a Secret hatch at 1600x900 and 390x844; if the animal is under ~25 % of screen height, raise the reveal camera push (HK.FOV_IN) and pop peak (C.FX.HATCH_POP_PEAK). | UfoHatch.luau:271 (pop), :420-451 (reveal), :120 (HK), UfoConfig.luau:1024 | Yes | med |
| 7 | Cash feels earned: pen income labels over pets and a pop on collect (TAE pen income labels, SAE cash pop, UFOSim coin burst). | Collect plays `cashTick` and changes the money number; no coin burst or counter tween was found by grep. The billboard pop was fixed to 120x36 px (4f5a3f6) and never shot. | On COLLECT / offline claim: `U.burst("Coins")` at the sign toward the Money label + count-up tween 0.6 s; shot the pop at 3 distances. | UfoPlot.luau:837-899 (offline / COLLECT), UfoHud.luau:668 (cashTick) | Yes | med |
| 8 | Quiet, clean first screen: stat list + two right icons + one objective line (creptiez first-loop frames). | Offers wait for the tutorial (UfoHud:388), but post-tutorial shots V48 f004 and V52 show the X2 HATCH chip over the Thrust and Eggs tiles, PRO PACK over the big plot name tag, and the offline banner crossing "Common Egg x1.0". Short-screen docking exists (2b0ecc8) but was shot at ~1590x680 only. | Shoot the spawn view at 1920x1080, 1600x900, 1590x680, 390x844, 844x390 (roblox-ui-checker); shrink the plot name tag (it is giant) and keep one chip + one tile row; move the offline banner below the egg label. | UfoHud.luau:361-388 (H.offer dock), UfoPlot.luau:853 (sign obstacle) | Yes | high |
| 9 | Quad and stomp legs read at play distance; no loose edges (FB_56). | Legs readable now (V44), but the mammoth front assembly swings (64 parts 0.6-5.9 studs off rest in the pose, Nozzle cube still present, fix UNVERIFIED) and the calf shows frame lines at the hooves mid-step. | Clamp the head pivot to the head box in `A.group` / `A.attach`, re-run treadmill frame 1 and the POSE check, then one 6-hero lineup next to FB_56. | UfoAnimate.luau (A.group, A.attach), UfoModelBuilder.luau (rig glue 23305bd), local/model_connectivity.luau | Yes | med |
| 10 | Sound: music, ticks, hit stings (TAE audio itself UNKNOWN: GX footage is muted). | 114 keys wired by grep, 14 flagged `Owner = true` (music, screeches), nobody has heard them. Console shows ~40 "not authorized" ids; the three named ones are not in any .luau (grep), so they are the OwnerReference ids, but IsLoaded of our own ids was never run. | One Edit-mode `ContentProvider:PreloadAsync` over every `C.SFX` id; list any Failed; swap or silence them. Then one audible listen at launch, count-up and hatch. | UfoConfig.luau:937-1006 (C.SFX), :946, :994-1006 (Owner ids), UfoUISound.luau | Yes | high |
| 11 | Whole strip resident? TAE's map is one long lane too; no evidence they stream. | StreamingEnabled held off although the owner approved ON; the full ~10,750-stud strip (13,879 parts) loads on every client at join. Join time and memory never measured. | Measure join time and game-only memory on the low preset first; turn streaming on only if either is bad, with persistent models for plots, pad and strip as the builder notes say. | UfoWorldBuilder.luau:2503, :2635-2650 | Maybe (only if measured bad) | low |
| 12 | Events change the lane colour far to near in ~0.8 s with meteor-style props; players plan around the timer (GX 27:19). | Tint is tuned (V49_7) and tokens give a purpose, but the arch tile id and meteor streaks were never re-shot; Meteor frame has no visible meteors since R5. | Shoot Meteor and Ruby at 1600x900 and 390x844; add streak meteors every 4-8 s if still absent (R5 row 41). | UfoEventFx.luau:223-250 (emitters), UfoEventServer.luau | Yes | med |

Not ranked (already done since R10, still need a shot): Skip / +2 Active Robux prompts, VIP name tag on a second player, phone Shop and Daily.

## 3. Focus areas in one line each
- Animations: freeze regression fixed but unseen (row 1), mammoth head pivot and hoof edges (row 9).
- Juice: the code now covers launch, landing, count-up, hatch, caught. The gaps are proof (rows 2, 4, 6, 10) and a collect burst (row 7).
- Performance: budget met on parts, nothing proven under load (rows 5, 11).
- First 5 minutes: dead time at the extraction hold (row 3) and HUD clutter at the plot (row 8).

## 4. Owner calls
None are blockers. Default for row 11: leave streaming off until the measurement says otherwise.
