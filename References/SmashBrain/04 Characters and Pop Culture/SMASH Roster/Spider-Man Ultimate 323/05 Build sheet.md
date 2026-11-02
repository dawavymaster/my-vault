---
title: "Spider-Man Ultimate 323 — 05 Build sheet"
tags: [spider-man, ultimate, cutscene, build-sheet, phase-c, update-323]
date: 2026-10-23
status: phase-c-instructions
implementation: false
---

# 05 Build sheet — WEB OF MANHATTAN (323) "The Last Train"

Related: [00 Master brief](00%20Master%20brief.md) · [04 Reconciliation](04%20Reconciliation.md) · [04a Ledger adoptions](04a%20Ledger%20adoptions.md) · chapters [C1](chapters/C1%20Camera%20direction.md) · [C2](chapters/C2%20Spider-Man%20body%20animation.md) · [C3](chapters/C3%20Target%20and%20two-actor%20contact.md) · [C4](chapters/C4%20Webs%20VFX%20and%20lighting.md) · [C5](chapters/C5%20Audio%20music%20and%20voice.md) · [C6](chapters/C6%20Movie%20reference%20breakdowns.md) · [C7](chapters/C7%20Technical%20implementation%20and%20data.md) · [C8](chapters/C8%20QA%20and%20acceptance.md)

This is the single ordered list of what Phase C builds. It is reconciled: where a chapter and this sheet differ, **this sheet wins**, and 04 gives the reason (R-ids). Every value a module needs is either written here or is a named data block to paste verbatim from a chapter, followed by the exact edits listed here. Follow the steps in order. A step ends with its checkpoint; do not start the next step until it passes.

**"To the dot" rule.** Do not improvise. If a value cannot be met (a pose clips, a lens cannot clear a wall, a measured value differs), make the smallest change that fixes it and log it in `04 Characters and Pop Culture/SMASH Roster/Spider-Man Ultimate 323/build log.md` with date, step, R-id or chapter section, before value, after value and reason. Then re-run the step's checks (R-66: a moved F± event carries its cues, bursts and constraints).

## Part A — Rules for every step (owner rules first)

1. **Never save or publish the place.** At the end, remind the owner: **Ctrl+S, then Publish**.
2. **No uploads of any kind** (owner, 2026-10-23): no images, meshes, sounds, voices or Animation assets. Use only ids already in the place: `VFXTextures181`, the `SpiderWebs316` strand/splat/streak, the vignette 73347925956974, the `Sound135`/`B` bank and the five VO ids. Meshes are copies of `ServerStorage.Monorail188Assets`.
3. **Back up before editing** any existing script, as `ServerStorage.UltimateBackups/<Name>_pre323s`. Never overwrite an existing backup.
4. **Studio safety:** at most two agents in Studio; agents never start or stop Play; no Studio calls while Studio is in Play; Edit-mode harness sessions are atomic (setup → commands → teardown in one `execute_luau` call); no game-wide `GetDescendants`; no runtime writes of plugin-only properties (CollisionFidelity and RenderFidelity are written on harness clones in Edit only); no `--` comment mid-line; Script Analysis stays off.
5. **Moderation:** no URLs, handles, social names, phone numbers, dating, diet, self-harm or gambling words in any text or texture.
6. **Owner look rules:** every effect is non-mesh (ParticleEmitters, Beams, flipbooks; **no Trail instances**, R-47); warm, never white; key lights ≤ 2; bloom threshold ≥ 1.25; no comic treatment (no onomatopoeia, halftone, captions, squiggles); movie letterbox (10 % top and bottom); subtitles in plain white; HUD hidden; costume kept, mask never replaced.
7. **Animation rules:** no pops (QA-ANI-01/02); planted feet never slide except the three declared slides of Spider-Man and the target's declared slides; crouches tuck the thigh into the torso (hip roll ≤ 20° when Root is more than 0.6 below standing); kicks follow the owner standard in seconds (R-01).
8. **Staging while offline:** write new and edited sources under `RobloxGames/Pending323/spider323/` with `manifest.json` (C7 §12) and lint them with `selene`/`stylua`. Studio work starts only when the lead confirms Studio is open and the owner is not in Play.

## Part B — Reference tables (the data the runtime needs)

### B1. Event table (τ seconds and 60 fps frames; L = locked)

| Event | τ | Frame | Lock |
|---|---|---|---|
| start | 0.00 | 0 | L |
| sting | 0.05 | 3 | L |
| fadeUp (readiness may delay to ≤ 1.00) | 0.30 | 18 | F+0.70 |
| cuts S01 / S02 | 0.30 / 1.70 | 18 / 102 | L |
| headSnap / rise | 1.85 / 2.20 | 111 / 132 | F±0.05 |
| cut S03 / stepOff | 2.60 / 2.65 | 156 / 159 | L / F±0.05 |
| swanHold | 3.30–3.60 | 198–216 | F±0.1 |
| rollBack | 3.85–4.20 | 231–252 | F±0.05 |
| cut S04 | 4.20 | 252 | L |
| webA fire / stick / taut / release | 4.25 / 4.35 / 4.40 / 4.90 | 255 / 261 / 264 / 294 | F±0.1 (solver) |
| land | 5.10 | 306 | F±0.1 |
| DLG_01 / cut S05 | 5.30 / 5.35 | 318 / 321 | L |
| targetTurn | 5.40–6.00 | 324–360 | F±0.1 |
| steps (target strides) | 6.60, 6.95 | 396, 417 | F±0.05 |
| lungeWind / lunge | 7.30 / 7.75 | 438 / 465 | F±0.05 |
| slowIn / slowFull / slowOut / realtime | 7.95 / 8.05 / 8.95 / 9.05 | 477 / 483 / 537 / 543 | L |
| cut S06 / senseRipple | 8.00 / 481/60 | 480 / 481 | L |
| fistPass (C-09) / DLG_02 / cut S07 | 9.10 / 9.15 / 9.25 | 546 / 549 / 555 | L |
| jab C-10 / cross C-11 | 9.40 / 9.70 | 564 / 582 | L |
| heelAnticipation / heel C-12 (hold 2) | 9.95 / 10.40 | 597 / 624 | L |
| webPull fire / yank | 10.70 / 10.85 | 642 / 651 | L |
| uppercut C-13 (hold 2) / apex | 11.25 / 11.75 | 675 / 705 | L / F±0.05 |
| cut S08a / hammer C-14 (hold 2) | 12.75 / 12.95 | 765 / 777 | L |
| edgeCatch C-16 / cut S08b | 13.30 / 13.40 | 798 / 804 | L |
| cut S09 / webV fire / DLG_04 | 14.55 / 14.55 / 14.60 | 873 / 873 / 876 | L |
| webV stick / taut | 878/60 / 14.70 | 878 / 882 | L |
| letGo / stomp C-19 | 883/60 / 14.75 | 883 / 885 | L |
| wallSteps C-20 | 14.80, 14.90 | 888, 894 | F±0.03 |
| releaseV / landBehind | 15.20 / 15.60 | 912 / 936 | L / F±0.05 |
| cut S10a / twinFire / yank | 15.95 / 16.05 / 16.20 | 957 / 963 / 972 | L |
| spring / cut S10b | 16.60 / 16.80 | 996 / 1008 | L |
| **contact C-25 = DamageAt = ImpactAt (hold 3)** | **17.00** | **1020** | **L** |
| spiderLand | 17.30 | 1038 | F±0.05 |
| noseSlam C-27 / cut S11a / lurch | 17.50 / 17.55 / 17.60 | 1050 / 1053 / 1056 | L |
| cut S11b / DLG_03 | 18.25 / 18.45 | 1095 / 1107 | L |
| runStart / cut S12a | 19.00 / 19.10 | 1140 / 1146 | F±0.10 / L |
| cut S12b / zipFire | 19.90 / 19.95 | 1194 / 1197 | L / F±0.05 |
| pinShot / noseLand / braced | 1207/60 / 20.30 / 20.60 | 1207 / 1218 / 1236 | F±0.03 / F±0.05 / L |
| cut S13 | 20.65 | 1239 | L |
| stitch fires R1 L1 R2 L2 R3 L3 R4 L4 | 20.70, 20.90, 21.10, 21.30, 21.50, 21.70, 21.90, 22.10 | 1242, 1254, 1266, 1278, 1290, 1302, 1314, 1326 | L |
| cut S14a / snapL1 / refireL5 | 22.25 / 22.90 / 23.00 | 1335 / 1374 / 1380 | L |
| cut S14b / snapR1 / refireR5 | 23.05 / 23.65 / 23.75 | 1383 / 1419 / 1425 | L |
| cut S14c / hushStop | 24.10 / 1490/60 | 1446 / 1490 | L |
| **stop** (zNose = −398.5) | **24.95** | **1497** | **L** |
| cut S15 / armsDrop / cocoon | 25.25 / 25.30 / 25.60 | 1515 / 1518 / 1536 | L |
| DLG_05 / cut S16 | 26.05 / 26.55 | 1563 / 1593 | L |
| salute | 27.40 | 1644 | F±0.1 |
| server bodies return (RETURN310) | 27.50 | 1650 | L |
| returnCover (fade starts) / restore under black | 28.00 / 28.30 | 1680 / 1698 | L / R-05 |
| end = Duration | 28.50 | 1710 | L |

