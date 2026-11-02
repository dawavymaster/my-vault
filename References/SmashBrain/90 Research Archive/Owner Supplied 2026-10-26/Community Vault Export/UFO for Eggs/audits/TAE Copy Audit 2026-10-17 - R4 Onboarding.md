> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
area: first 5 minutes (round 4)
updated: 2026-10-17
tags: [ufo-for-eggs, audit, onboarding, first-5-minutes, throw-an-egg]
---
# TAE Copy Audit 2026-10-17 - R4 Onboarding / first 5 minutes (READ-ONLY)
Owner: "I would leave this game in 5 seconds"; fix onboarding. Auditor: comparison, no edits, no Studio.
Read: `TAE Copy Audit 2026-10-17 - Onboarding.md` (R1, its 9 fixes are in code now), `Onboarding Timing 2026-10-17.md`, frames TAEUI_02/06, PROG_01/02/03/29, TAEVIS_32/33/34, SAEV_01/11, ours V12_HUD_start / training / speed_circle_window / meter / launch_luck / place, code UfoClient.luau (tutorial 127-427), UfoPlotServer.luau (P.spawnNear 451-480), UfoRunServer.luau (firstEgg 425-473), UfoEscape.luau 190-199, UfoRun.luau 316-392, UfoHud.luau, UfoStands.luau, UfoTrain.luau 190-260, UfoConfig.luau.
Labels: VERIFIED = seen in a frame / code line; EST = worked out from code numbers (22 st/s walk C.WORLD.WALK_SPEED, FLIGHT.BASE 90 st/s, config timers); UNKNOWN = needs a stopwatch in Studio.

## What R1 already fixed (do not redo)
Launch is step 1 (UfoClient.luau:211), step text shows from frame 1 (tut == nil branch :396-401), spawn <= 8 studs behind the own pad with the UFO parked (UfoPlotServer.luau:455-480), first run ends at the pen door (UfoRunServer.luau:425,469), first egg hatch 3 s, first Thrust price $15 (UfoConfig.luau:675), tutorial egg 10 s, "Train! N / 20" last. On paper we beat TAE's clock. **What is left is not time, it is clarity, noise and a handful of dead spots** - and every one below is something a 9-year-old actually hits.

