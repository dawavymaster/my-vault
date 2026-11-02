> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
area: onboarding + first 5 minutes
updated: 2026-10-17
tags: [ufo-for-eggs, audit, onboarding, tutorial, throw-an-egg]
---
# TAE Copy Audit 2026-10-17 - Onboarding + first 5 minutes (READ-ONLY)
Owner: "I would leave this game in 5 seconds"; the old objective "Train to fly further! / Mossy Hollow: 26 / 500 Thrust" made kids think they must stand on the trainer forever; "fix onboarding".
Sources: `references\Throw-an-Egg-UI.md` (MBT fresh account 0:26-1:52, tutorial line, left grid hidden, TUTORIAL COMPLETE), `Throw an Egg Research.md` (creptiez first loop 0:00-0:32, tutorial texts, tsunami), `MTH Ball Knowledge.md`, frames TAEUI_02/06/15-19, TAEVIS_14/31/32/44. Ours = current code (UfoClient tutorial a85af63, UfoServer F.ONB, UfoConfig numbers, UfoWorldBuilder spawn/pads). No Studio, no edits.
Labels: VERIFIED = seen in a frame/code line; EST = worked out from code numbers (not timed in Studio); UNKNOWN = not seen. Our times are EST only - a stopwatch playthrough of a fresh profile is still needed.

## The big finding
**Throw an Egg's first action is the THROW, with zero Power.** "Go to the throw zone!" at 0:00, white floor chevrons, throw at ~0:12-0:15, egg home ~0:35, placed + hatched, "Earn cash: $6 / $15", buy a weight, "Hold your weight to get stronger! 10 / 30 Power", TUTORIAL COMPLETE!!! + Mystery Egg at ~1:26 after join (MBT 1:52 - 0:26). Training is taught LAST, with a tiny target, after the kid already owns a pet.
**Ours starts on the treadmill** ("Train your Thrust!" -> ThrustStation) although a 0-Thrust launch already flies 300 studs (C.RANGE.BASE = 300, Farm sites every 200) - step 1 is pure delay and teaches the wrong fantasy. The UFO itself does not exist until you board (cloned at Board, UfoRunServer.luau:461-465; the `UFOParking` marker UfoWorldBuilder.luau:552 is never used), so at second 0-5 a kid sees an empty 1-cell pen, two treadmills and a flat navy pad - no UFO, no egg, nobody far ahead.

## Timeline - Throw an Egg (fresh account; t = seconds after join)
| t | sees | told (bottom-centre line) | does | reward / "I want that" | source |
|---|---|---|---|---|---|
| 0 | own pen in the row, neighbours' pens + pets over the fence, big display statue (Qilin "200%/s"), white chevrons on the floor | "Go to the throw zone!" | walks | neighbours' pets = first "I want that" | VERIFIED creptiez 0:00, TAEVIS_14/31 |
| 0-12 | left grid / wheel / offer HIDDEN; only stats + Egg/Paw + hotbar | same | walks ~10-12 s along chevrons | - | VERIFIED TAEUI_02 |
| 12 | sand Throw Zone, rainbow "Throw" button | "Press the Throw button!" | taps | - | VERIFIED TAEUI_15 |
| 13-15 | 5-segment meter on the right | "Tap to Throw!" | taps at green | "PERFECT!" over head | VERIFIED TAEUI_16/17 |
| 15-22 | chase cam on the egg, distance counter, zone bar, Luck x1.1->1.8 | "Watch your egg fly!" | steers A/D | numbers going up | VERIFIED TAEUI_18 |
| 22-25 | landing: "<Rarity> Egg" + size 1.8x -> 10x count-up, NEW RECORD!; 3 s cut to the tsunami | - | watches | **main "I want that": rarity + size** | VERIFIED TAEUI_19 |
| 25-34 | runs back holding the egg overhead | "Escape the Tsunami!" | runs | tension | VERIFIED |
| 34 | back on sand = safe, egg in hotbar | "Equip your egg and click your plot to place it!" | equips, clicks plot | - | VERIFIED MBT 1:00 |
| ~40-50 | egg grows (seconds), hatches, pet walks in pen, "+$/s" | - | hatch | first pet | EST from MBT |
| ~50-75 | cash ticks | "Earn cash: $6 / $15" | waits / throws again | short visible target | VERIFIED text, time EST |
| ~75-85 | Weights stall | buy weight -> "Hold your weight to get stronger! 10 / 30 Power" | holds weight (anywhere) | Power goes up | VERIFIED text MBT 0:26-1:50 |
| ~86 | big pop | "TUTORIAL COMPLETE!!!" + "HERE'S YOUR REWARD!" Mystery Egg CLAIM; left grid appears | claims | free egg | VERIFIED TAEUI_06 (MBT 1:52) |
| 1:30-5:00 | Daily, Index ($ claim chips), Playtime CLAIM 0:30 countdown, Rebirth, Weights (2:50), Wheel (3:26), Trails (4:04), Speed upgrades (4:12), throw again farther (4:29) | no line; badges "!" | explores, throws, buys | far-ahead players' big pets, Index silhouettes | VERIFIED MBT timestamps |
Milestones: first throw ~12 s, egg home ~34 s, first hatch ~45 s (EST), first buy ~75 s, tutorial done ~86 s.