Clock ownership: cuts, audio, subtitles, fade, flash and shake run on real t; bodies, train, camera paths, webs, bursts, grade and FOV punches run on τ.

### B2. Train speed keys (C7 §2.3, vC = 36; ease names C7 §2.2)

```lua
speed = { {0, 36}, {7.95, 36}, {8.05, 3.6, "smooth"}, {8.95, 3.6}, {9.05, 36, "smooth"}, {17.60, 36},
	{19.10, 54, "smooth3"}, {20.60, 54}, {22.20, 47}, {22.90, 30, "out2"}, {23.05, 33}, {23.65, 18},
	{23.80, 20}, {24.95, 0, "out2"}, {28.50, 0} },
```

- zNose(τ) = Z0 − D(τ), with Z0 = stopNoseZ + D(stopT). For vC 36: **D(24.95) = 886.008, Z0 = 487.508**, zNose(24.95) = −398.500. Checkpoints: nose at z 372 at τ 3.209; fighters over the north crossing 10.942–11.442; nose through the south crossing 19.041–19.337; zNose(20.65) = −264.886 and zNose(22.25) = −345.282.
- **Lurch** {t = 17.60, pitch = −1.5, dy = −0.3, dur = 0.35, attack = 0.07}: one rigid frame pivoting about the Mid car's beam contact, pv = (0, −roofH, 34.586). b(u) = smooth3(u/0.2) for u < 0.2, else 1 − smooth3((u − 0.2)/0.8).
- **Settle** {t = 24.95, dz = −0.15, dur = 0.30}: dz = −0.15·16u²(1 − u)².
- vC may change only within 32–40 by the geometry solver (step 6). Slow motion stays at 0.1·vC and the runaway peak at 1.5·vC; the stop never moves.

### B3. τ map (hit-stop holds)

tau(t) = h for h ≤ t < h + d; tau(t) = h + (t − h − d)·(c + d)/c for h + d ≤ t < h + d + c; tau = t elsewhere (R-07).

| Hold h, frames | d | Frozen (real) | Catch-up (real) | Rate |
|---|---|---|---|---|
| 10.40, 2 | 0.0333 | 10.4000–10.4333 | 10.4333–10.9333 | 1.0667 |
| 11.25, 2 | 0.0333 | 11.2500–11.2833 | 11.2833–11.7833 | 1.0667 |
| 12.95, 2 | 0.0333 | 12.9500–12.9833 | 12.9833–13.4833 | 1.0667 |
| 17.00, 3 | 0.0500 | 17.0000–17.0500 | 17.0500–17.6500 | 1.0833 |

`C.EventsReal = C.TauToReal(τ)`. Examples: τ 13.20 → real 793/60 (C-15); τ 17.30 → real 17.327 (spiderLand).

### B4. Constants and measured placeholders

| Constant | Value | Status |
|---|---|---|
| origin O | CFrame (90000, 1600, −90000) | locked |
| beamTop / zEnd | 48.0 / −400.0 | locked |
| trainScale | 1.6 (G1 may set 1.4–1.8) | G1 |
| roofH | nominal **9.648** (ROOF_Y 57.648) | G1 measures |
| roofHW / CAR_HW | nominal 3.5 / 4.0 | G1 measures |
| standPoint SP | nominal (0, −5.5, −1.8) train; Y_SP = SP.y + 3.32 (nominal −2.18) | G1 measures (R-13) |
| skirtY | −(roofH + 2.4) | derived |
| gCine / Spider-Man arcs / target arcs | 60 (leap 84) / 60 / 36 | R-23 |
| vC, Z0 | 36, 487.508 | solver |
| train.carZ | {11.386, 34.586, 57.786}; cars {"Nose", "Mid", "NoseRear"} (NoseRear yaw 180°) | confirm after copy |
| car bodies | Nose [0.34, 22.59], Mid [23.39, 45.79], Rear [46.59, 68.83]; gaps [22.59, 23.39], [45.79, 46.59] | measured (R-10) |
| perch P | city (−24.5, 200, 372) (`hmap.json` capstone 200.0) | baked, confirm on clones |
| contact K (S10b) | train (0.40, 3.15, 36.55) at s = 1 | C3 |

### B5. Shots (camera.shots; real-time boundaries; paste C1 §7, then apply the B5 edits)