## Timeline - OUR first 5 minutes (fresh profile, Plot 1, EST; t = s after the character appears)
Distances: pad z 8; pen row z 96 (PLOT_ROW_Z), door about z 60; lanes x +-11..55, plots x +-45/135/225 -> pad<->pen door = 60 studs (plot 3/4) to 180 studs (plot 1/6) = **3-8 s each way**. Hub stalls Speed/Thrust at x -66/-88, z 31 (UfoWorldBuilder.luau H.STALLS).
| t (s) | kid sees | line / hint (size at 1080p -> small phone HUD 0.5) | kid does | feel | mark |
|---|---|---|---|---|---|
| -3..0 | Roblox load, character dropped at spawn then moved to pad one tick later (UfoPlotServer.luau:488-489) | none | waits | possible 1-frame jump | ok |
| 0-1 | own saucer 8 studs ahead, red bobbing arrow over it, yellow bobbing ▼ over the LAUNCH button, left grid hidden | "Launch your UFO!" bottom-centre, 46 -> 23 px (UfoClient.luau:313-314) | reads | clear (V12_HUD_start) | ok |
| 0-1 | ALSO on screen: yellow event banner ("Ruby Night! 2:14" / "Gold Rush In: 10:55"), X2 CASH offer top-right, event chip bottom-right, pet tile "0/", stats "Speed: 0  Thrust: 0  Money: $0  Money Boost +0%" | - | ignores or taps offer | 6 competing things before the one that matters | **NOISE** |
| 0-1 | if the join lands in an event slot (6 of every 20 min = 30 %): whole map recolours red/gold over 1.5 s (UfoHud.luau:1122-1183) | - | - | looks broken / scary | **NOISE** |
| 1-3 | reads, thumbs to LAUNCH | - | taps LAUNCH | - | ok |
| 3-4.2 | boarding (C.RUN.BOARDING 1.2) | line hidden | - | tiny dead time | ok |
| 4-6.5 | vertical meter right side, ASSIST 2.4 s period | "Tap on the green!" 46 px + second line "Press anywhere to set your launch power!" 26 -> 13 px + "Click to Launch!" under the meter (UfoRun.luau:344,388) | taps | 3 hints for 1 action; meter has no label, fill is yellow-green-red | **CONFUSING / SMALL TEXT** |
| 6.5-9.7 | launch flight 3.2 s, zone strip, "237 m" | no line (Run steps 3/4 hidden until Extracting) | watches | pretty | ok (3 s silent) |
| 9.7-16.4 | extraction: egg reveal + size count-up, guardian shot (COUNT_AT 0.8 first run, HOLD 0.4, SHOT 3.0) = 6.7 s | "Grabbing an egg..." | NOTHING to do | passive; the egg rarity is the first "I want that" | **SLOW-ish** |
| 16.4-19.5 | escape ~190 studs at 90 st/s, guardian Zorblax chases | "RUN!" 46 px + pill "Hold W to fly home - A / D to steer" 26 -> 13 px (UfoEscape.luau:194) | must HOLD W/GO; if nothing is held, ship stands still | **a 9-year-old reads "RUN!" and has no controller idea on touch**; only Grace 2.5 s + autopilot blend for 3 escapes (C.FLIGHT.AUTOPILOT_ESCAPES) save them | **CONFUSING (touch)** |
| 19.5-20.5 | delivering hold 1 s, teleport to pen door | - | - | ok | ok |
| 20.5-23 | "Place Egg" gold button + chevron ▼ (V12_place), two huge navy trainer boards fill both screen edges (UfoConfig.luau:705 sign 8x5 studs at 9 up, seen from 7 studs) | "Place your egg!" | taps PLACE EGG | clear; boards are visual noise | ok / NOISE |
| 23-26 | egg grows 3 s (C.HATCH.FIRST) | "Hatch your egg!" arrows to slot | holds prompt 0.4 s | Wobblechick + confetti, "$0.8/s" | ok (dead 3 s) |
| 26-45 | idle cash | "Earn cash: $4 / $15" + chevrons to the PARKED UFO 60-180 studs away | stands, walks, or explores; nothing says "launch again" | **what does the saucer have to do with cash?** 19 s at $0.8/s | **CONFUSING / SLOW** |
| 45-52 | if they obey: walk back to pad (3-8 s), launch #2 (~20 s) - cash passes $15 mid-run | line hidden in run (step is a lobby step) | - | the 2nd egg comes home to the PAD (not pen) while the line already says "Upgrade your Thrust!" | **SILENT / CONFLICT** |
| 52-60 | "Upgrade your Thrust!" + chevrons to the hub THRUST stall circle (60-200 studs, 3-9 s) | line 46 px | walks | long walk away from home | **SLOW** |
| 60-65 | steps into circle, window opens (UfoStands 10 Hz) - **objective line + arrow vanish** (UfoClient.luau:394), 13-card horizontal scroller, next card has a green $15 | none | hunts for the button | TAE keeps "Nice! Now close the shop." and boxes the button (TAEVIS_34) | **CONFUSING (WALL)** |
| 65-75 | "Train! 0 / 20 Thrust", chevrons to the belt back in the pen (3-9 s walk), stand 5 s (+2 per 0.5 s) | line | walks, stands | counter ticks fast | ok / SLOW walk |
| 75-77 | TUTORIAL COMPLETE modal 620x440 with CLAIM!, free Uncommon egg | modal | taps CLAIM | pays off, but modal blocks the view and training is still running | ok |
| 77-95 | left grid + wheel + offers appear all at once (Shop, Index "!", Rebirth, CLAIM!, UFOs), line "Place your egg!" -> 10 s hatch | line | places, hatches | 6 new buttons in 1 frame, no order | **OVERLOAD** |
| 95-300 | nextGoal: "Upgrade your Pen! / Flight Speed!" save-up lines, "Next zone at N Thrust" once >= 50 % (UfoClient.luau:299), Daily auto-opens (UfoHud.luau:1283), Playtime, Index claims | single line + sub line | - | goals exist but nobody says "launch again" after the tutorial; the saucer is just a tile | **NO LOOP HINT** |
Milestones (EST): first launch tap ~3 s, egg in hand ~16 s, escape done ~20 s, placed ~22 s, hatched ~26 s, first buy ~60 s (if they go straight), tutorial done ~77 s. Bottom-up EST of the earlier doc: done 71-93 s. A real kid is slower at every reading/walking gap (UNKNOWN: stopwatch it).