## Timeline - UFO for Eggs NOW (EST from code; marks = CONFUSING / SLOW / SILENT / WALL)
| t | sees | told | does | reward | mark |
|---|---|---|---|---|---|
| 0-0.5 | inside own 1-cell pen (Plot Spawn, UfoWorldBuilder.luau:543-547), treadmills at the pen front, leaderboards at hub front | nothing (line waits for State: `tut == nil`, UfoClient.luau:328) | - | - | **SILENT** |
| 0.5-2 | no UFO anywhere, flat navy pads at z 8 | "Train your Thrust!" + white arrows to ThrustStation (UfoClient.luau:177) | walks ~29 studs | - | **CONFUSING** - treadmill is not the fantasy; 0 Thrust already flies 300 |
| 2-5 | +1 Thrust pops every 0.5 s (C.TRAINING.TICK) | same until Thrust > 0 and 3 s on the belt (l.178) | stands | number goes up -> invites "stand forever" | **SLOW / WALL** (owner's exact complaint) |
| 5-10 | pad with no UFO on it | "Launch your UFO!" + arrows to the pad, LAUNCH button only near the pad | walks 40-100 studs (EST) | - | **CONFUSING** (a navy square, nothing says "your UFO") |
| 10-12 | UFO appears, boards 1.2 s (C.RUN.BOARDING) | line hidden; meter tip "Tap to Launch!" | - | - | ok |
| 12-15 | ASSIST meter, period 2.4 s, wide bands (C.TIMING.ASSIST) | meter tip | taps | rating pop | ok |
| 15-18 | launch 3.2 s (DURATION_MIN), zone bar | - | watches | FIRST LAUNCH! pop (UfoRun.luau:587) | ok |
| 18-21 | underground extraction 3 s (C.RUN.EXTRACT), egg reveal + size count-up | "Grab the egg!" (l.181) | nothing to do - extraction is automatic | egg rarity/size = **first "I want that"** | **CONFUSING** (an order with no action) |
| 21-24 | escape ~240 studs at 90 st/s (FLIGHT.BASE), Honkzilla | "Fly home fast!" | steers | SAFE confetti | ok |
| 24-32 | dropped back at the PAD (R.toPad, UfoRunServer.luau:318), walks to the nest | "Place your egg!" + arrows | walks ~130-180 studs (EST 6-8 s) | - | **SLOW** |
| 32-37 | 3 s first hatch (C.HATCH.FIRST), hold 0.4 s | "Hatch your egg!" | holds | Wobblechick reveal + confetti, $1/s | ok |
| 37-100 | $1/s ticking | "Upgrade your Thrust! $3 / $60" + arrows to the THRUST board (l.352-355 -> nextGoal save-up) | stands at a board it can't afford, nothing says "launch again" | Index has a $50 claim nobody points to (left grid hidden until tut done) | **SLOW + SILENT + WALL** (60 s, worst part of the session) |
| ~100 | buys Thrust Training $60 (C.UPGRADES.ThrustTraining.Costs[1]) | - | - | TUTORIAL COMPLETE card + FREE Uncommon egg (45 s hatch) | late (TAE ~86 s) and training is never taught as a "goal you finish" |
| 1:40-5:00 | left grid appears; lane signs "Need 500 Thrust"; line "Next zone at 500 Thrust - keep launching & upgrading!" | nextGoal: Pen $500, save-up lines | launches Farm, stands on the trainer for Mossy Hollow (500 Thrust at 2-4/s = 2-4 min of standing) | Index claims, Uncommon pet | **WALL** - zone 2 needs treadmill-standing; TAE trains passively while holding a weight anywhere |
Milestones now (EST): first launch ~12-15 s, egg home ~24 s (placed ~32 s), first hatch ~37 s, first upgrade ~100 s, tutorial done ~100 s. The numbers already beat the targets on paper - **the problem is the first 5 s (wrong first goal, no UFO in sight) and the silent 60 s save-up.**
Funnel side effect: F.ONB = Joined, FirstTrain, FirstThrustReady, FirstPadPrompt, ... (UfoServer.luau:265). If a kid launches without training, Roblox auto-completes the skipped steps (UfoServer.luau:261 comment), so the funnel would lie once the order changes - reorder with the steps.

## New step list (text <= 6 words)
| # | text (bottom-centre line) | shows when (trigger) | target (HUD) / Where (chevrons) | arrow | reward on done | done when | ONB funnel step |
|---|---|---|---|---|---|---|---|
| 1 | **Launch your UFO!** | join (from frame 1, no State wait: default to step 1) | Main (LAUNCH) / own pad with the parked UFO | chevron strip spawn -> pad; bobbing arrow on LAUNCH | - | runState ~= Idle | FirstPadPrompt |
| 2 | (meter tip) **Tap on the green!** | Timing (run) | meter | - | PERFECT/GREAT pop | Launching | FirstLaunch |
| 3 | **Grabbing an egg...** | Extracting (run) | - | - | egg rarity + size count-up | Escaping | FirstExtract |
| 4 | **Fly home! Dodge Honkzilla!** | Escaping (run) | - | - | SAFE confetti | egg pending | FirstEscape |
| 5 | **Place your egg!** | lobby, egg pending | PLACE / HatchSpot | chevrons door -> nest | place juice | Growing > 0 | FirstEggPlaced |
| 6 | **Hatch your egg!** | egg ready (3 s) | hatch prompt / slot | chevrons to the slot | reveal + confetti + $1/s | Animals > 0 | FirstHatch |
| 7 | **Earn cash: $N / $25** | after first hatch | LAUNCH / own pad (launch again = 2nd egg) | chevrons to the pad, never to an unaffordable board | 2nd egg (15 s Common) | Coins >= ThrustTraining cost | FirstCash (new) |
| 8 | **Upgrade your Thrust!** | affordable | THRUST board (upgradePart ThrustTraining) | chevrons to the board | feed "+1 Thrust Training!" | Upgrades >= 1 | FirstUpgrade |
| 9 | **Train! N / 20 Thrust** | after upgrade | ThrustStation belt | chevrons to the belt | "+2" pops (L1 gain 2/tick = 4/s -> ~5 s) | Thrust >= 20 | FirstTrain |
| 10 | **TUTORIAL COMPLETE!!!** (card) | after 9 | CLAIM | - | FREE Uncommon egg (10 s tutorial hatch), left grid + wheel appear | claimed | TutorialDone (new) |
After 10: nextGoal as now, plus the zone line only once Thrust >= 50 % of the next gate (never "26 / 500" early).
New F.ONB (11 steps): Joined, FirstPadPrompt, FirstLaunch, FirstExtract, FirstEscape, FirstEggPlaced, FirstHatch, FirstCash, FirstUpgrade, FirstTrain, TutorialDone (FirstThrustReady dropped).

## Timing changes (targets: launch < 30 s, egg home < 60 s, hatch < 90 s, upgrade < 2.5 min)
| change | from -> to | where | new EST |
|---|---|---|---|
| step 1 = launch (train moves to step 9) | treadmill first -> pad first | UfoClient.luau:176-189 | first launch ~8-10 s |
| first run ends at the pen door, not the pad (TAE: home 1 s after reaching the sand, UNVERIFIED) | R.toPad -> R.toPen when the run carries the profile's first egg | UfoRunServer.luau:318 | egg home ~20 s, placed ~23 s |
| first Thrust Training price | $60 -> $25 (re-run economy_sim; TUNING 7.9c first) | UfoConfig.luau:640, TUNING.md | upgrade ~60-70 s |
| tutorial egg hatch | Uncommon 45 s -> 10 s (C.HATCH.TUTORIAL, once) | UfoConfig.luau:675-694, UfoPlotServer tutorialReward ~l.983 | 2nd pet ~1:35 |
| first hatch / meter / launch / extract | keep 3 s / ASSIST 2.4 s / 3.2 s / 3 s | C.HATCH.FIRST, C.TIMING.ASSIST, C.LAUNCH, C.RUN.EXTRACT | first hatch ~30 s |
Result (EST): launch ~10 s, egg home ~20 s, hatch ~30 s, upgrade ~65 s, tutorial done ~80 s (TAE ~86 s).

## Ranked fixes
| rank | reference does | we do | fix | file:line | confidence |
|---|---|---|---|---|---|
| 1 DONE 2026-10-17 (cd07c16 009d074 357568b) | first goal = the throw ("Go to the throw zone!") | "Train your Thrust!" first | new step list above; train becomes step 9 with a 20-Thrust target | UfoClient.luau:176-189, 334-356 | high (code + MBT/creptiez) |
| 2 DONE 2026-10-17 (cd07c16 009d074 357568b) | the egg/fantasy is in your hands from 0 s | UFO only exists after Board | park the player's own UFO (equipped tier/skin) on its pad from join, soft glow ring + "YOUR UFO" billboard; hide it while Flying (attr already exists) | UfoRunServer.luau:455-470 (reuse clone), UfoWorldBuilder.luau:552 UFOParking | high |
| 3 DONE 2026-10-17 (cd07c16 009d074 357568b) | "Earn cash: $6 / $15" short target + throw again | 60 s "Upgrade $3 / $60" with arrows to an unaffordable board | step 7 "Earn cash: $N / $25" pointing at the pad; price $60 -> $25 | UfoClient.luau:188, 207-223, UfoConfig.luau:640, TUNING 7.9c | high |
| 4 DONE 2026-10-17 (cd07c16 009d074 357568b) | Power target "10 / 30" finishes in seconds | Mossy Hollow 500 shown / treadmill standing | step 9 "Train! N / 20 Thrust"; zone line only at >= 50 % of the gate | UfoClient.luau:225-235 | high |
| 5 DONE 2026-10-17 (cd07c16 009d074 357568b) | funnel follows the real order | F.ONB starts FirstTrain, FirstThrustReady | new 11-step F.ONB + selftests | UfoServer.luau:265, 408; UfoPlotServer.luau:1765; UfoTrainServer.luau:108,149; UfoRunServer.luau:111,693 | high |
| 6 DONE 2026-10-17 (cd07c16 009d074 357568b) | tutorial steps = progress | C.TutSteps = 5 < 7 steps, client caps progress at 4 (l.338) | C.TutSteps = 11; migrate: TutReward == true -> Tut = 11 so finished players never re-enter | UfoConfig.luau:41, UfoServer.luau:56/596, UfoPlotServer.luau:996-1002 | high |
| 7 DONE 2026-10-17 (cd07c16 009d074 357568b) | home 1 s after the sand; hatch in seconds | dropped at the pad, 6-8 s walk; tutorial egg 45 s | first-egg run ends at the pen door; tutorial egg 10 s; "Grab the egg!" -> "Grabbing an egg..." | UfoRunServer.luau:318, UfoConfig.luau:675, UfoClient.luau:181 | med (TAE teleport UNVERIFIED) |
| 8 SPEC -> map agent (CONTRACT onboarding section) | display statue (Qilin 200%/s), King Shark plinth, neighbours' giant pets = "I want that" at 0 s | leaderboards only; nothing far-ahead in view | showcase plinth beside the arch in the spawn view: Nova Mothership + a Stomp Valley Secret animal, "$X/s" + "Reach Stomp Valley!" | UfoWorldBuilder.luau H.safeArea (~l.349-380) | med (TAEVIS_31) |
| 9 | Power trains while holding a weight anywhere | must stand on the belt | later: passive Thrust while holding a "thruster" item (TAE-UI row 144) - loop stays TRAIN, only the how | UfoTrainServer.luau, UfoTrain.luau | med, bigger change |
Also: show step 1 from frame 1 (no `tut == nil` blank, UfoClient.luau:328); chevron strip (in progress) must start at the spawn and end ON the pad, not 5 studs short (l.449 `dist - 5`).

## Unknown / footage needed
- Our real times: fresh profile in Studio with a stopwatch (spawn -> launch -> egg home -> hatch -> upgrade -> tutorial done).
- Real walk spawn -> pad and pad -> nest for Plot1 and Plot6 (EST 40-180 studs).
- TAE: does the run back end with an auto-teleport to the pen (creptiez 13:02 -> 13:03, UNVERIFIED); exact TAE hatch time for the first egg.