| Shot | t0–t1 (frames) | Rig / side / space | Key values (C1 §7, reconciled) |
|---|---|---|---|
| S00 | 0.00–0.30 (0–18) | black / neutral | lens parked at S01's first key |
| S01 | 0.30–1.70 (18–102) | keys / neutral / city | (2.5, 66, 300) → (2.5, 65.6, 303.5) linear; aim target Torso lag 0.08; 12° → 14° smooth |
| S02 | 1.70–2.60 (102–156) | keys / neutral / city | P + (4.5, 13.4, −8.6) → P + (4.1, 13.9, −8.0) smooth; aim mix(SM Head, train (0, 0, 11), w 0.15) → Torso mix w 0.12 by 2.60; 54°; DOF head r 12 far 0.06 |
| S03 | 2.60–4.20 (156–252) | follow world / neutral / city | off (1.8, 4.0, 4.8) → (2.0, 4.6, 4.6) 3.00 → (2.0, 7.6, 5.0) 3.60 → (2.0, 12.0, 6.2) 4.20; aim Torso lead {0.20, 2.0}; pitchMax 66; 58° → 64°; **roll 180 held to 3.85, → 0 by 4.20 smooth**, up (0, 1, 0) |
| S04 | 4.20–5.35 (252–321) | follow world lag 0.06 / neutral / city | off (−1, −9, 9) → (−0.5, −7.5, 9.5) 4.45 → (0, −3, 9) 4.70 → (0.4, −1, 8.5) 4.95; toTrain 4.95–5.20 to (0.4, 3.8, 44.0); aimBlend 30 % dir to web A 4.20–4.70 and to train (0, 0, 30) 4.65–5.30 (ramps 0.25); speedFov 40–90 studs/s → 62–74°; 60° by 5.30; shake 5.10 0.25 decay 9 dir (0, −1, 0). If QA-CAM-03 > 2.5, apply R-39's fix order |
| S05 | 5.35–8.00 (321–480) | orbit world / east / train | centre mid(SM, TG) lag 0.15; keys (5.35, az 6, r 8.55, h 4.4) → (7.40, 90, 13.0, 2.4) smooth → hold; aim mix(TG Torso, SM Torso) w 0.32 → 0.48 at 6.90 → mid y 2.4 at 7.40; 40° → 36° |
| S06 | 8.00–9.25 (480–555) | orbit facing / east / train | centre SM Head; (8.00, 30, 3.2, 0.3) → (9.00, 95, 3.6, 0.8) → (9.25, 100, 4.0, 0.6); aim Head toward TG fist_R 0.4; 38° → 34°; DOF head r 1.5 far .25, hold to 8.90, pull to the fist by 9.05 (r 2.0), back to head r 6 far .05 by 9.25; actor clearance 0.6 (R-43) |
| S07 | 9.25–12.75 (555–765) | orbit world / east / train | (9.25, 90, 13.0, 2.5) hold to 10.95 → (11.80, 90, 13.4, 4.5) → hold; aim mid y 2.3 → (11.80) y 4.75 dz −0.6 → hold 12.00 → y 2.6 by 12.30; 32° hold → 56° at 11.80; shake 9.40/9.70 0.10 d14 dir (1,0,0); 10.40 0.30 d9 (1, 0.2, 0); 11.25 0.35 d9 (0.2, 1, 0); punch 10.40 −0.04/0.06, 11.25 −0.05/0.07 |
| S08a | 12.75–13.40 (765–804) | keys / east / train | (13.0, 3.8, 33.0) → (12.6, 2.4, 33.6) 13.30 → hold; aim (0.2, 4.2, 32.6) → (0.2, 4.0, 33.4) 12.95 → (3.5, −0.6, 34.4) 13.30 → (3.8, −1.0, 34.6); 48°; shake 12.95 0.35 d9 dir (0.3, −1, 0); punch −0.05/0.07 |
| S08b | 13.40–14.55 (804–873) | keys / east / train | (6.2, −4.4, 41.9) → (6.0, −4.2, 41.2) linear; aim (3.8, −2.2, 35.0) hold to 13.95 → mix with TG Head w 0.15 by 14.25; **80°; roll 4°** (authored, constant) |
| S09 | 14.55–15.95 (873–957) | follow train lag 0.12 / east / train | off (8.0, −3.5, 8.0) → (8.5, 1.0, 7.5) 14.95 → (8.5, 6.0, 7.2) 15.25 → (8.5, 4.0, 7.0) 15.60 → (8.0, 3.2, 6.6) 15.95; aim mix(SM Torso, TG Head) w 0.25; aimBlend 45 % dir to web V 14.55–15.10 (ramps 0.18/0.30); 78° to 14.80 → 55° at 15.20; shake 14.75 0.12 d12; 15.60 0.15 d10 dir (0, −1, 0) |
| S10a | 15.95–16.80 (957–1008) | follow target train lag 0 / east / train | off (8.5, −0.8, −4.0) → (8.8, −0.6, −3.0); aim mix(SM, TG Torso) w 0.5; 48°; shake 16.20 0.15 d10 dir (−1, 0, 0) |
| S10b | 16.80–17.55 (1008–1053) | keys / east / train | base K; keys K + (5.5, −0.6, −4.0) → **K + (3.4, −0.4, −2.4) at 17.00 `in`** → K + (7.5, 2.0, −6.5) at 17.55 `out`; aim K hold to 17.00 → TG Torso + (0, 0.5, 0) lag 0.08 by 17.15; 44° with **punch −12 % decay 0.083 at 17.00**; DOF aim r 2.0 far .15 → r 6 far .05 by 17.20; shake 17.00 0.55 d8 dir (1, 0.3, 0); 17.50 0.25 d9 dir (0, −1, 0) |
| S11a | 17.55–18.25 (1053–1095) | keys / neutral / train | (−2.0, 2.4, 6.5); aim (0, 2.0, 30.0); 58°; rides the lurch; shake 17.60 0.30 d6 dir (0, −1, 0) |
| S11b | 18.25–19.10 (1095–1146) | keys / neutral / city | (0, 58, −240) → (0, 55, −352) **linear**; aim yaw 180 pitch −8; 54° → 48° |
| S12a | 19.10–19.90 (1146–1194) | keys / east / city | (70, 40, −186); aim (0, 55, −190) → (0, 55, −199) smooth; 60° |
| S12b | 19.90–20.65 (1194–1239) | follow train lag 0.10 / east / train | off (10.5, 3.2, 1.5); aim Torso + (0, 0, −1); 45°; shake 20.30 0.12 d12 dir (0, −1, 0) |
| S13 | 20.65–22.25 (1239–1335) | keys / neutral / train | (0, Y_SP + 0.5, −9.0) → (0, Y_SP + 0.3, −8.0) smooth [nominal (0, −1.68, −9.0) → (0, −1.88, −8.0)]; aim Torso; 50° → 46°; DOF aim r 8 far .05 |
| S14a | 22.25–23.05 (1335–1383) | keys / neutral / train | (0.6, Y_SP + 0.2, −6.5) [nominal −1.98]; aim Torso + (−0.6, 0.5, 0); 44°; DOF r 3 far .15; **drift amp 0.25° hz 0.7 seed 323** (path, stays with shake off); shake 22.90 0.25 d8 dir (1, 0.2, 0) |
| S14b | 23.05–24.10 (1383–1446) | keys / neutral / city | (13.0, 100.0, −320.0) → (12.5, 97.0, −328.0) out2; aim train (0, −2.0, 6.0) lag 0.10; 50°; shake 23.65 0.10 d10 |
| S14c | 24.10–25.25 (1446–1515) | keys / neutral / city | (2.0, ROOF_Y + Y_SP − 5.0, −404.0) [nominal 50.47]; aim train (0, −4.0, 0) → SM Torso by 25.10; 40° → 44°; shake 24.95 0.30 d7 dir (0, 0, 1); punch 24.95 −0.03/0.10 |
| S15 | 25.25–26.55 (1515–1593) | keys / neutral / city | (5.0, ROOF_Y + Y_SP + 2.5, −416.0) → (4.85, same, −415.4) smooth [nominal y 57.97]; aim (0, ROOF_Y + Y_SP − 3.0, −394.0) [nominal 52.47]; 50°; DOF SM Torso r 8 far .15 |
| S16 | 26.55–28.50 (1593–1710) | keys / neutral / city | (0, ROOF_Y + Y_SP + 4.0, −417.0) → (0, ROOF_Y + Y_SP + 9.5, −419.0) out2 [nominal 59.47 → 64.97]; aim SM Torso + (0, 1, 4) → + (0, 1, 6) out2; 54° → 56° out2; DOF focus dist 60 r 45 far 0.1 near 0.5 |

**B5 edits to C1 §7 before pasting:** (1) recompute every ROOF_Y/Y_SP/roofHW-derived number from C1 §7's header formulas using the G1 values (nominals above; "3.8 = roofHW + 0.3"); (2) S02 positions = measured P + offsets; S10b positions = K + offsets with K from the scaled chest witnesses; (3) nothing else changes. For the fallback stand point (Y_SP = +3.5), S16 uses ROOF_Y + Y_SP + 9.0 → + 14.5 (C1 OQ3).

### B6. Contact ledger (train space at s = 1 unless city; C3 owns)