## Timeline - Throw an Egg for the same moments (frames + R1 sources)
| t (s) | TAE sees | TAE line | TAE does | source |
|---|---|---|---|---|
| 0 | own pen, white chevrons on the floor, left grid / wheel / offer HIDDEN, only Speed/Power/Money + egg/paw + hotbar | "Go to the throw zone!" white heavy ~5 % screen height, no box, above the hotbar | walks 10-12 s along chevrons | TAEUI_02 VERIFIED |
| 12-25 | Throw button, 5-segment meter, chase cam, landing "<Rarity> Egg" 1.8x..10x | "Press the Throw button!" -> "Tap to Throw!" -> "Watch your egg fly!" (3 lines, one per action) | taps, steers | R1 TAEUI_15-19 |
| 25-34 | run home with egg overhead | "Escape the Tsunami!" | runs (W / stick) | R1 |
| 34-45 | sand = safe; hotbar egg | "Equip your egg and click your plot to place it!" | places, hatches | R1 |
| 50-75 | cash | "Earn cash: $6 / $15" | throws again | R1 |
| 75-86 | Weights stall: red ▼ over the stall + yellow ring (TAEVIS_33), white chevron trail through pens (TAEVIS_32), black-pill line "Walk to the Weights shop and buy your first weight!" ~3 % height | menu: "Nice! Now close the shop." with white box round the UNEQUIP slot + lime-glow button (TAEVIS_34) | buys, closes | VERIFIED |
| 86 | TUTORIAL COMPLETE!!! big white text over the player, "+2" power pop, star sparkles, **no modal in the frame** (TAEUI_06) | - | keeps moving | VERIFIED; reward claim text is from MBT 1:52 |
SAE comparison (SAEV_01/11, PROG_01/02): objective top-centre ("Steal an Egg!", "Upgrade your Pen!"), a chain of **big red 3D arrows** on the floor, one price sign "Unlock $1K", countdown "in 33s" - one objective at a time, the HUD shows only Speed/Money. Same rule as TAE: nothing but the next step.

## Every confusion / boredom point a kid hits (ordered by time)
1. 0-1 s: six things fight "Launch your UFO!" (event banner, X2 CASH offer, event chip, pet tile "0/", Money Boost, 0-value stats). TAE hides all of it until the tutorial ends.
2. A 30 % chance the map recolours and a banner shouts within the first 10 s.
3. The meter has three instructions (line, tip, "Click to Launch!") and none says which colour; tip text is 13 px on a 480-wide phone.
4. Extraction (6.7 s) and flight (3.2 s) are 10 s of "nothing to do" - TAE has the same shape but the kid at least steers during the flight.
5. "RUN!" has no HOW; on touch the pill is 13 px and fades the moment the stick moves.
6. Step 7 "Earn cash!" - no verb. The arrow points at a saucer; nobody says "launch again".
7. The 2nd egg (from obeying 6) arrives while the line already says "Upgrade your Thrust!" - Place Egg button vs line disagree.
8. Walk 1: pen -> hub Thrust stall (3-9 s). The buy button exists 7 studs from the treadmill already (trainer sign, UfoTrain.luau:190-260) - the tutorial walks past it.
9. The Thrust window hides the objective + arrow; nothing says which card/button.
10. Walk 2: stall -> belt (3-9 s). Then standing on the belt with nothing to look at but a counter.
11. TUTORIAL COMPLETE is a blocking modal while still training; TAE shows a pop and carries on.
12. 6 new buttons + 2 offers appear in one frame at tutorial end.
13. After the tutorial no line says "launch again for more eggs" - the fantasy loop is never named; nextGoal only talks about upgrades.
14. Stat words "Speed: 0 / Thrust: 0" mean nothing at 0; TAE shows the same (Speed 24 / Power 0) but also hides everything else.
15. Pet tile shows "0/" (cut-off count) in V12_HUD_start / meter / launch_luck.
16. Huge trainer boards ("Level 2 > Level 3 +2 > +5 per step $2K") eat the screen edge at the pen door and training spot and collide with the top banners (V12_training: "Gold Rush In" banner sits on the "You make ... Day!" line).

