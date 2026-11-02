> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
area: onboarding timing model
updated: 2026-10-17
tags: [ufo-for-eggs, onboarding, timing]
---
# Onboarding Timing 2026-10-17 (ESTIMATED - the integrator times it for real)
Fresh profile, Plot 1, seconds after join. **Every number here is ESTIMATED** from code constants, distances and speeds (no Studio stopwatch).
"Before" = the integrator's log estimate at 9c23082 (launch ~25 / home ~45 / hatch ~55 / upgrade ~95 / done ~105).
"After" = before minus what this round removed (onboarding coder, spawn at the pad). Two numbers where useful: **measured-basis** (before minus savings) / *bottom-up* (sum of the constants below).
Targets: launch ~10, egg home 20, hatch 30, upgrade 65, done <= 75.

## Milestones
| step | s before | s after (measured-basis / bottom-up) | how you know |
|---|---|---|---|
| join -> standing in the world | ~3 | ~3 / 3 | Roblox load (ASSUMED); tutorial line shows from frame 1 (UfoClient tutStep `tut == nil` branch) |
| walk spawn -> pad | ~12 | **~0.5** / 0.5 | before: pen spawn (Plot.Spawn z = door + 17) -> pad z 8, ~12 s logged. After: `P.spawnAtPad` puts you <= 8 studs behind your own pad facing it (P.spawnNear, gap = max(pad half + 2.5, parked UFO half + 1.5) capped 8); C.RUN.PAD_MAX_DISTANCE 12 > 8.5 (with HRP height) so LAUNCH UFO shows at once |
| parked UFO visible | 0-0.5 late | 0 | R.park loop is 0.5 s; spawn now calls F.parkNow first |
| read line + tap LAUNCH | ~1.5 | ~1.5 / 1.5 | ASSUMED reading time |
| boarding | 1.2 | 1.2 | C.RUN.BOARDING |
| meter (ASSIST) | ~1.5-2.6 | ~1.5-2.6 / 2 | C.TIMING.ASSIST StartDelay 0.25 + wait for green, Period 2.4 |
| **= first launch** | **~25** | **~13 / ~8** | |
| launch flight | 3.2 | 3.2 | C.LAUNCH DURATION_MIN 3.2 (2.8 + 300 / 1100 = 3.07 -> min) |
| extracting (first egg x1.0) | 7.5 | 7.5 | C.extractPlan(1): COUNT_AT 1.6 + count 2.1 + HOLD 0.8 + guardian SHOT 3.0 |
| escape home | ~3 | ~3 | ~190 studs site 250 -> Safe Gate 60 at FLIGHT.BASE 90 st/s (+ accel) |
| delivering -> pen door | 2 | 2 | C.RUN.DELIVER_IDLE 2, then R.toPen (first egg) |
| **= egg home** | **~45** | **~33 / ~24** | (measured run delta was 20 s, bottom-up 15.7 s) |
| door -> nest + PLACE | ~2 | ~2 | HatchSpot 7 studs inside the door, WALK 22 st/s; PLACE button within C.RUN.PLACE_BUTTON 30 |
| first grow | 3 | 3 | C.HATCH.FIRST 3 |
| hold to hatch + reveal | ~1.5 | ~1.5 | C.HATCH.HOLD 0.4 + reveal (ASSUMED 1 s) |
| **= first hatch** | **~55** | **~43 / ~31** | |
| earn $25 | ~25-35 | ~25-35 | ThrustTraining Costs[1] 25 at ~$1/s Wobblechick (ASSUMED rate); the line points at the parked UFO (2nd launch) meanwhile |
| walk to THRUST board + buy | ~3 | ~3 | ASSUMED (pen -> UpgradePads) |
| **= first upgrade** | **~95** | **~83 / ~61** | |
| train to 20 Thrust | ~5 | ~5 | L1 gain 2 per 0.5 s tick (C.UPGRADES.ThrustTraining.Gains[2], C.TRAINING.TICK) = 4/s |
| walk to belt + card | ~5 | ~5 | ASSUMED |
| **= tutorial done** | **~105** | **~93 / ~71** | |

## Dead time removed (this round)
| what | seconds saved | file |
|---|---|---|
| walk pen spawn -> pad on join | ~11.5 | UfoPlotServer P.apply -> P.spawnAtPad |
| same walk after every respawn | ~12 each | UfoPlotServer P.hookSpawn (CharacterAdded) |
| parked UFO pop-in after spawn | 0-0.5 | UfoRunCarry F.parkNow |

## Still over target - not in the onboarding coder's files (proposals, nothing edited)
| cost | now | proposal | saves | owner |
|---|---|---|---|---|
| extracting, first run | 7.5 s | first run only: COUNT_AT 1.6 -> 0.8, HOLD 0.8 -> 0.4 (keep the 3 s guardian shot: it teaches the chase) | ~1.2 | config + run coder |
| delivering hold | 2 s | DELIVER_IDLE 2 -> 1 for the first egg | ~1 | config + run coder |
| "Earn cash $N / $25" | 25-35 s | first-hatch cash grant or a $15 first price (TAE "$6 / $15") | ~10-15 | config (TUNING 7.9c, economy_sim) |
| fallback guardian name | `"Honkzilla"` in UfoRun.luau:674 | read the first zone's `C.ZONES[..].Guardian` only (it is "Zorblax" in config) | - | run coder |
Bottom-up meets every target; the measured-basis numbers do not, so the gap is in the parts the constants don't show (load, reading, walking). That is what the stopwatch must find.

## What the integrator must time in Studio (fresh profile, Plot 1 and Plot 6)
1. Join -> character standing NEXT TO the pad, facing the UFO, LAUNCH UFO button already up (no walking).
2. Reset character (respawn) -> lands at the pad again; not during a run.
3. Stopwatch: launch / egg home / placed / hatch / upgrade / TUTORIAL COMPLETE.
4. Output shows `[Tut] selfcheck PASS: 9 steps` (client) and selftest `spawn: next to the own pad for plots 1-6` PASS.
5. Check the spawn spot is not inside the Alien Saucer mesh (the gap reads the ParkBox; ASSUMED it fits within 8 studs).