| Id | τ | Witness → target | Position | Tolerance | Enforced by |
|---|---|---|---|---|---|
| C-01 | 0.00–2.25 | SM palm_R on the capstone | city P + (0.55, 0, −0.45); C2 hand at (−23.92, 200.0, 371.29) | hold | hand R (city) |
| C-02 | 0.00–2.65 | SM soles | city P + (∓0.5, 0, +0.25) | hold | plant ×2 auto |
| C-03 | 2.65–2.70 | SM toe_R | capstone outer edge | hold, lift 2.70 | plant toe |
| C-04 | 5.10–5.30 | SM palm, soles | palm (0.35, 0, 36.30), soles (−0.90, 0, 37.40), (0.10, 0, 37.55) at 5.10 | **slide 1.2 −z 5.10–5.25**, hold to 5.30 | slides row; plants from 5.25 |
| C-05…C-08 | 5.40–7.90 | TG soles | C-05 R (−0.70, 27.75) 5.65; C-06 L (0.30, 28.85) 5.95; C-07 R (−0.70, 29.95) 6.60; C-08 L (0.30, 31.55) 6.95 | hold | TG plants |
| C-09 | 9.05–9.15 | TG fist_R past SM head (missPass) | pass point (−0.96, 4.34, 35.07) at 9.10 | **air 0.5 ± 0.15** every frame (measured 0.43–0.57) | TG strike → missPass (offSpace train) |
| C-10 | 9.40 | SM **fist_L** → TG forearm_R (Right Arm (0, −0.75, 0.5)) | (−1.11, 3.79, 33.76) | ≤ 0.25 | strike Left, window 0.08 |
| C-11 | 9.70 | SM **fist_R** → TG guardCentre (Right Arm (−0.3, −1.0, 0)) | (−0.48, 3.85, 33.56) | ≤ 0.25 | strike Right, 0.08 |
| C-12 | 10.40 (hold 2) | SM sole_R → TG forearmMid_R (Right Arm (0, −0.6, 0.5)) in GUARD_MID | (−1.06, 2.88, 33.08) | ≤ 0.25, 2 frames | strike RLeg, 0.10 |
| C-13 | 11.25 (hold 2) | SM fist_R → chinLine_L (Torso (−0.45, 0.85, −0.5)); fist_L → chinLine_R (+0.45) | (0.62, 3.45, 32.45), (−0.28, 3.38, 32.46) | ≤ 0.25 each | two strikes, 0.10 |
| C-14 | 12.95 (hold 2) | TG fists → SM shoulderTop_L/R (Torso (∓1.25, 1.0, 0.1)) | (−1.05, 3.80, 34.41), (1.45, 3.80, 34.41) | ≤ 0.3 each | two TG strikes, 0.12 |
| C-15 | τ 13.20 (real 793/60) | TG soles land | L (0.70, 33.95), R (−0.30, 33.45) | hold | TG plants |
| C-16 | 13.30–883/60 | SM palm_L on the east roof edge | (ROOF_HW − 0.30, 0, 34.40) | hold (train) | hang root + hand L |
| C-17, C-18 | 13.75, 14.05 | TG steps to the edge | L (ROOF_HW − 1.05, 33.40); R (ROOF_HW − 1.95, 34.40) | hold | TG plants |
| C-19 | 14.75 | TG stomp sole on empty metal | (ROOF_HW − 0.20, 34.40) | touches roof; ≥ 0.5 from palm_L (gone at 883/60) | TG plant |
| C-20a/b | 14.80 / 14.90 | SM soles on the car side wall | (CAR_HW, −2.30, 34.85) / (CAR_HW, −1.20, 35.20) | ≤ 0.1, 2 frames each | 2-frame plants (R-30) |
| C-21…C-23 | 15.60–16.60 | SM landing and run | land L (−1.10, 42.10), R (−0.10, 41.90); C-22 R (0.00, 41.30) 16.30; C-23 L (−0.90, 40.60) 16.45, toe-off 16.60 at (−0.90, 40.10) | hold | plants |
| C-24 | 16.35, 16.50 | TG stagger | R (0.10, 35.45), L (0.90, 36.45); root (0.40, 2.89, 36.00) | hold | TG plants |
| **C-25** | **17.00 (hold 3)** | SM sole_R → chest_R (Torso (−0.5, 0.35, −0.5)); sole_L → chest_L (+0.5) | (0.90, 3.15, 36.55), (−0.10, 3.15, 36.55) | **≤ 0.2 each** | two strikes, window 0.12, hold 3 |
| C-26 | 17.30 | SM three-point landing | C2: hand (0.38, 0.32, 36.66), L (−0.86, 0.22, 37.77), R (0.14, 0.25, 37.92) | hold | plants + hand |
| C-27 | 17.50–17.65 | TG back on the Nose roof | (0, 0, 19.00) → (0, 0, 16.00) | **slide 3.0 −z (out2)**, then hold | slides row |
| C-28 | 19.95 | SM toe_L last contact | Nose roof (0.40, 0, 20.80) | hold, lift | plant |
| C-29 | 20.30 | SM soles on the nose front edge | (±0.5, 0.05, 0.80) | hold to 20.35 | plants (impulse) |
| C-30 | 20.60–25.30 | SM soles at SP ± (0.85, 0, 0); back within 0.3 of the glass | measured SP | **slide 0.4 22.30–23.05** dir (0, −0.3, −1)·norm, else hold | plants + root keys |
| C-31 | 25.30–28.50 | SM soles at SP after the slide | — | hold | plants |

### B7. Web schedule (webs child; paste C4 §9, then apply the B7 edits)

| Id | Hand | Fire | Stick | Taut | Release / mode | Anchor |
|---|---|---|---|---|---|---|
| W-A | L | 4.25 | 4.35 | 4.40 | 4.90 snap | **city (18.0, 128, 300), normal (−1, 0, 0)** (R-15); width .30, slack .45, splat 2.2 |
| W-P | R | 10.70 | 10.75 | 10.85 | 11.00 release .12 | target chest; yank 1.3 at 10.85 |
| W-V | R | 14.55 | 878/60 | 14.70 | 15.20 snap | city (−17.9, 86, 59.1), normal (+1, 0, 0); elastic (R-16) |
| W-Y1 / W-Y2 | R / L | 16.05 | 16.10 | 16.20 | 16.80 release .12 | target Torso (±0.45, 0.4, −0.5); yank 1.3 at 16.20 |
| W-Z | R | 19.95 | 1198/60 | 1198/60 | 20.30 release .12 | Nose Body at train (0, 0, 0.84), normal up |
| W-N1 | L | 1207/60 | 20.1667 | 20.1667 | 20.20 release .12 | target Torso front (0, 0, −0.5); splat 2.0 to the end, follow Torso |
| W-S1 R1 | R | 20.70 | +5 f | stick + 21 f | 23.65 snap | (18, 76, −268.8) |
| W-S2 L1 | L | 20.90 | +5 f | +21 f | 22.90 snap | (−18, 72, −279.4) |
| W-S3 R2 | R | 21.10 | +5 f | +21 f | hold | (18, 84, −289.8) |
| W-S4 L2 | L | 21.30 | +5 f | +21 f | hold | (−18, 82, −300.1) |
| W-S5 R3 | R | 21.50 | +5 f | +21 f | hold | (18, 61, −310.2) |
| W-S6 L3 | L | 21.70 | +5 f | +21 f | hold | (−18, 57, −320.1) |
| W-S7 R4 | R | 21.90 | +5 f | +21 f | hold | (18, 56, −329.9) |
| W-S8 L4 | L | 22.10 | +5 f | +21 f | hold | (−18, 62, −339.5) |
| W-S9 L5 | L | 23.00 | +5 f | +21 f | hold | **(−18, 66, −372.2)** (R-38) |
| W-S10 R5 | R | 23.75 | +5 f | +21 f | hold | (18, 66, −391.0) |
| cocoon | — | 25.60 | — | — | hold (life 3.9; 2 lines) | target model |

Stitch strands: width .34, slack .30, splat 1.8 to the end; tension 0.15 from stick → 1 at taut (smooth3) → hold to 25.30 → 0 by 25.60 (smooth3); bite yank 0.6 at taut; strain `yank(0.45)` every 0.20 s from 22.30 to 24.90, strand k offset (k − 1) frames. Peak live lines 10; eight strands alive from 23.75. Cab-corner wrap per R-48.

**B7 edits to C4 §9:** (1) W-A `to.pos = {18.0, 128, 300}`; (2) W-S9 `to.pos = {-18, 66, -372.2}`; (3) every `trail` row renders as a ribbon (R-47); nothing else.

### B8. Light, post and UI