## Ranked fix table
Severity: S1 = would make a kid quit, S2 = real confusion / time loss, S3 = polish. Confidence: H = code + frame seen, M = code seen, effect inferred, L = needs Studio check.
| # | moment | TAE does | we do (file:line) | fix | severity | confidence |
|---|---|---|---|---|---|---|
| 1 | 0-5 s HUD clutter | hides left grid, wheel and offer until TUTORIAL COMPLETE (TAEUI_02) | X2 CASH offer "always" (UfoConfig.luau:1297, UfoHud.luau:264-364), event banner + chip (UfoHud.luau:1018-1028, 1197-1201), offline banner (UfoHud.luau:535-542), stats and boost row | gate `H.offer`, event banner/chip, "You make..." banner and the "Money Boost" row on `tutDone()` (UfoHud.luau:34-35, 957 pattern); keep only Speed/Thrust/Money + egg/paw tiles | S1 | H |
| 2 | 0-10 s event takeover | n/a in tutorial | schedule is UTC slots, 6 of 20 min live (UfoEventServer.luau:3-9) -> 30 % of fresh joins get the red/gold map sweep + big word (UfoHud.luau:1122-1183, 1234) | no tint, no big word, no banner, no chip until `Tut >= TutSteps`; event may still be live server-side | S1 | M |
| 3 | Thrust window | keeps the tutorial line and boxes the button ("Nice! Now close the shop.", TAEVIS_34) | `if U.openName ~= nil then return nil end` kills the line + arrow (UfoClient.luau:394) | while ThrustUpgrades / SpeedUpgrades is open on step 8 keep the line "Tap the green $15!" above the window and put a bobbing ▼ on the next-card button; scroll the scroller so the next card is centred (UfoStands.luau:236-251) | S1 | H |
| 4 | Step 8 walk | stall is 1 trail away, red ▼ + yellow ring (TAEVIS_32/33) | chevrons to the hub circle 60-200 studs from the pen (UfoClient.luau:225, `upgradePart` :176-185, UfoWorldBuilder.luau H.STALLS x -66/-88) | point step 8 at the in-pen trainer sign (`plotPart("ThrustStation")`, sign buy button UfoTrain.luau:197-235) so buy + train happen in one place; keep the hub stall for later buys; saves 2 walks = 6-16 s | S1 | M |
| 5 | Step 7 "Earn cash!" | "Earn cash: $6 / $15" and the kid just throws again (R1) | text has no verb, arrow to the parked saucer 60-180 studs away (UfoClient.luau:223-224) | text "Launch again! $4 / $15" with arrow on the LAUNCH button; OR better: first hatch pays $15 instantly (+ pop "+$15!") and step 7 disappears (TUNING 7.9c / C.INDEX or a one-shot grant in UfoPlotServer first hatch) -> done ~35 s | S1 | H |
| 6 | RUN! (first escape) | "Escape the Tsunami!" with W/stick known from every Roblox game | "RUN!" + 26 px pill that fades at the first input (UfoEscape.luau:190-199); escape needs a held key, no drift (UfoEscape.luau:9) | first escape only: line "Hold the big GO button!" (touch) / "Hold W!" (PC) at 46 px in the tutorial line; pulse the GO button; keep the pill 5 s minimum; consider auto-fly for the first escape (C.FLIGHT.AUTOPILOT_ESCAPES is already 3 - make it 100 % for escape #1) | S1 | M |
| 7 | Tutorial text size | ~5 % screen height white heavy (TAEUI_02), 3 % in sub-steps | bigL max 46 x hudK (UfoClient.luau:313-314, :318-324): 23 px at HUD 0.5; meter tip 26k -> 13 px (UfoRun.luau:388-390); escape pill 26k -> 13 px (UfoEscape.luau:194-197) | floor tutorial text at 30 px and meter / escape hints at 22 px regardless of hudK (`math.max(30, 46 * hudK)`) - the objective is the one thing allowed to ignore the phone shrink | S1 | H |
| 8 | Step 7 -> 8 conflict | one line, never two truths | 2nd egg pending while the line says "Upgrade your Thrust!" (steps 7/8 ignore Pending; nextGoal handles it :261) | in `tutStep` return "Place your egg!" whenever `count(U.S.Pending) > 0` and the step is >= 7 (do not advance the step) | S2 | H |
| 9 | Meter hints | 1 line per action: "Press the Throw button!" / "Tap to Throw!" (R1) | 3 hints (line + "Press anywhere..." + "Click to Launch!") (UfoRun.luau:344, 388) | in the first 3 launches show only "Tap on the green!"; hide the tip and keep "Tap!" under the bar; tint the target band green so the word matches the colour | S2 | H |
| 10 | Meter unknown colour | segmented bar with green top (TAEUI_16) | fill is yellow-green-red with a thin gold frame, no label (UfoRun.luau:316-373, V12_meter) | first launches: make the PERFECT band solid bright green with a pulse and a small "TAP HERE" ▶ pointer | S2 | M |
| 11 | Silent 3 s flight | steering + counter | no text 6.5-9.7 s (steps 3/4 hidden) (UfoClient.luau:213-216) | add a Run line "Whoosh! Hunting an egg..." during Launching (3.2 s) so the line never goes blank in a run | S3 | M |
| 12 | Extraction dead time | count-up ~3 s then runs | 6.7 s first run (UfoConfig.luau:1061 FIRST, SHOT 3.0 :1068) | first run only: SHOT 3.0 -> 1.5 and HOLD 0.4 -> 0.2 (keeps the guardian teaser), saves ~1.7 s; or let them tap to skip the count-up | S3 | M |
| 13 | TUTORIAL COMPLETE | world pop + sparkles, no modal (TAEUI_06) | blocking 620x440 modal with CLAIM! while training runs (UfoClient.luau:358-382) | big white world text + confetti (already `doneUntil`) and put the free egg straight in the hotbar / Pending with a toast; keep the card as a 2-line banner without a window | S2 | M |
| 14 | HUD flood at tutorial end | left grid appears at TUTORIAL COMPLETE (R1) | 5 tiles + wheel + offers in one frame (UfoHud.luau:450, 957-966) | reveal in two beats: Index + Shop at tutorial end, Rebirth / UFOs / Claim at the first Index claim / first 2 min; offers after 3 min | S2 | M |
| 15 | After tutorial loop | "throw again farther" implicit | nextGoal never names the loop (UfoClient.luau:250-288) | when nothing is affordable and no egg is waiting say "Launch for another egg!" before upgrade save-up lines; arrow on LAUNCH | S2 | H |
| 16 | Trainer boards occlude | pens have small price signs (PROG_03) | 8x5-stud boards 9 up, visible from 90 studs (UfoConfig.luau:705) fill both edges at the door (V12_place) and cover banners (V12_training) | MaxDistance 90 -> 40 and Size 8x5 -> 6x4 until tutorial done; fade the board when the camera is within 10 studs | S2 | M |
| 17 | Banner collision | one top line at a time | event banner over the offline banner (V12_training: "Gold Rush In" on "You make ... Day!") (UfoHud.luau:535-542, 1197-1201) | one top-banner slot: event wins, offline hides while an event line shows | S3 | H |
| 18 | Pet tile "0/" | "0/4" style badge fits | text cut to "0/" at 0 pets (V12_HUD_start, meter, launch_luck) (UfoHud.luau:196 badge rule) | give the badge a min width for 3 chars or hide it at 0 | S3 | M |
| 19 | Stats at 0 | Speed 24 / Power 0 (starts non-zero) | "Speed: 0 / Thrust: 0 / Money Boost +0%" (UfoHud.luau:938-947) | hide "Money Boost" row until non-zero; start Speed shown as a real number or hide the Speed row until the first Speed buy | S3 | M |
| 20 | Place to hatch dead time | egg grows in seconds, hatches on click (R1) | 3 s grow (C.HATCH.FIRST) + hold 0.4 s + reveal | keep; add a "3-2-1" ring on the egg and a line "Hatching..." (the line is blank between steps 5 and 6 only if Growing > 0 ... verify) | S3 | L |
| 21 | Second walk to belt | Power trains while holding weight anywhere (R1 row 9) | belt walk + stand 5 s (UfoClient.luau:226-227) | with fix 4 the belt is 4 studs from the buy sign; also let step 9 complete if the kid just trains at the hub circle ("Train! N / 20" counts any Thrust gain) | S2 | M |
| 22 | Index claim silence | Index $ claim chips pulse (R1) | $50 Index claim has no pointer; left grid hidden until done | after tutorial add "Claim your Index cash!" as the first nextGoal once (arrow on Index tile) | S3 | M |
| 23 | Free reward timing | Playtime CLAIM at 0:30 (R1) | Playtime unlock gated by tutDone; Daily auto-opens at tutorial end (UfoHud.luau:1283) while the free egg also needs placing | delay the Daily auto-open 20 s after tutorial end or until the free egg is placed | S3 | M |
| 24 | Pad walk after run 2 | n/a (TAE returns to the sand) | 2nd+ egg lands on the PAD (R.toPad, UfoRunServer.luau:469) 60-180 studs from the nest | until the pen has 2 animals, also finish run 2 and 3 at the pen door (`firstEgg` -> `Escapes < 3`) | S2 | M |
| 25 | Respawn dead time | n/a | respawn lands at pad (good, UfoPlotServer.luau:482-492) | keep; make sure it never fires mid-tutorial step 5-6 (kid dies -> egg state) - UNKNOWN, test | S3 | L |
| 26 | Showcase / "I want that" | statue Qilin 200 %/s, King Shark plinth, neighbours' pets in the first frame (TAEVIS_31/33) | only the saucer + leaderboards in the first frame (V12_HUD_start); showcase at x 250 (UfoWorldBuilder.luau:1732 comment) | rotate the camera 10 deg on spawn or place a showcase plinth within 60 studs of the pad (R1 row 8 still SPEC) | S2 | M |
| 27 | Funnel truth | n/a | F.ONB names (UfoServer.luau:273) must match the real order including the new conflict fixes | after fixes 4/5/8 update F.ONB (`FirstCash` may vanish) and the selfcheck (UfoClient.luau:230-239) | S3 | H |
| 28 | Reading time | one verb per line, <= 4 words | "Hold W to fly home - A / D to steer" (8 words), "Press anywhere to set your launch power!" (7 words) | trim every tutorial/hint to <= 4 words ("Hold W!", "Tap the green!", "Place egg!") | S2 | H |
| 29 | Idle detector | none | no nudge when the kid stands still on a lobby step | 6 s idle on a step -> arrow pulses + line "This way!" with a bigger chevron; 15 s -> auto-teleport to target after a "Skip walk?" tap | S2 | L |
| 30 | First-frame camera | TAE spawn view faces the chevrons | spawn CFrame faces the pad (UfoPlotServer.luau:456-460) but the camera follows Roblox default (behind the character), UFO centred - fine | verify at Plot 1 and 6 that the saucer is not hidden by the red wall (V12_HUD_start shows it clear) | S3 | L |

## Top 10 (ship order)
1. Hide offers, events, banners, boost row until TUTORIAL COMPLETE (rows 1, 2, 17, 19).
2. Tutorial text floor 30 px, hints 22 px on phones; <= 4 words each (rows 7, 28).
3. Keep the objective + a button pointer while the Thrust window is open (row 3).
4. Send step 8 to the in-pen trainer sign: kills two 3-9 s walks and the hub detour (rows 4, 21).
5. Step 7: verb + target ("Launch again!"), or pay $15 on first hatch and delete the step (row 5).
6. First escape: say HOW ("Hold GO!"), keep the hint 5 s, full autopilot for escape #1 (row 6).
7. One truth per moment: Pending egg beats upgrade line; 2nd/3rd egg ends at the pen door (rows 8, 24).
8. Meter: one hint, solid green band (rows 9, 10).
9. TUTORIAL COMPLETE as a world pop, not a modal; reveal the left grid in two beats (rows 13, 14).
10. After the tutorial keep naming the loop: "Launch for another egg!" and an Index-claim nudge (rows 15, 22).

## Unknown / needs a stopwatch (Studio, fresh profile, Plot 1 and Plot 6)
- Real walk times pen<->pad<->stall<->belt (the 3-8 s figure is EST).
- Whether the Thrust window's next card is on screen without scrolling (UfoStands scroller start offset).
- Whether the first escape is survivable with zero input (Grace 2.5 s + autopilot blend only).
- Trainer board size at the pen door on a 480x320 phone (V12_place was a 1578x642 capture).