| Item | Value |
|---|---|
| Lighting (saved and restored) | ClockTime 17.6, GeographicLatitude 41, Brightness 2.0, Ambient (120,105,110), OutdoorAmbient (165,140,135), ColorShift_Top (255,200,140), ColorShift_Bottom (80,90,140), EnvironmentDiffuseScale .6, EnvironmentSpecularScale 1, FogStart 0, FogEnd 100000, **ExposureCompensation 0**; FogColor saved/restored |
| Atmosphere `SpiderAir323` | Density .30, Offset .12, Haze 1.4, Glare .3, Color (236,182,150), Decay (110,96,150); map Atmosphere/Sky/Clouds parked (`Parent = nil`); default sky |
| Post | `SpiderBloom323` Intensity .3, Size 22, Threshold 1.25; `SpiderGrade323` base Saturation +.08, Contrast +.08, Tint (255,244,232) then the per-shot keys (C4 §6.6 / §9 `grade`); `SpiderFocus323` from C1 DOF keys; other enabled PostEffects disabled and restored; CinemaPost132 rays .05 |
| Actor lights | SM warm key PointLight (255,196,160) brightness .7 range 7 at Torso (0, 1.2, −3); TG cool rim (120,150,255) 1.0 range 7 at Torso (0, 1.8, 2.6), moving to Torso (0, 0.6, −2.4) from 17.50 (R-50) |
| FX light (one, Shadows false, the third light) | HIT 17.00–17.30 at C-25, (255,170,110) range 18: 2.0 to 17.0333, then 2.0·(1 − u)², u = (τ − 17.0333)/0.2667. CAB 17.60–20.20 at train (0, 0.4, 15.0), (255,150,90) range 10, env·(0.75 + 0.15·n). BRAKE 21.80–25.10 at (0, skirtY, 2.0), (255,150,80) range 12, env·(0.95 + 0.12·n₂). Dropped on Low and ReducedFlashes |
| Warm flash (17.00 only) | Frame RGB(255,170,110), transparency 0.78 (frame 1020) / 0.84 (1021), latched; ColorCorrection Brightness +0.04/+0.02, Tint (255,228,200). ReducedFlashes or HitFlash false → vignette pulse (60,20,20) alpha 0.8, decay e^(−(t − 17)/0.08) |
| ScreenGui `SpiderCinematic323` | ResetOnSpawn false, IgnoreGuiInset true, DisplayOrder 200; vignette 73347925956974 ImageColor3 (18,16,26) size 1.05 (Z 8); flash (Z 9); letterbox bars black, height floor(ViewportSize.Y·0.10) each (Z 20); subtitle Montserrat SemiBold white, stroke .55, ExactType224, UITextSizeConstraint 14–30, anchor (.5, 1) at (.5, .885), size (.8, .05), 0.08 s fades (Z 25); fade Frame black (Z 40) |
| Hidden UI | CoreGui Chat, PlayerList, Backpack, Health, EmotesMenu saved and disabled; every other ScreenGui disabled, including ones added during the scene |
| Tiers | Low (`SavedQualityLevel` 1–3 or `EffectsQuality = "Low"`): counts and rates × 0.5 (min 1 for flare, ring, first sparks), no FX light, `W.lowFn` 2 × 6 segments, 2 ribbon beams; drop AIR_HIGH, BRAKE_SMOKE, WALL_1/2, SETTLE, T_HAMMER; motes × 0.33. ReducedFlashes: as Low, plus vignette pulse instead of flash, flare transparency +0.2, ring +0.15, shake and punch × 0.4 |

### B9. Audio key values (CinemaCues264.Q.Spider323; paste C5 §8.1–8.2, then apply the B9 edits)

| Item | Value |
|---|---|
| Voice | `SPIDER323_VO = true` (owner, R-61). DLG_01 5.30 vol .85 "Rooftop fight? Real original." (2.69 s); DLG_02 9.15 1.00 "Little too slow!" (2.04); DLG_04 14.60 .75 "Heads up!" (0.91); DLG_03 18.45 .90 "Got a plan. Mostly." (1.88); DLG_05 26.05 1.00 "That should hold. Nice view, though." (2.35). Voice dip 0.7 while a line plays |
| Silences | `hush = "contact"`; every fight bed ends 1012/60 (silent [16.88, 17.00]); rumble and air back from 17.15 (0.40 s fade); every bed ends 1489/60 with a 0.03 s fade (silent [24.83, 24.95]); air back from 25.20 over 1.0 s |
| Finisher stack 17.00 | `punch3` 1.00 × 0.85, `cracky2` .80, `deepBoom` .80, `sub` .60 × 0.80 |
| Stop | 24.95 `thud` .70 × 0.70; 25.00 `steam` .35 |
| Sting | 0.05 `shimmer` .5 speed 1.3; rumble from 0.10 |
| Slow motion | real beds out 7.85–7.95; slowed copies `drone` .25 and `windBuild` .40 at about half speed; `airyHum` .25 × .6; `shimmer` .35 × .90 at 481/60; slowed layers off 9.02 (0.03 s); `whoosh` .60 × .80 at 9.05 |
| End | `stop = 28.3`; after-stop air `windBuild` .12 × 0.55 from 25.20; pad `airyHum` .10 × 0.85 from 26.05; both fade 28.00–28.30 |
| Named gaps | `cityDistant`, `brakeSqueal`, `score323*` = nil (documentation line inside `B`) |

**B9 edits to C5 §8.2:** (1) `local SPIDER323_VO = true`; (2) cue rows 5.55 → 5.65 and 5.85 → 5.95 (C-05/C-06); 13.25 → `793 / 60` (C-15); 15.80 → 15.95 (target pivot); (3) add `{ 12.25, B.thud, .35, 1.10 }` (the target's cat landing, C-T6); (4) W-Z rows `{ 20.00, B.goo, … }` and `{ 20.00, B.rope, … }` → `1198 / 60`; (5) nothing else. Re-run C5 §8.4's checks (parse, ids, grid, silences, density).

### B10. Acceptance thresholds (gates; C8 runs them)

| Family | Pass |
|---|---|
| Contract | QA-CON-01 Duration = AuthoredDuration 28.5, DamageAt = ImpactAt 17.0, Staging/Timing nil, Name "WEB OF MANHATTAN", other profile values unchanged; QA-CON-02 spec contact = events.contact = 17.0, cuts and holds equal B1/B3; QA-CON-03 `V132N.SpiderMan[1] = "SpiderDirector323"`; QA-CON-04 `UltimateService101` 19,415 B / FNV 4ca129e9; QA-CON-05 no fidelity writes, no remotes, no `W.clear(`, no Animation/Animator/AnimationController/AnimationTrack, no stray `rbxassetid`, no mid-line comments |
| Lifecycle | QA-LIF-01 full run clean; -02 teardown leaves nothing and Lighting equals the snapshot; -03 interrupts at 3.0, 12.0, 16.98, 17.02, 24.0 restore fully; -04 two runs, identical counts; -05 foreign lease → our restore skips the camera only; -06 missing Spider323Assets → stand-ins, completes; -07 per R-69 |
| Motion | ANI-00 sign test; ANI-01 ≤ 30°/frame (outside declared snaps; 240 Hz around events); ANI-02 snaps ≤ 45°, ≤ 3 frames; ANI-03 root ≤ 20°/frame outside declared spins; ANI-04 ≤ 400 studs/s² outside contacts, landings, holds and the impulse instants; ANI-05 plants ≤ 0.05/frame, ≤ 0.10 total; ANI-06 slides ±15 %, straight; ANI-07 ≤ 0.1 below, ≤ 0.06 above while planted; ANI-08 hip roll ≤ 20°; ANI-09 per R-01/R-28; ANI-10 C-10…C-14, C-25 within tolerance; ANI-11 0.35–0.65; ANI-12 ≤ 0.2 oriented-box penetration outside contacts; ANI-13 0 frames in geometry; ANI-14 lateral ≤ 0.05 studs/s² (least squares), vertical g ± 1 %, flips one turn; ANI-15 legs within 15° airborne unless `split`; ANI-16 no one-frame jitter; ANI-18 reactions at or after contact |
| Camera | CAM-01 cuts exactly on the B1 frames; -02 aim ≤ 6°/frame (S10b ≤ 9); -03 position ≤ 2.5 studs/frame (S04 and S11b included); -04 swept clearance 0.6 set / 0.5 actors (0.6 in S06), 240 Hz; -05 witnesses inside NDC abs(x) ≤ 0.90, abs(y) ≤ 0.70 (y ≥ −0.65 with a subtitle) at 16:9, 4:3, 21:9, 19.5:9; -06 no look-x > 0.5 from 5.35, finisher exits right, S12a train left to right; -07 roll ±0.5° except S03 and S08b (4 ± 0.5); -08 shake and punches 0 with CameraShake off or ReducedMotion, × 0.4 ReducedFlashes; -09 S06 focus ± 0.2 |
| Webs and FX | WEB-01 source within 0.15 of `W.wrist`; -02 anchors within 0.15 of a vertical face, A and V ≥ 20 above the hand; -03 0 blocked samples, not through his own parts; -04 W-V ≥ 1.0 from the target (14.63–15.20); -05 ≤ 10 lines, eight strands from 23.75, nothing of ours after Destroy; VFX-01 no comic instances, allow-listed ids only; -02 flash only at 17.00, saturation ≥ 0.25, transparency ≥ 0.75; -03 30/60/144 Hz and irregular within 10 %; -04 ≤ 600 particles, ≤ 3 lights, brightness ≤ 2, bloom threshold ≥ 1.25; -05 no visible part under FX; -06 zebra ≤ 0.5 % at the hits |
| Audio | AUD-01 ids in bank or VO attributes; -02 captions only while a started line plays, exact text; -03 beds 0 in [16.88, 17.00) and [24.83, 24.95); -04 one-shots within one frame outside holds |
| Timing | FPS-01 30/60/144/irregular/hitch patterns agree; FPS-02 dτ/dt 0 in holds, 1.00–1.09 elsewhere, sound within one frame of picture; FPS-03 random-order sampling equals forward pass within 10⁻⁴ |
| Performance | composer ≤ 0.25 ms average; director ≤ 0.6 ms average, ≤ 1.5 ms worst; `new()` ≤ 60 ms (report, R-68) |

## Part C — The build, step by step

**1. Start conditions.** The lead confirms Studio is open on the live place and the owner is not in Play. One Studio agent, at most two. The owner has answered D1–D4 (04 §8), or the defaults stand. Create `build log.md` if absent, with the date and "Phase C start".

**2. Step 0 re-check (read-only, one call).** Record each result in the build log:
1. The FNV-1a/bytes table of C7 §12 (`UltimateService101` 19,415 / 1285630441; `UltimateConfig101` 36,281 / 2663849354; `UltimateClient101` 65,955 / 3227661589; `CinemaCues264` 82,137 / 700332864; `AssetStreaming310` 6,144 / 3511051631; `CinemaAudio264`, `CinematicActors104`, `SpiderWebs316` 24,275 / 1579663719, the 319 modules, `Anim323`, `SpiderMotion316`, `BlenderMotion174`, `Monorail188Server`).
2. Whether `Pending323/animation` (323g) is installed. If so, `LocoPack322` = 66,149 / 1130960222 and `P.Clips.Run` must exist (R-82).
3. That none of the ids this cut uses is a moderation-cleared asset (R-82): the 17 `VFXTextures181` keys, 80963139231692, 108696183532523, 73347925956974, the 35 `Sound135` ids and the 5 VO ids (77175360359742, 133574956084492, 111000855586601, 91369491316884, 97881580293658). A cleared id stops the build and goes to the lead. **Never re-upload.**
4. `Monorail188Assets` still has 74 MeshParts with C7 §8.1 sizes; `StarterCharacter` C0/C1 unchanged; no `*323` Spider instances, `Spider323Assets` or `_pre323s` backups exist; the SpiderMan entries in `AssetStreaming310.Folders`/`Data322` are unchanged; `Spider255Assets.City` has 24 groups.

Any mismatch: merge by hand, log, re-run C7's self-checks.

**3. Backups.** Create `UltimateBackups/UltimateConfig101_pre323s`, `UltimateClient101_pre323s` (Disabled = true), `CinemaCues264_pre323s` and `AssetStreaming310_pre323s`. Copy the before sources to `RobloxGames/StudioBackups323s/`. Log the absent attributes `SpiderVO_DLG01`/`04`.

**4. Asset copy** (one idempotent Edit call; C7 §8.2 exactly):
1. Assert the 74 source parts and their sizes (± 0.005).
2. Create `SS.OnDemand310.Spider323Assets` with attributes `Built323`, `Source = "ServerStorage.Monorail188Assets"`, `Scale = 1.6` and `PartCount323 = 136`. Children: `Train` (`PartCount323 = 10`; `Nose`, `Mid`) and `Track` (`PartCount323 = 126`; `Beam`, `Pylons`).
3. Cars: clone each `M188_MR_Car_<Kind>_<Role>`; Size × 1.6; CFrame = (Position × 1.6) × source rotation; attributes `Offset`, `Role`, `Car`, `Src323`; materials (Body, Stripe and Undercarriage SmoothPlastic; Chrome Metal reflectance .35; Glass transparency .1, reflectance .3); Anchored, CanCollide false, CanTouch false, CanQuery true, CastShadow true, Locked; keep Color and TextureID; name `T323_<Kind>_<Role>`.
4. Beam, k = 0…14: Concrete Size (5.12, 7.36, 92.02), Offset (0, 44.32, −353.99 + 90k); Steel (4.64, 1.20, 92.02), Offset (0, 45.48, −353.99 + 90k); names `K323_Beam<k>_<Role>`.
5. Pylons at z_p = −386 + 40k, k = 0…32, **skip k = 5**. Stone (7.36, 38.972, 10.56) at Offset (0, 19.486, z_p); Bronze (6.592, 40.739, 8.544) at (0, 24.111, z_p); Gold (4.096, 1.289, 1.984) at (0, 32.009, z_p).
6. Verify: counts 10/30/96; beam top 48.00; no Stone footprint in z [140, 158] or [−194, −178]; the C7 §8.3 scaled sizes and offsets.

**5. Gate G1 (look-dev and measurements).**
1. G1-offline: render the ×1.6 Mid car beside a 5-stud R6 block figure under ClockTime 17.6 / latitude 41 (sun toward −z) at 4, 12 and 40 studs, plus the four critical views (R-60), to `04 Characters and Pop Culture/SMASH Roster/Media/Spider 323/00 G1 look-dev/`.
2. G1 in Studio (one atomic harness session): measure roofH and roofHW (downward rays every 0.25 across x and 2 along z, filtered to the car; roofHW = half-width within 0.15 of the roof), CAR_HW (side surface), the nose-roof walkable surface, and the stand point SP (the lowest nose-front surface ≤ 50° slope; else the fallback edge, Y_SP = +3.5). Read `Lighting:GetSunDirection()` (R-58).
3. Real Studio stills need **D4**. Default: `export` plus offline renders.
4. Decision: if the car reads untextured or toy-like, change only trainScale (1.4–1.8) and colour (the copy must match). If it still fails, **stop and report**.
5. Write roofH, roofHW, CAR_HW, SP, skirtY and the sun result into `consts` and the build log.

**6. Geometry solve and bake** (offline scripts plus one clone-check session):
1. Z0 from the stop for vC 36 (expect 487.508).
2. Perch P (expect (−24.5, 200, 372)) from the capstone top and outer edge on the clones.
3. The leap and swing with C2 §5.2's six rules: g_c 84 (60–120); setback clearance ≥ 3; **W-A (18.0, 128, 300)** ≥ 20 above the hand at 4.25 with a clear line; catch at 4.40; non-increasing hand-anchor distance (expect 92.5 → 85.0, ≤ 12 %); release 4.90 at (0, 0, −49); landing at train (−0.40, 3.0, 37.00) at 5.10. If no solution exists, change vC within 32–40 and repeat.
4. Confirm every world anchor on the clones within 0.15 (B7), moving within the tolerances (W-A per R-15; stitch ±4 y and ±6 z, keeping z order).
5. Confirm every camera clearance (C1's riding lenses at x ≤ 13.4) with the eight-ray oracle or the `hmap.json` fallback.
6. Log vC, Z0, P, g_c, A, V, every anchor and the landing velocity.

**7. Spec skeleton `SS.OnDemand310.SpiderData323`** (C7 §2.1 layout; children `poses`, `spider`, `target`, `camera`, `webs`, `fx`, each one literal table, comments on their own lines):
1. Top level: `version = 323, fps = 60, duration = 28.5, contact = 17.0`.
2. `consts` (B4).
3. `train`: B2 speed keys, carZ, gap 0.8, stopNoseZ −398.5, stopT 24.95, lurch and settle.
4. `events`: B1 under C7 §2.4's canonical names, plus `dlg01…dlg05`; cuts = the 22 shot starts; hits {9.40, 9.70, 10.40, 11.25, 12.95, 17.00}; holds per B3.
5. `snaps = { {"spider", "Right", 11.1833, 11.2333} }`.
6. `slides`: C-04 (spider soles and palm, 5.10–5.25, 1.2, dir (0, 0, −1), train); target 9.40–9.50 0.15 and 9.70–9.80 0.30 (dir (0, 0, −1)); C-27 (target back, 17.50–17.65, 3.0); C-30 (spider soles, 22.30–23.05, 0.4, dir (0, −0.3, −1) normalised).
7. Declared spins (QA-ANI-03): every ballistic `spin` row in the data. Spider-Man (C2 §10): 2.70–3.30, 3.60–4.40, 4.90–5.10 (the −0.8889-turn flip), 12.95–13.30, 15.20–15.60 (the 0.8333-turn back-tuck) and 16.60–17.00. Target (C3 §4.1): R7 11.25–12.25 (one turn) and R12 17.00–17.50 (0.25 turn). Plus the M3 clip window 10.25–643/60 (torso yaw 314°).
8. `timeScale` per R-52; `grade` = C4 §9 `grade`; `light = {}`.
9. Strict validation is not run until steps 9–14 fill the children (draft mode until G1 values are written).

**8. Composer `RS.SpiderCombat.SpiderChoreography323`** (C7 §3 exactly, plus these reconciled rules):
1. Public API C7 §3.1, plus `C.Witness(actor, name or {part, off}, τ)` (R-47).
2. Two-pass evaluation per τ, with one cached evaluation shared by `C.Spider`/`C.Target`.
3. Clip loaders C7 §3.2 (reuse the game decoders; hemisphere flips at decode; clip impact metadata from `Anim323` IMPACT and the `SpiderMotion316` header); non-loops hold the last frame through blendOut; loop-seam check at load.
4. τ map B3 (constant rate, R-07).
5. Train integrator B2 (closed-form segment distances).
6. Root evaluators C7 §3.5, with `impulse` (R-29: position continuity only, at the seven listed instants), key `vel`, clamped Catmull–Rom tangents at root-height extrema, and `transfer` with velocity.
7. Layers C7 §3.6 (squad for held keys; noise ≤ 2°; weights 0–1).
8. Constraints C7 §3.7, with the plant tuck solve (R-31), the look root share before plants and forced to 0 during strikes and hands (R-32), the `offSpace = "train"` witness (C-09), residuals reported, never hidden.
9. Target scale per C3 §6.2 rules 1–6 (R-26).
10. Camera rigs C7 §3.9 with R-71's extensions; shake = local copy of `CinematicMath101.shake` with roll 0 and per-impulse `dir` (R-41); trauma from current + previous shot (R-42); flags `{shake, reduced}` per R-40; drift is path.
11. Allocation-free hot path (C7 §3.10).
12. Keep under 200 top-level locals (helper tables Q, E, Seg, Lay, Con, Cam).

**9. Validator and harness.**
1. `C.Validate(spec, mode)`: C7 §2.10's rules 1–14 plus R-73's additions and the impulse whitelist.
2. Self-test: the shipped spec passes; `events.contact = 17.01` fails rule 3; a 1-frame root gap fails rule 6.
3. Harness `SS.SpiderUltPreview323` (C7 §7) with the commands `setup`, `step`, `run` (dt patterns, R-72), `validate`, `probe`, `export`, `interrupt`, `lease`, `fallback`, `legacy319` and implicit `teardown`.
4. `FX:Webs()`, `FX:Stats()`, the Studio-only `SpiderQA323` summary line and timecode, and `SpiderQA323FX`.
5. Checkpoint: validator self-test green; the train self-check (Z0 487.508, zNose(24.95) = −398.5); `legacy319` at 30 Hz reproduces 81/29/16 (worst 178.70° Right Hip at 12.033); C8's known-bad controls fail and its known-good controls pass. Give every layer row a one-line purpose comment.

**10. Stage `RS.SpiderCombat.SpiderStage323`** (C7 §4; values B8):
- city placed as 319 (Offset convention, `Role`); track (126) and three cars from the templates;
- `Stage:Train(τ)` with one `workspace:BulkMoveTo(..., FireCFrameChanged)` on reused arrays;
- readiness (city complete, part counts 126/10, fetch statuses not Loading/None);
- stand-ins (body 8.0 × roofH × 22.4 grey (165,168,172), stripe 8.1 × 1.6 × 22.4 (90,94,100) at 3.3, undercarriage 7.36 × 2.4 × 22.4; beam 5.12 × 7.36 × 1305 Concrete, top 48, z −400…905);
- Lighting save/restore of the 13 properties (if the arena changed during the scene, restore only what was created or parked: L01-0086);
- other players hidden through LocalTransparencyModifier, with CharacterAdded and PlayerAdded hooks;
- placed parts Anchored, CanCollide false, CanTouch false, CanQuery true, Locked.

**11. Camera-only pass** (mannequin doubles standing on the roof):
1. Paste C1 §7 with the B5 edits.
2. Run all 22 shots and export each key moment (C8 §3.2 frames) to offline stills.
3. Checkpoint: QA-CAM-01…09 pass. Geography and screen direction are reviewed **before any animation**. Act on S04 per R-39 if needed. Log clearance moves (C1 §1.6: slide along the view axis, keep aim and FOV).

**12. Act II bodies (5.25–17.55).**
1. Paste C3 §8 (target-only poses, `actors.target`, slides) and the Act II parts of C2 §10 (`poses`, `actors.spider` root keys 5.25–17.30, body layers 5.30–17.35, cons), unchanged except the placeholders (R-33).
2. Every number comes from the §10 and §8 data blocks, never from C2's §4 prose (R-21).
3. Check the strike phases (C2 §4.6/§9): jab anticipation 9.25–9.3333 with contact 9.40; cross 9.65–9.70; heel anticipation 9.95–10.25, spin 10.25–10.40 with the extension in the last 4 frames, hold 2, recovery to 643/60; uppercut crouch 10.95–11.15, strike 11.15–11.25, hold 2; kick anticipation 16.30–16.60, extension 16.8833–17.00, hold 3, recovery to 17.30.
4. Run with effects off. Checkpoint: QA-ANI-01…18 for 5.35–17.55 at s = 1, then at 0.8, 1.3 and 1.6 (and 2.0 clamping to 1.6); contact stills C-09…C-25.

**13. Act I bodies (0–5.35).**
1. Paste C2 §10's Act I root segments, layers and cons.
2. Edit the W-A `hand` constraint position to (18.0, 128, 300).
3. Recompute the R05 orientation keys (4.4667–4.85) with up = unit(A − root) for the new anchor (about 3° of change), keeping the squaring at 4.90.
4. Assert in the harness that the hand-to-anchor distance never grows (≤ 0.01/frame) and shortens ≤ 12 %.
5. Checkpoint: the swing solver log (step 6); QA-ANI on 0–5.35 (catch rotation ≤ 20°/frame; the 4.90–5.10 flip is a declared spin); swan, swing and landing stills.

**14. Act III bodies (17.55–28.50).**
1. Paste C2 §10's Act III parts and C3's lying, pinned and cocooned target.
2. Substitute `sp()` with the measured SP.
3. Checkpoint: QA-ANI on 17.55–28.5; the C-30 slide 0.4 ± 15 %; brace, stop and final-image stills.

**15. Eclipse review loop (R-02; owner tool rule).** For each library pose, in order of risk (`PERCH_CROUCH`, `THREE_POINT_LAND`, `HEEL_CHAMBER`, `FLYING_KICK_EXT`, `HANG_ONE_HAND`, `TS_BRACE`/`TS_STRAIN`, `SLUMP`, then the rest, and the target's `GUARD_HIGH`/`GUARD_MID`/`T_LAND_CROUCH`):
1. Build a KeyframeSequence from the spec values on a dressed R6 double in Edit.
2. Review it in Eclipse against its receipt (C2 §3, C6 index), three views plus its shot camera.
3. If it needs a change, edit in Eclipse and import back with `pose = C0rot · Transform · C0rot⁻¹`, Pose In/Out swapped and Cubic read as CubicV2.
4. Re-run the reach and plant checks and step 12–14's probes for the affected window.
5. Log every changed joint value.

Delete the KeyframeSequences after import. **Never publish an Animation asset.** If the owner answered D2 "no", skip this step.

**16. Webs, effects and light.**
1. Paste C4 §9 (`webs`, `LAYERS`, `PRESETS`, `fx`, `timeScale`, `grade`, `light`) with the B7 edits.
2. **VFX Forge preset step (R-02):** author and preview each PRESET in Forge in Edit, using only the bank textures. Type the resulting property values into `SpiderFX323U.PRESETS`, keeping C4's counts, lifetimes and colours as limits. Do not ship Forge modules.
3. Build `SpiderFX323U` (C7 §6) with:
   - τ cue windows (prev, cur], LATE 0.25, rewind re-arm;
   - train-space carriers (T), world-shed (W), city and body spaces (C4 §1.4);
   - bursts that capture their anchor once;
   - `fit` sizing (R-53);
   - the ribbons (R-47);
   - the cab-corner wrap behind the `SpiderWebs316` hash guard (R-48);
   - the cap watchdog re-fire;
   - `W.Step(0)` at the end of `Update`;
   - `Destroy` that kills only its own handles and never calls `W.clear()`.
4. Lights, flash, grade and tiers per B8.
5. Phase C confirms the three strand-rendering facts offline (R-57) and logs them.
6. Checkpoint: QA-WEB-01…05, QA-VFX-01…06 (30/60/144/irregular), effects-on stills, the readability probe (flare ≤ 0.45·H, behind the contact).

**17. Audio.**
1. Back up `CinemaCues264` (done in step 3).
2. Add the named-gap line inside `B`.
3. Paste C5 §8.2 with the B9 edits immediately before `return Q`.
4. Run C5 §8.3: set `SpiderVO_DLG01 = "rbxassetid://77175360359742"` and `SpiderVO_DLG04 = "rbxassetid://111000855586601"` on `RS.SpiderCombat`, only if absent, and log before and after.
5. Run the harness with audio on. Checkpoint: no `CinemaAudio264` warning; QA-AUD-01…04; all 40 ids report loaded.
6. The listening pass (C5 §7.6: ±6 dB per row, ±10 % speed and same-family swaps allowed; every change logged).

**18. Director `RS.SpiderCombat.SpiderDirector323`** (C7 §5 exactly, plus):
1. Top level never yields. Requires only `CinematicActors104`, the composer, stage, FX, `CinematicMath101` and `UltimateConfig101`.
2. Preload `Spider255Assets`, `Spider323Assets` **and the 40 audio ids** at module load (R-65). Warm-up only for Spider-Man clients.
3. `new`:
   - bystanders return a no-op;
   - Duration ≠ 28.5 → `Fallback319(payload, false)`;
   - spec invalid → `Fallback319(payload, true)` with `remapT` (t ≤ 17: t·16.3/17; else 16.3 + (t − 17)·9.7/11.5);
   - lease, stage, actors folder, both doubles, `C.Bind`, dress (head under the mask; lights B8), FX, UI;
   - audio `pcall(CinemaAudio264.Attach, self, C.AudioView, CinemaCues264.Spider323)`;
   - watchdog at 28.5 + 4.
4. Lease per brief §9.7, but **restore without writing the 0.00 CFrame** (R-44). A lost lease → `Destroy`, which restores everything except the camera.
5. `_update` order C7 §5.5 (inside pcall; MicroProfiler label).
6. Readiness: black over [0, 0.30); `readyT` = the first t ≥ 0.30 with the stage ready and preloaded, else 1.00; fade 0.20 s. End: COVER 28.00, black by 28.30, `_restore` at 28.30, fade up to 28.50 (R-05).
7. D1: on the first `Update`, prune `C.Subtitles` rows that started more than 0.25 s before it. Flags are read live each frame (`ReducedFlashes`, `HitFlash`, `CameraShake`, `Subtitles`, `EffectsQuality`, `GuiService.ReducedMotionEnabled`).
8. `_restore` in reverse order, idempotent: connections, FX, target and Spider-Man doubles, actors folder, post effects, stage, UI, lease.
9. Reason codes printed once: `update_error`, `setup_failed`, `spec_invalid`, `lease_lost`, `stage_train_missing`, `stage_city_missing`, `web_cap_refire`, `web_wrap_unavailable`.

**19. Game edits** (Edit mode, exact-string `Source` replacement, in this order; C7 §9.3 text exactly):
1. The VO attributes (step 17).
2. `CinemaCues264` (step 17).
3. `AssetStreaming310`: line 25 `SpiderMan={"Spider255Assets"},` → `SpiderMan={"Spider255Assets","Spider323Assets"},`; line 45 → `SpiderMan={"SpiderData323","SpiderData319","SpiderData316","Spider255Data","SpiderData197"},`.
4. `UltimateConfig101`: insert C7 §9.3's `-- 323` block after line 480 (the `end` of the 319 block, before `-- 314: Sukuna`), with the `Spider323` kill-switch attribute check (R-70).
5. `UltimateClient101` lines 70–71 → `-- 323: "The Last Train" (319, 316, then 255 kept as fallbacks)` / `SpiderMan={"SpiderDirector323","SpiderDirector319","SpiderDirector316","SpiderDirector255","SpiderDirector197"},`.

After each edit: re-read `Source`, check bytes and FNV against the staged manifest, run a `loadstring` compile check, then QA-CON-01/03/04, `QAUlt188("SpiderMan", "SpiderDirector323")` OK, and one `validate` + `run` session. Kill switch: `Spider323 = false` on `UltimateConfig101`. Full revert: restore the four `_pre323s` backups (and the streaming list with them).

**20. Full QA (C8 §2–§5, Edit).** Run every B10 test at s = 1, the motion and contact tests at 0.8/1.3/1.6/2.0, and the three costume extremes at 1.0 (cape, bulky armour, held weapon: report prop overlaps, never hide props). Then:
- the fps patterns;
- interrupts at 3.0, 12.0, 16.98, 17.02 and 24.0;
- lease, fallback and missing assets;
- two back-to-back runs;
- QA-ACC-01…08 (`ReducedFlashes`, `HitFlash` false, `CameraShake` false with the drift staying, `Subtitles` false, Low, `VoiceLines` ignored, aspects, muted).

Save each probe's JSON to `04 Characters and Pop Culture/SMASH Roster/Media/Spider 323/08 QA reports/`. A failure is fixed at its first failing stage (spec → composer → posed double → camera → capture) and re-run. **Not run is not pass.**

**21. Visual review (QA-VIS).**
- Effects-off at normal speed from the shot cameras: every shot delivers its Information line.
- Stills at every contact, the swan, the brace, the stop and the final image, beside their receipts (50 % overlays where a frame receipt exists).
- 10 fps filmstrips per act (plus 24.95).
- An actors-hidden pass, a muted pass, a 4:3 pass and a greyscale fan pass.
- Slate on every capture (shot, t, τ, FOV, build step, scale).

**22. The owner's Play sessions** (C8 §6; the owner presses the keys, no agent starts Play):
- Before Play, the lead sets `SpiderQA323 = true` and checks that at least 8 GB of memory is free.
- **Session A:** cold run on a bot; a fully zoomed-in run; Esc at about 6 s; a second T at about 12 s; reset mid-hang at about 14 s; a third run after respawn.
- **Session B:** `SpiderQA323FX = false`; optionally a 4:3 emulator.
- **Session C:** REDUCED FLASHES on, CAMERA SHAKE off, VOICE SUBTITLES off.
- Optional sessions D–F only as C8 §6 says.
- After each session, read the Output only once Play has stopped. Clear `SpiderQA323`/`SpiderQA323FX` before the owner saves.

**23. Close-out.**
1. Evidence pack in `04 Characters and Pop Culture/SMASH Roster/Media/Spider 323/` (C8 §7 layout).
2. `build log.md` complete: every measured value, deviation (before/after/reason) and gate result.
3. A `spider-323-ult` section in `04 Characters and Pop Culture/SMASH Roster/Spider-Man.md`, with the voice lines described as owner-made ElevenLabs speech (R-83).
4. One line in `99 Vault Administration/History/Timeline.md`.
5. The final owner report: **FIXED • IMPROVED • TESTED • FOUND • NEXT**, saying what was verified statically, in Edit and in Play, and what was not verified at all.
6. End with: **"Press Ctrl+S, then Publish."** Never save or publish yourself.

## Part D — Source map (where each pasted block comes from)

| Block | Source | Edits |
|---|---|---|
| `camera` child | C1 §7 | B5 |
| `poses` child | C2 §10 `poses` + C3 §8 `TARGET_POSES` | Eclipse loop changes only (step 15) |
| `spider` child | C2 §10 `actors.spider` (includes C3's strike constraints) | W-A hand position (step 13); placeholders; R05 orientation recompute |
| `target` child | C3 §8 `actors.target` | placeholders |
| `webs`, `fx`, `timeScale`, `grade`, `light` | C4 §9 | B7 |
| PRESETS / LAYERS | C4 §9, with values authored in Forge (step 16) | — |
| `Q.Spider323` + gap line | C5 §8.1–8.2 | B9 |
| VO attribute lines | C5 §8.3 | — |
| Module specs | C7 §1–§7 | Steps 8–10, 16, 18 |
| Asset copy | C7 §8.2 | Step 4 |
| Game edit lines | C7 §9.3 | Step 19 |
| Probes and Play checklist | C8 §2–§6 | B10, step 20 |
