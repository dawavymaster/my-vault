---
title: "Spider-Man Ultimate 323 — 06 Build log"
tags: [spider-man, ultimate, cutscene, build-log, phase-c, update-323]
date: 2026-10-24
status: built-in-edit, pass-3-all-sizes, awaiting-owner-play
---

# 06 Build log — WEB OF MANHATTAN (323) "The Last Train"

Related: [05 Build sheet](05%20Build%20sheet.md) · [04 Reconciliation](04%20Reconciliation.md) · [C7](chapters/C7%20Technical%20implementation%20and%20data.md) · [C8](chapters/C8%20QA%20and%20acceptance.md) · [Spider-Man](../Spider-Man.md)

**Date:** 2026-10-23, Phase C. Studio was in Edit for every call; no agent started Play. Nothing was saved, published or uploaded.

**Completion level:** *integrated in Edit*: modules installed and wired, the config, client, cues and streaming edits are applied, and the Edit harness ran the full cut. **Not Play-verified. Not visually reviewed:** the owner rule allows no Studio captures held open between calls, and no offline renders were made.

**Evidence:**
- QA JSON: `04 Characters and Pop Culture/SMASH Roster/Media/Spider 323/08 QA reports/2026-10-23 full-suite s1.0.json`.
- Staged sources: `RobloxGames/Pending323/spider323/`.
  - `src/`: every module.
  - `src/data/`: the spec; `_editlog.txt` lists all 70 data edits.
  - `tools/gen_data.py`: the reproducible data build.
  - `manifest_edits.json`.
- Before and after sources of the four edited scripts: `RobloxGames/StudioBackups323s/`.

Lead instructions that override the build sheet: backups are named `_pre324d` (not `_pre323s`); this log is `06 Build log.md` (not `build log.md`); there are no held-open preview captures; the voice is ON; hit-stops are at 60 fps; Eclipse and Forge are used for authoring only; the ~1 s slow motion stays.

---

# Pass 3 — every target size (2026-10-24)

**Owner decision (verbatim):** "Yes, make the Spider-Man cutscene work for the biggest targets too (scale 2.0), and clean up the small pops at other sizes."

Same rules: Edit only, nothing saved, published or uploaded, the animation agent's files untouched.

**Owner override of C7 §3.8 / C3 §6.2-1:** the composer's target-scale cap is now **0.8–2.65** (was 0.8–1.6). The roster's largest bodies:
- the giant abilities (`ExpansionRuntime089` `R.Scale`) clamp at 2.65;
- Patient Zero (`SurvivalConfig153` FinalBoss) is 2.3, the Plague Colossus 1.75;
- Godzilla's base is 1.55, and Hulk is 1.28 (1.54 in Gamma Rage).

Evidence: `08 QA reports/2026-10-24 pass3 final suite all scales.json`, `… pass3 lifecycle.json`, `… pass3 fps.json`.

## Before and after, per scale (Edit harness, real config, 60 Hz, whole cut)

"Pops" are frames over 30°/frame outside the three declared hit snaps; "snap > 45" counts frames inside those snaps over 45°.

| Scale | Spider-Man pops (snap > 45) | Target pops | Plants | Contacts |
|---|---|---|---|---|
| 0.8 | 0 (0) → **0 (0)** | 4 → **0** | 46/48 → **50/50** | 7/7 → **7/7** |
| 1.0 | 0 (0) → **0 (0)** | 0 → **0** | 48/48 → **48/48** | 7/7 → **7/7** |
| 1.3 | 4 (2) → **0 (0)** | 0 → **0** | 47/48 → **51/51** | 7/7 → **7/7** |
| 1.6 | 4 (3) → **0 (0)** | 0 → **0** | 47/48 → **51/51** | 7/7 → **7/7** |
| 2.0 | 4 (3) → **0 (0)** | 1 → **0** | 34/48 → **50/50** | 4/7 (C-09, C-10, C-11 fail) → **7/7** |
| 2.3 (new) | — → 0 (0) | — → 0 | — → 50/50 | — → 4/7 (C-09, C-14, C-25 fail) |
| 2.65 (new) | — → 0 (1) | — → 0 | — → 50/50 | — → 4/7 (C-09, C-14, C-25 fail) |

- Worst frame at every scale: Spider-Man 29.8° (RootJoint 10.30), target 29.4° (Right Shoulder 10.467).
- The plant count differs per scale because a step-in or the 0.8 hop cuts a plant window in two (declared, below).

**Contacts at the five tested scales** (lowest gap; all pass):

| Contact | 0.8 | 1.0 | 1.3 | 1.6 | 2.0 |
|---|---|---|---|---|---|
| C-09 | 0.543 | 0.502 | 0.447 | 0.550 | 0.558 |
| C-10 | −0.255 | −0.076 | −0.159 | −0.188 | −0.071 |
| C-11 | 0.083 | 0.025 | 0.065 | 0.051 | 0.017 |
| C-12 | 0.005 | −0.140 | −0.183 | −0.143 | −0.165 |
| C-13 | −0.229 | −0.083 | 0.058 | 0.061 | 0.039 |
| C-14 | 0.167 | 0.197 | 0.223 | 0.242 | 0.242 |
| C-25 | 0.060 | 0.009 | 0.062 | 0.062 | −0.176 |

## FIXED

- **Spider-Man's pops at 1.3–2.0** (the heel one frame before its window, the jab and uppercut snaps over 45°, and the W-P and twin-yank hand releases). Causes and fixes:
  - **The strike constraint pulled the limb toward the receiver mid-swing.** It blended toward "pointing at the target now", so a large correction landed on the authored swing's fastest frames. Now every strike, and every synthetic guard, applies the contact frame's joint correction on top of the authored blow, grown and released by the bell. The limb never pulls mid-swing and never chases the receiver's reaction. Every hold sits inside a hit-stop, so the held contact does not move.
  - **Strike targets on the guarding arm** now use the point of that arm nearest to his natural blow end (as the torso receivers already did). That point is held in the train, so his fist does not chase a guard that is still coming down.
  - **Hands on the target's body** (W-P, twin yank, pin) take the point of that part nearest to his natural hand at the start of the grab.
  - **The giant blocks low (C3 §6.4):** when the guarding arm cannot come down to his blow, the target crouches by the height still missing (C-10 −0.43, C-11 −0.30, C-12 −1.44 at 2.0).
- **The target's hammer release at 0.8** (36–41°): the hold re-aimed the fists at Spider-Man's recoiling shoulder. The frozen contact correction fixes it.
- **The 0.8 hook** (32°): the hook needed a 105° re-aim. The C-09 search now scores the hook's re-aim (C3 rule 5: arm ≤ 50° at the pass) and tries C3's leaping-hook lift. It picks lift +0.90, which is C3's own 0.8 solution.
- **The 0.8 landing** (31° legs at 12.28): a smaller body's stance now narrows in z about its root (rule 1, "target offsets scale"). Larger bodies keep the authored stride, which their longer legs reach.
- **Guards** come down over up to 0.3 s before the blow and go back over up to 0.3 s after, bounded by the neighbouring strikes and guards on the same arm (2.0 guard pop at 9.37).
- **The two drifting plants at 0.8.** The hop is required: C3 §6.3 solves C-09 at 0.8 as "a leaping hook (a hop of 0.9)". It now reads as intended:
  - the body rises 0.90 over 8.84–9.05 and lands by 9.35;
  - both feet leave their plants for the hop and re-plant at the new stance;
  - the hop is declared to the probes (`C.Steps`) like a slide.
- **Plants at 1.3–2.0.** Plants now follow the shell shift; they no longer hold the shift of their start.
  - Inside a shift ramp the planted foot **steps**: it moves with the body and rises 0.12 × s at mid-ramp. This is C3 rule 4's step-in, declared in `C.Steps`.
  - Ramps take 0.12 s per stud (0.1–0.4 s), starting after the previous contact and its hold.
  - A lift or crouch eases in separately, over 0.4 s per stud, finishing 3 frames before its contact.
- **Foot-lock cap** scales with the body (1.0 × s): the 1.3 pivot plant was capped.
- **Scale 2.0 contacts:**
  - the step-in and lift ranges grow with the body (z ±1.0 × s for his blows and ±2.0 × s for the target's own; lift ±s);
  - the C-09 search range grows the same way.
- **0.8 uppercut follow-through** (C-13 −0.30): Spider-Man's crouch into the uppercut is 0.6 at 0.8, not C3's 0.45. At 0.45 the follow-through carried his fists into the smaller head (deviation, logged).

## IMPROVED

- **Data** (`gen_data.py`, 159 edits in total, 2 in this pass): the target's 14.90–15.40 look blends over 0.10 (Neck 30.3° at 2.0); the target's 15.25 pivot plant releases over 0.10.
- **Removed:** pass 2's strike-window scaling (no longer needed) and the 0.06 → 0.10 stand-off experiment (it broke C-13 at 1.3+).
- **Harness:** the plant probe cuts the composer's declared step-ins and hops out of plant windows, as it does slides. The diagnostics `diag_pops`, `diag_plants` and `diag_scales` take a target scale.

## TESTED (pass 3, final code)

- The table above: steps, contacts and plants at 0.8, 1.0, 1.3, 1.6, 2.0, 2.3 and 2.65.
- Validator pass at every scale.
- Camera: cuts exact, 0 aim / 0 position / 0 west frames at every scale except 2.65 (1 aim step).
- Lifecycle:
  - interrupts at 3, 12, 16.98, 17.02 and 24 (and at 12 with a 2.0 target) all pass;
  - lease pass;
  - two runs identical (10 lines, 1 light, 25 bursts, 262 particles);
  - missing assets play through;
  - census empty after every session.
- QA-FPS-01: 0 mismatches except the known opening fade at 1.1667.
- Timing at s = 1.0, three runs: director 0.27–0.29 ms average, 0.44–0.48 ms p95. Worst frame 1.57 ms (at 7.633), 1.48 ms (at 13.017) and 3.68 ms (at 25.617, the cocoon frame) (FOUND 2). Composer 0.063–0.076 ms average.

## FOUND

1. **2.3 and 2.65 (Patient Zero and the giant abilities):** motion is clean and all plants pass, but three contacts fail.
   - C-09: the near miss is 0.330 at 2.3 and 0.126 at 2.65 (target 0.35–0.65).
   - C-14: the second fist is 0.325 at 2.3 and 0.70 at 2.65 (±0.3). The two wide fists cannot both meet his shoulders; C3's outward witness rule (±(1.25 + 0.6(s − 1))) would move them off his torso, which C8 measures.
   - C-25: the flying kick's soles pass 0.5–1.0 into the giant chest before contact (16.90–16.94).
   - At 2.65: one Spider-Man frame over 45° inside a declared hit snap, and one camera aim step.
   - Next: solve C-25's approach against the giant chest, and a C3 decision on the C-14 receivers.
2. **Director worst frame** varies with the host. The animation agent was working in Studio at the same time, and two long Edit calls failed with "Target is not reachable", so the calls were split. The recurring top frame is still the cocoon in `SpiderWebs316` (pass 2, FOUND 2).
3. **`new()`** is 53–103 ms in the harness: the spec load is 23–35 ms (once per server in Play), and the bind is 11–22 ms at s = 1 and 30–52 ms at other scales (the shell solve and the C-09 search). The budget is 60 ms. Measure in Play; if needed, cache the solved shifts per scale bucket.
4. **Root accelerations (QA-ANI-04 method)** for the target rise at non-default scales (11–20 at 0.8–2.65, against 8 at 1.0) because of the step-in and crouch ramps. C8 does not judge them.
5. **Shrink abilities reach 0.38.** The composer's floor stays 0.8, so a shrunken target is posed as 0.8. Not asked for; flagged.

## NEXT

1. The owner's Play session (checklist at the end). Add a run against a scaled target (a Brute 1.38 or the Plague Colossus 1.75 in Survival, or a giant ability) and watch the hook, the low block, the step-ins and the 0.8 hop.
2. The 2.3–2.65 contacts (FOUND 1).

---

# Pass 2 — fluid motion (2026-10-24)

The lead's brief: the owner asked for "fluid", so no pops (0 frames over 30°/frame except declared C2/C3 hits), every plant inside C8's tolerance, the director spike under budget if it is ours, the full C8 suite re-run with contacts passing at every target scale. Same rules as pass 1: Edit only, nothing saved, published or uploaded, protected modules untouched.

**Pass-2 evidence** (`04 Characters and Pop Culture/SMASH Roster/Media/Spider 323/08 QA reports/`):
- `2026-10-24 final suite all scales.json`: steps, contacts and plants at 1.0 / 0.8 / 1.3 / 1.6 / 2.0, with validate, camera and run at 1.0, plus fingerprints;
- `2026-10-24 lifecycle and fps round2.json`: interrupts, lease, two runs, missing assets, QA-FPS-01;
- earlier pass-2 rounds: `full-suite s1.0 round2`, `lifecycle round2`, `fps round2`, `scales round2`.

## Before and after (s = 1.0, real config, Edit harness, 60 Hz, 1,711 frames)

| Measure | Pass 1 end | Pass 2 end |
|---|---|---|
| Spider-Man frames over 30° / 45° / 60° | 34 / 4 / 0 | **0 / 0 / 0** |
| Spider-Man worst frame | 50.5° (Right Shoulder 10.833) | 29.8° (RootJoint 10.30) |
| Spider-Man snap45 / longest snap run / root20 / jitter | 2 / 2 / 2 / 13 | 0 / 3 / 0 / 10 |
| Target frames over 30° / 45° / 60° | 19 / 8 / 0 | **0 / 0 / 0** |
| Target worst frame | 50.6° (Neck 13.00) | 29.85° (Left Shoulder 13.017) |
| Plant windows inside C8 tolerance | 21 / 47 (worst 0.86) | **48 / 48** |
| Contacts (7) | pass | pass |
| Camera: cuts / aim steps > 6° / position steps > 2.5 | 22 exact / 0 / 0 | 22 exact / 0 / 0 |
| Director worst frame | 3.39 ms | 1.32–1.73 ms (see FOUND 2) |
| Director average / p95 | 0.30 / 0.54 ms | 0.29–0.34 / 0.49–0.59 ms |
| Composer average | 0.046 ms | 0.065–0.074 ms |

The plant count is 48, not 47: the push-off's sole plant now hands over to a separate toe plant (both are checked).

## FIXED

- **Every pop at s = 1.0**, including the lead's windows (2.7 push-off, 4.9 swing release, 11.2 uppercut, 12.9–13.2 hammer and landing, 19.95 zip). Causes, fixed in the authored keys and curves or in the composer maths (no runtime smoothing):
  - push-off: the arms and the leg start their throw at the 2.50 / 2.65 keys, the take-off yaw is linear, and the sole → toe plant is a hard handover (two aims crossfading on one leg popped);
  - swing release: the W-A aim ramps in over 4.15–4.25 and fades over 4.80–4.90; FLIP_TUCK eases smooth3 with hold 1;
  - W-P yank: the yank layer runs 10.80–11.00 (yank at 10.9667, smooth3) and its aim fades over 10.8167–10.9667;
  - fight: M3 plays at speed 0.5 over 10.4667–10.6667; the C-12 strike window is 0.20 (t1 10.70); the uppercut window is 0.12 and the M4 clip blends in over 0.10;
  - hang to vault: the hang layer hands over to the vault layer directly (blending two override layers through the rest pose gave 89° at 14.80); the 14.80 root key is yaw 45 / x 4.80, the 14.90 key x 4.94; W-V ramps over 14.4333–14.55; Climb weight 0.3, blendIn 0.08; the C-20 plants are 14.75–14.85 and 14.85–14.9667;
  - run and hurdle: BACK_TUCK, LAND_LOW, the run steps and KICK_TUCK ease smooth3; the hurdle layer starts at 1186/60 (blendIn 0.15); the run clip blends out over 0.15; the hurdle key is linear;
  - zip: the zip keys carry the arms inline (right forward, left back); the Zip clip is masked to Root and Neck; the W-Z aim runs 1192/60 → 1198/60 and releases over 20.2167–20.30; the pin aim runs 20.0167 → 20.2667;
  - looks: blends of 0.10–0.20 on every look; LOOK_BACK is Root Y 10, Neck Y 57; the 26.10 look has no root share;
  - target: guard blendOut 0.10 (t1 10.50); Medium1 and BlockBreak blend in over 0.10, Heavy1 over 0.06; the launch plants end at 11.30 (blendOut 0.05); the landing plants at 12.25 and 13.20 blend in over 0.05; T_LANDPREP at 728/60 and the hammer → landprep at 13.10 are linear; the C-14 strikes have window 0.30 (12.7167–13.30); KICKED runs 16.30–17.05; Middle plays at speed 0.65; T_FLIGHT runs 17.05–17.45; the pivot plant at 15.25–15.75 blends out over 0.06; the 9.25–11.20 look blends out over 0.10.
- **Composer defects behind the pops:**
  - squad: inner slerps without the shortest-path flip, with hemisphere-aligned control points (the 160–179° flips);
  - tuck solve: the sign-aware root, both ways in [0, 2];
  - a strike's release used to re-aim at the receiver's reaction and could flip axes; it now keeps the correction it had at the end of the hold and fades it with the bell;
  - the look and the look's root share now fade their yaw to 0 for a target behind the head (135–180°) or straight above or below. The earlier "keep the layer's side" rule had a built-in jump at 135° (80° at 14.10 for targets of scale 1.3 and above).
- **Foot drift** (all 48 windows at s = 1.0). New foot lock in the composer, as C2/C7 describe (R-31):
  - when a planted rigid leg cannot reach its point, the root is lowered along the support's up axis until it can (`rootReach`; cap 1.0 stud);
  - the drop at each plant's edges is precomputed at compile and eased over 0.15 s (a live drop gave root accelerations of up to 42 frames over 400 studs/s²);
  - a handover plant takes its point from the solved foot of the plant before it.
- **Director spike (ours).** The 3.39 ms frame at 28.317 was the director's own lease check: after `_release` cleared the lease attribute, the next `_update` read it as lost and ran the full `Destroy` (full teardown and an early GUI destroy) in one frame. Fixed:
  - `_update` goes straight to the end cover once restored;
  - `_restore` restores what is visible at once (reveal, map, hidden parts, lease) and queues the rest;
  - a time-budgeted `_flush` (0.8 ms per frame) destroys the queue over the end-cover frames; `FX:TeardownSteps` splits the FX teardown into small steps;
  - `Stage:_unhide()` restores the players' `LocalTransparencyModifier` separately from the destroy.
  - Result: 0 `lease_lost` warnings; the end-cover frames take 0.9–1.27 ms.

## IMPROVED

- **Target scales (C3 §6.2).** The composer now implements:
  - rule 1: x and y scale about the car centreline and the roof for train-space roots and plants;
  - rule 2: for Spider-Man's blows, a synthetic guard aims the target's guarding forearm at the point where his blow naturally lands (held in the train), and torso receivers take the surface point nearest to his blow;
  - rule 3: an iterative shell shift along z, solved on the full evaluation, three passes per contact;
  - rule 5: for the target's own blows, a lift when z alone cannot reach; plants release while lifted;
  - the C-09 near-miss search for a 0.5-stud lowest gap, preferring no hop;
  - plants keep the shift of their start (no slide inside a plant); hard plant releases (blendOut 0) release over up to 3 frames after their authored end when the target is scaled, so the leg does not snap;
  - Spider-Man's strike ramps lengthen with the scale, bounded by each constraint's window.
- **Contacts at every scale.** C-09 now passes at 0.8, 1.3 and 1.6 (pass 1: 0.966, −0.194, −0.347, all failing).

| Contact | 0.8 | 1.0 | 1.3 | 1.6 | 2.0 (clamped to 1.6) |
|---|---|---|---|---|---|
| C-09 | 0.460 | 0.466 | 0.462 | 0.516 | **−0.033 fail** |
| C-10 | −0.079 | −0.060 | 0.003 | 0.008 | **−0.312 fail** |
| C-11 | 0.023 | 0.025 | −0.008 | −0.030 | **−0.410 fail** |
| C-12 | −0.010 | −0.068 | −0.028 | 0.010 | −0.188 |
| C-13 | −0.297 | −0.083 | 0.058 | 0.061 | −0.139 |
| C-14 | 0.081 | 0.193 | 0.242 | 0.248 | 0.086 |
| C-25 | 0.061 | 0.009 | 0.062 | 0.058 | −0.138 |

Values are each contact's lowest gap as the probe reports it; "fail" is the probe's own verdict.

- **Motion at other scales:**

| Scale | Spider-Man f30 / f45 (worst) | Target f30 / f45 (worst) | Plants |
|---|---|---|---|
| 0.8 | 0 / 0 | 4 / 0 (40.6°, Left Shoulder 13.017) | 46 / 48 |
| 1.3 | 4 / 0 (31.7°, Right Hip 10.30) | 0 / 0 | 47 / 48 |
| 1.6 | 4 / 0 (37.0°, Right Hip 10.30) | 0 / 0 | 47 / 48 |
| 2.0 | 4 / 0 (41.2°, Right Hip 10.30) | 1 / 0 (30.5°, Right Hip 17.1) | 34 / 48 |

Mid-pass these were 5–7 Spider-Man frames with an 80° neck flip at 1.3–2.0, and 8 target frames (worst 51°) at 0.8.

## TESTED (pass 2, Edit harness)

- **Validator** pass: strict on the shipped spec; the 17.01 contact control fails on rule 3; the 1-frame target root gap control fails on rule 6. 12 rule-7 velocity warnings (unchanged).
- **QA-ANI-01 / 02 / 03 / 16** (`steps`): table above. QA-ANI-02 pass: no frame inside the declared hit snaps exceeds 45° (snap45 0), the longest snap run is 3 frames.
- **QA-ANI-05** (`plants`): 48 / 48 at s = 1.0. The probe also accepts the plant's declared witness as a legal pivot (the toe-off plant pivots on the toe, which is not one of C8's five witnesses).
- **QA-ANI-10 / 11** (contacts): table above. All seven pass at 0.8–1.6.
- **QA-CAM-01 / 02 / 03 / 06**: pass, unchanged (22 cuts exact, 0 aim steps, 0 position steps, 0 west-looking frames).
- **QA-LIF-01–06** pass with the final code: interrupts at 3.0, 12.0, 16.98, 17.02 and 24.0 restore Lighting and leave nothing (0 objects, 0 lines, `Cinematic101Active` false); a foreign lease kills the director and leaves the camera untouched; two back-to-back runs give identical counts (10 lines, 1 light, 25 bursts, 262 particles); with `Spider323Assets` missing the stand-ins play through. Census diff empty after every session.
- **QA-FPS-01 / QA-VFX-03**: 0 mismatches in 7.8–9.4, 9.4–14.6, 14.6–16.0, 16.0–18.0 and 20.5–25.5; 1 in 0.2–5.4 (the opening fade at 1.1667, by design, as in pass 1).
- **Timing** (seven full runs on the final code): director average 0.29–0.34 ms, p95 0.49–0.59 ms, worst 1.32–1.73 ms in six runs and 2.68 ms in one; composer average 0.065–0.074 ms; web step 0.035 ms average.
- **Leftovers:** none in ServerStorage, Workspace, StarterGui, Lighting or ReplicatedStorage; `_G.QAPlayer188` is nil; `SpiderQA323` and `SpiderQA323FX` are not set.

### Declared hit snaps (kept; C2/C3 mark each as a hit)

| Actor, joint | Window (τ) | Hit | Why it stays a snap |
|---|---|---|---|
| Spider-Man Right and Left Shoulder | 11.1833–11.2333 | C-13 uppercut (two-handed) | The blow itself; softening it dulls the hit (owner rule). |
| Spider-Man Left Shoulder | 9.3333–9.40 | C-10 jab | The jab's extension into the guard. |
| Spider-Man Right Hip | 10.3333–10.40 | C-12 heel | The heel's extension into the block. |

At s = 1.0 none of these frames exceeds 45°. Declared root spins (the flip at 4.90–5.10) are exempt from root20, as C8 allows.

## FOUND

1. *(Superseded in pass 3: the cap is now 2.65 and 2.0 passes.)* **Target scale 2.0** is clamped to 1.6 by the composer (C7 §3.8), but the double's body stays at 2.0, so C-09, C-10 and C-11 fail and 14 plants drift (0.12–0.33). Unfixable without a different clamp rule from the prompt. Severity: degrades feedback, only for a 2.0 target.
2. **Director worst frame.** The recurring top frame is 25.617 (1.2–1.7 ms): the cocoon is built inside `SpiderWebs316`'s `W.cocoon`, a shared module outside the 323 code that the 316 and 319 cuts also use. Other top frames move between runs (one run had 2.68 ms at 16.80 and 17.72 that did not repeat), which points at the host (GC, Studio). The director's own code is under budget. Severity: noise unless it shows in Play's MicroProfiler. Fix if needed: pre-build the cocoon on an earlier idle frame (a `SpiderWebs316` change, so the lead's call).
3. *(Fixed in pass 3.)* **Non-default scales still pop a little** (table above). Spider-Man: the C-12 heel one frame before its snap window (10.30, 32–41°) and the W-P / twin-yank hand constraints (31–34°). Target at 0.8: the C-14 hammer release (36–41° at 13.00–13.02), where the 2-frame hold re-aims the fists at Spider-Man's recoiling shoulder. All are bigger corrections squeezed into authored windows sized for s = 1. Severity: degrades feedback for non-default targets.
4. *(Fixed in pass 3: the hop is declared and the feet re-plant.)* **Plants at 0.8**: target #7 and #8 (7.98–9.40) drift 1.28 and 0.69 because the C-09 solution at 0.8 is a hop (C3's own 0.8 solution), and lifted plants are released. By design.
5. **`new()` takes 54–71 ms** in the harness (budget 60). The spec load (about 42 ms) now precomputes the plant edge drops and the strike corrections; in Play it runs once per server, and later scenes pay only bind, stage and FX (about 30 ms). Severity: noise; measure in Play.
6. **Root accelerations (QA-ANI-04 method):** 8 / 8 frames over 400 studs/s² for Spider-Man / the target at s = 1.0 (pass 1: 6 / 5), all at foot-lock edges and landings. Not judged by C8 in this pass.
7. Pass-1 FOUND 1, 2, 6, 8 and 9 stand unchanged (train shape and fallback stand point, sun direction, rule-7 warnings, pre-existing `Stop` during `AS310.await` and `GameClock150` errors, the harness fallback limit).

## NEXT

1. The owner's Play session A (checklist at the end, updated), then read the Output once Play has stopped.
2. If 2.0 targets matter: a prompt decision on the clamp (scale the composer to 2.0, or scale the double down to 1.6 for the scene).
3. If the cocoon frame shows in Play's MicroProfiler: pre-build it in `SpiderWebs316` (the lead's call).

Reminder: **press Ctrl+S, then Publish.** This build saved nothing.

---

# Pass 1 — build (2026-10-23)

Kept as history. Where pass 2 changed a number, the pass-2 tables above win.

## FIXED

- **The cutscene itself.** `SpiderDirector323` now presents Spider-Man's T, replacing the v319 cut. The 319 cut stays behind as the fallback and kill-switch target.
  - New: `RS.SpiderCombat.SpiderChoreography323` (composer, 79,252 B), `SpiderStage323` (12,588 B), `SpiderFX323U` (34,926 B) and `SpiderDirector323` (20,925 B).
  - New: `SS.OnDemand310.SpiderData323` plus six children, `SS.OnDemand310.Spider323Assets` (136 parts) and `SS.SpiderUltPreview323` (harness, with children `QA323` and `ActorsShim323`).
- **Pops found by the Edit `steps` probe** (QA-ANI-01). Every fix is a logged data change, listed in the deviations table:
  - before: Spider-Man had 48 frames over 30°/frame, 13 over 60°, and a worst pop of 179°;
  - after: 34 frames over 30°/frame, 0 over 60°, worst 50.5°.
  - The target went from 23 frames over 30°/frame (worst 86°) to 19 (worst 50.6°).
- **Composer defects found while building:**
  - squad interpolation flipped hemispheres mid-segment (the 160–179° pops);
  - the leg tuck solve picked the wrong root (feet lifted 1.6 studs at the perch);
  - the look constraint flipped ±180° for targets behind the head;
  - the target scale-shift used a Spider-Man witness for C-14.
- **FX defects:**
  - stream `Rate` was written with a 0.25 hysteresis, which made it frame-rate dependent (QA-FPS-01 failed);
  - the cab-corner wrap had no height test, so it could have wrapped strands that run above the roof.
- **Director flash latch.** A rewind could show the 17.00 flash before 17.00. It now re-arms below 17.00 and shows only on frames 0 and +1 from the latch.

## IMPROVED

- **Camera (60 Hz, whole cut).** All 22 cuts land on their exact frames, with 0 aim steps over 6° and 0 position steps over 2.5 studs.
  - Before the R-39 fix and the swing-catch ease fix, S04 had 3.7 studs/frame at 4.467 and S03 had a 28° aim step at its first frames.
  - The S03 lead now looks 0.20 s ahead, instead of following the instantaneous velocity.
- **Contacts at s = 1.0** all hold to C8's tolerance. Before the rootMotion and tuck fixes, C-11 was 0.474 and C-13 0.294.
- **Performance** (Edit harness, 60 Hz, 1,711 frames, warm):
  - composer 0.046 ms average (budget 0.25);
  - director 0.30 ms average and 0.54 ms p95 (budget 0.6), but 3.39 ms worst (budget 1.5, failed: a single spike);
  - `new()` 34.7–40 ms (budget 60). This uses the harness actor shim, not the live `CinematicActors104` workspace scan, so the Play number is still to be measured.

## TESTED

### Edit-verified (Edit harness, s = 1.0, real config, silent session)

**Contract and static checks:**
- **QA-CON-01** pass: 28.5 / 28.5 / 17.0 / 17.0; Staging and Timing nil; Name WEB OF MANHATTAN; RealToAuthored(−1, 17, 30) = 0, 17, 28.5; Range 60, AimDegrees 10, MaxAimOffset 5, Damage 100, Splash 30 / 12, Destruction 10 / 100.
- **QA-CON-02** pass: `contact = events.contact = 17.0`; cuts and holds come from the spec, and the validator checks them against the locked table.
- **QA-CON-03** pass: `{"SpiderDirector323","SpiderDirector319","SpiderDirector316","SpiderDirector255","SpiderDirector197"}`.
- **QA-CON-04** pass: `UltimateService101` is 19,415 B, FNV `4ca129e9`.
- **QA-CON-05** pass (text audit of the new modules and the spec):
  - no fidelity writes, no remotes, no `W.clear(` (except the harness teardown, which C7 allows), no Animation, Animator, AnimationController or AnimationTrack;
  - the only `rbxassetid` is the allowed vignette;
  - no mid-line `--` comments; QA features are gated by `IsStudio` and the attribute.
- **Validator self-test** pass: the shipped spec passes strict; `contact = 17.01` fails on rule 3; a 1-frame gap in the target's root fails on rule 6.
  - 12 rule-7 velocity steps are reported as warnings, not errors. They are listed under FOUND.
- **Train self-check** pass: Z0 = 487.508; zNose(24.95) = −398.500, (20.65) = −264.886, (22.25) = −345.282. τ map: 13.20 → 13.2177 (793/60); 17.30 → 17.3269.

**Camera:**
- **QA-CAM-01** pass: cuts at 18, 102, 156, 252, 321, 480, 555, 765, 804, 873, 957, 1008, 1053, 1095, 1146, 1194, 1239, 1335, 1383, 1446, 1515, 1593.
- **QA-CAM-02** pass: 0 frames over 6° (S10b allowance 9°).
- **QA-CAM-03** pass: 0 frames over 2.5 studs.
- **QA-CAM-06** pass: 0 west-looking frames after 5.35.
- **QA-CAM-07** pass: roll only in S03 and S08b. FOV range 12–80.

**Contacts (QA-ANI-10/11):**

| Contact | Result at s = 1.0 | Tolerance |
|---|---|---|
| C-09 | lowest 0.455 | 0.35–0.65 |
| C-10 | 0.190 | ±0.25 |
| C-11 | 0.027 | ±0.25 |
| C-12 | 0.097 (lowest −0.104) | ±0.25 |
| C-13 | −0.073 / 0.056 | ±0.25 |
| C-14 | 0.258 | ±0.3 |
| C-25 | −0.007 / −0.007 at τ 17.00, held 3 frames | ±0.2 |

All seven pass, with hold drift 0.

**Contact scales (C8 2.3):**
- At 0.8, 1.3 and 1.6, C-10 to C-25 pass.
- C-09 (the near miss) fails at every scale other than 1: 0.966 at 0.8, −0.194 at 1.3, −0.347 at 1.6. R-26 rule 4 and C3's target-strike rule are not implemented.
- At 2.0 the composer clamps to 1.6 and finishes, but the contacts fail because the double's body is still 2.0.

**Motion (QA-ANI-01/02/03/16, `steps`, 60 Hz, real t):**

| Actor | f30 | f45 | f60 | snap45 | snapRun | root20 | jitter |
|---|---|---|---|---|---|---|---|
| Spider-Man | 34 | 4 | 0 | 2 | 2 | 2 | 13 |
| Target | 19 | 8 | 0 | 0 | 0 | 0 | 3 |

- **QA-ANI-01 fails** (34 and 19 frames are over 30°).
- QA-ANI-02 fails narrowly: the uppercut snaps reach 46.9° and 46.4°, against ≤ 45°.
- Worst Spider-Man frames: 50.5° Right Shoulder at 10.833; 47.3° Left Shoulder at 4.883; 47.2° Right Hip at 2.683; 45.3° Left Shoulder at 19.983; 43.3° Left Shoulder at 9.35.
- Worst target frames: 50.6° Neck at 13.00; 50.6° Right Shoulder at 13.067; 50.2° Right Shoulder at 10.45; 49.4° Left Shoulder at 12.217; 49.0° Right Hip at 12.25.
- `vmax` reads 7.6 M because the support space switches from city to train at 5.10. That is a probe artefact, not motion.

**Foot drift (QA-ANI-05, `plants`):**
- 21 of 47 plant windows pass. Windows are taken over the fully weighted part only, and declared slides are excluded.
- Spider-Man failures (drift / max step, in studs):

| Plant | Window | Drift | Max step |
|---|---|---|---|
| perch RLeg | 0.05–2.60 | 0.377 | 0.087 |
| stance LLeg | 5.65–9.95 | 0.146 | — |
| RLeg | 9.33–10.08 | 0.115 | — |
| LLeg | 10.17–10.80 | 0.138 | — |
| LLeg | 11.05–12.90 | 0.062 | — |
| RLeg | 11.10–12.90 | 0.125 | — |
| brace LLeg | 20.65–22.30 | 0.052 | — |
| brace RLeg, after the slide | 23.05–28.45 | 0.153 | — |
| brace LLeg, after the slide | 23.05–28.45 | 0.838 | 0.332 |

- Target failures: 17 windows. The largest are at 13.20–13.87 (the C-15 landing, drift 0.74–0.86), 9.28–9.70 (block pushbacks, 0.42–0.62), 12.25–12.57 and 10.63–11.25.
- Cause: rigid R6 legs cannot follow C3's root keys. The tuck solve only shortens the leg along the torso axis, and the residuals are reported, not hidden (R-31).

**Lifecycle:**
- **QA-LIF-01** pass: full 28.5 s runs are clean.
- **QA-LIF-02/03** pass: interrupts at 3.0, 12.0, 16.98, 17.02 and 24.0 all restore Lighting and leave nothing behind (no 323 objects, no web lines, `Cinematic101Active` false). The census diff after teardown is empty.
- **QA-LIF-04** pass: two back-to-back runs give identical counts (10 lines max, 25 bursts, 262 particles emitted).
- **QA-LIF-05** pass: with a foreign lease the director dies, the camera is untouched and the lease stays foreign.
- **QA-LIF-06** pass: with `Spider323Assets` missing, the stand-in train and beam play through.

**Webs, effects and audio:**
- **QA-WEB-05** pass (counts): at most 10 live lines; 0 lines alive after Destroy and 30 steps.
- **QA-VFX-04** pass (lights): 1 FX light plus 2 actor lights.
- **QA-AUD-01** pass: 35 Sound135 ids, all in the bank, plus 5 VO attributes matching `rbxassetid://` = 40 ids.
- **QA-AUD-02** pass (static check of the cue table): captions are the exact owner text, windows do not overlap, 0 off-grid cues.
- **QA-AUD-03** pass (computed from the live cue table at 240 Hz): 0 beds sound in [16.88, 17.00) or [24.83, 24.95).

**QA-FPS-01 / QA-VFX-03** (fresh session per pattern; 30, 60, 144 and irregular 30/144 Hz; checkpoints every 1/6 s):
- 0 mismatches in 7.8–9.4, 9.4–14.6, 14.6–16.0, 16.0–18.0 and 20.5–25.5.
- 1 mismatch in 0.2–5.4: the opening fade at 1.1667 (0.84 against 0.74). The readiness time depends on when the async preload finishes, so this is by design.

### Play-verified

None yet. Every step of the checklist below is **not run**.

### Visually reviewed

None (QA-VIS-01–04 not run).

### Not run (and why)

- **QA-CAM-04** (clearance), **QA-CAM-05** (NDC framing), **QA-ANI-07** and **-13** (set geometry), **QA-WEB-02** and **-03** (anchor faces, blocked lines): **NOT RUN**.
  - The eight-ray oracle failed on the city clones: every ray hit box hulls (for example 341.97 where 200.0 was expected), and the faces sit at |x| = 16.10.
  - Anchors were checked offline against `hmap.json` instead: every anchor sits on a building column with open air 2 studs outward. The 2-stud grid cannot confirm "within 0.15".
- **QA-ANI-00, -04, -06, -08, -09, -12, -14, -15, -17, -18**; **QA-CAM-08** and **-09**; **QA-WEB-01** and **-04**; **QA-VFX-01, -02, -05, -06**; **QA-AUD-04**; **QA-FPS-02** and **-03**; **QA-ACC-01…08**: not run. The `steps` output's accVec / accSpeed counts (6 for Spider-Man, 5 for the target) are reported but were not judged as QA-ANI-04.
- **Self-test controls.** `legacy319` (81/29/16) and C8's synthetic known-good and known-bad controls were not run.
  - The 319 modules wait on ReplicatedStorage paths, so a session cannot host them. One attempt hung Studio until the call timed out; its leftovers were removed afterwards.
- **`QAUlt188("SpiderMan", "SpiderDirector323")`**: not run. It reparents every ModuleScript in `RS.SpiderCombat`, including the protected Anim323, packs and SpiderClient modules that another agent is editing. The 323 harness ran the director with the real config instead (`fallback = false`).

---

## FOUND

1. **The measured train does not match the prompt's assumed shapes** (G1). Severity: degrades feedback. Mitigation: logged, smallest data changes.
   - **Cambered roof:** flat within 0.15 only to ±1.25. The roof falls to −0.64 at x 2.5, −0.99 at 3.0, −1.73 at 3.5 and −4.85 at 4.0. The walkable half-width is 3.0 (slope ≤ 50°).
   - **Rounded sides:** the side surface is at x 3.14–4.04, depending on height.
   - **Bullet nose, no front ledge:** no nose-front surface fits the brace, so the **fallback stand point** is used: SP = (0, −0.22, 8.0) on the front of the roof, Y_SP = 3.10. The zip landing, W-Z, C-29 and the S13/S14a/S15/S16 lenses moved with it (+9.8 z).
   - **Centre fin:** 0.7–0.83 high at x 0, z 9.5–15.5. The lying target (z 16–19) intersects it by up to about 0.8 at the shoulders. Not fixed; it is hidden inside the torso from the shot cameras. Probe QA-ANI-13 not run.
2. **The sun direction fails R-58.** Azimuth is −107.6° from −z (west) and elevation 5.7° at 17.6. Every ClockTime from 17.0 to 18.2 gives −107.5° to −108.1°, so none passes. Kept 17.6 / 41 as R-58 requires. The per-shot warm key was **not** re-aimed (not done). Severity: degrades feedback.
3. **Remaining pops (QA-ANI-01):** 34 Spider-Man frames and 19 target frames over 30°/frame, worst ≈ 50°. Severity: degrades feedback.
   - They sit at authored fast transitions (push-off, swing release, uppercut, the target's hammer and landing, hit reactions).
   - Next pass: lengthen the ramps per frame list, as in the fixes already logged.
4. **Foot drift:** 26 of 47 plant windows over 0.10 studs (worst 0.86, the target landing C-15). Severity: degrades feedback. The rigid-leg tuck cannot follow every C3 root key; the next step is to re-key those root segments or add a hip-height solve.
5. **Scale variants:** C-09 hits or misses wrongly away from scale 1. R-26 rule 4 and C3 §6.2-5 are not implemented. Severity: degrades feedback for non-default targets.
6. **Validator rule 7 velocity steps** are reported as warnings, not errors. They sit at 12 boundaries: the landings, plus 2.70, 14.7167, 15.20 and 17.00. Spider-Man's 17.00 segment lacks `impulse = true`, although R-29 whitelists it. Severity: noise or feedback.
7. **The director's worst frame is 3.39 ms** (budget 1.5): one spike in a 1,711-frame Edit run. Play measurement is needed. Severity: noise unless it repeats.
8. **Pre-existing, not fixed:**
   - A `Stop` that arrives during `AS310.await` is ignored (C7 §5.9).
   - `GameClock150:26` errors appear in the Studio output from code outside this build.
9. **Harness limit:** a fallback inside a session errors instead of playing 319. In Play, 319 is in `RS.SpiderCombat` and works.

## NEXT

1. The owner's Play session A (checklist below), then read the Output once Play has stopped.
2. Pop and drift polish pass on the frame lists above.
3. Re-run the probes, then the Eclipse review loop (step 15) and the Forge preset pass (step 16.2) with the owner at the plugins.

Reminder: **press Ctrl+S, then Publish.** This build saved nothing.

---

## Build-sheet steps, one by one

| Step | Status | Notes |
|---|---|---|
| 1 Start conditions | done | Edit, never Play; D1–D4 taken from the lead (60 fps holds; Eclipse/Forge authoring only; keep slow motion; no held-open captures). |
| 2 Step 0 re-check | done | See "Step 0" below. |
| 3 Backups | done | `_pre324d` names (lead instruction). |
| 4 Asset copy | done | 136 parts (10 / 30 / 96); beam top 48.000; no Stone in the crossings. |
| 5.1 G1-offline renders | **blocked** | No Blender renders this pass; time went to Studio work. |
| 5.2 G1 Studio measurements | done | See "Measured constants". |
| 5.3 Studio stills | **blocked** | D4 = no held-open captures. |
| 5.4 Look decision (trainScale / colour) | **blocked** | No stills to judge; trainScale stays 1.6. |
| 5.5 Values into `consts` and this log | done | — |
| 6.1 Z0 | done | 487.508. |
| 6.2 Perch P | partly done | Matches `hmap.json` (200.0); the Studio raycast oracle failed (box hulls). |
| 6.3 Leap / swing solve | done | C2's nominal solution kept (vC 36). |
| 6.4 Anchors on clones ±0.15 | **blocked** | Oracle failed; `hmap.json` (2-stud grid) only. |
| 6.5 Camera clearance | **not run** | Oracle failed; the `hmap.json` fallback was not run. |
| 6.6 Log solver values | done | — |
| 7 Spec skeleton | done | — |
| 8 Composer | done | Deviations listed below. |
| 9.1–9.2 Validator and self-test | done | Green. |
| 9.3 Harness | done | `setup`, `validate`, `run`, `probe`, `checkpoints`, `interrupt`, `lease`, `census`. |
| 9.4 FX:Webs / FX:Stats, QA summary line and timecode, `SpiderQA323FX` | done | — |
| 9.5 Self-test checkpoint | partly | Validator and train pass. `legacy319` and C8's controls not run. |
| 10 Stage | done | Stand-ins play the whole scene when the templates are missing, instead of swapping at a cut. |
| 11 Camera-only pass | partly | QA-CAM-01/02/03/06/07 pass. 11.2 export stills not done. CAM-04 / 05 / 08 / 09 not run. |
| 12 Act II bodies | done | Contacts pass. Pass 2: QA-ANI-01 and -05 pass at s = 1.0; contacts pass at 0.8–1.6. |
| 13 Act I bodies | done | W-A hand (18, 128, 300); R05 keys re-oriented. |
| 14 Act III bodies | done | Fallback SP; front-edge moves (FOUND 1). |
| 15 Eclipse review loop | **blocked** | Eclipse is a Studio plugin UI the MCP tools cannot drive; it needs the owner at the plugin. No KeyframeSequences were made; nothing was published. |
| 16.1, 16.3–16.4 Webs, FX, lights, tiers | done | — |
| 16.2 VFX Forge presets | **blocked** | Same reason as step 15. PRESETS are C4's values, typed in as written. |
| 16.5 Strand-rendering facts (R-57) | done | See below. |
| 16.6 FX checkpoint | partly | WEB-05, VFX-04 and VFX-03 pass; the rest not run. |
| 17.1–17.5 Audio | done | Named-gap line, `Q.Spider323` with the B9 edits, VO attributes; AUD-01/02/03 static checks pass. |
| 17.6 Listening pass | **not run** | Needs Play. |
| 18 Director | done | — |
| 19 Game edits | done | Exact-string edits, in order, with bytes and FNV checked against the staged manifest and a compile check. QAUlt188 not run (TESTED). |
| 20 Full QA | partly | Re-run in full in pass 2 (pass-2 TESTED). The not-run list in pass-1 TESTED still applies. |
| 21 Visual review | **not run** | — |
| 22 Owner Play sessions | **pending** | Checklist below. |
| 23 Close-out | done | This log, the Spider-Man.md section, the Timeline line and the final report. |

### Step 0 (read-only; FNV-1a 32 / bytes, equal to the recovery save unless noted)

**Protected modules, all equal:**

| Module | Bytes | FNV-1a |
|---|---|---|
| UltimateService101 | 19,415 | 1285630441 |
| UltimateConfig101 | 36,281 | 2663849354 |
| UltimateClient101 | 65,955 | 3227661589 |
| CinemaCues264 | 82,137 | 700332864 |
| AssetStreaming310 | 6,144 | 3511051631 |
| CinemaAudio264 | 7,216 | 3729632234 |
| CinematicActors104 | 12,176 | 1934075166 |
| SpiderWebs316 | 24,275 | 1579663719 |
| SpiderDirector319 | 16,095 | 1561678988 |
| SpiderChoreography319 | 5,139 | 2770606129 |
| SpiderStage319 | 9,839 | 2649023668 |
| SpiderFX319U | 15,588 | 437162989 |
| SpiderMotion316 | 7,778 | 3351885010 |
| BlenderMotion174 | 10,512 | 631844472 |
| Monorail188Server | 29,353 | 3513096444 |

**Changed since the recovery save:**
- `LocoPack322` is 66,149 / 1130960222: the 323g pass is installed, and `P.Clips.Run` exists and is used.
- `Anim323` is 84,789 / 1739498664: changed by the other agent. The composer does not require it; it decodes the pack data itself.

**Moderation (R-82):**
- 0 `Blocked323_*` attributes under Spider255Assets, Monorail188Assets, StarterCharacter, VFXTextures181, SpiderWebs316, CinemaCues264, CinemaAudio264, CinematicActors104 or the 319 modules.
- None of the 16 cleared ids appears in those sources.
- The 5 VO ids, strand 80963139231692, splat 108696183532523 and vignette 73347925956974 are not among the 16.

**Place state:**
- Monorail188Assets: 74 MeshParts, sizes as C7 §8.1.
- No 323 Spider modules, `Spider323Assets` or `_pre323s` backups existed.
- `Spider255Assets.City` has 24 groups.
- The SpiderMan entries in AssetStreaming310 were unchanged before the edit.

### Backups (step 3)

| Backup | Bytes | FNV | Note |
|---|---|---|---|
| `UltimateBackups/UltimateConfig101_pre324d` | 36,281 | 9ec71d8a | — |
| `UltimateClient101_pre324d` | 65,955 | c0623515 | Disabled = true |
| `CinemaCues264_pre324d` | 82,137 | 29be3b40 | — |
| `AssetStreaming310_pre324d` | 6,144 | d146656f | — |

- Disk copies: `StudioBackups323s/*_before.lua` and `*_after.lua`.
- Attributes before the edit: `SpiderVO_DLG01` and `SpiderVO_DLG04` were absent. Both are now set (77175360359742 and 111000855586601).

### Game edits applied (step 19; bytes / FNV after, re-read and equal to `manifest_edits.json`)

| Script | Bytes | FNV | Change |
|---|---|---|---|
| CinemaCues264 | 98,330 | dc18dc21 | Named-gap line in `B`; `Q.Spider323` before `return Q`. Trailing comments moved onto their own lines (owner rule: no mid-line comments). |
| AssetStreaming310 | 6,178 | 9ea30208 | Lines 25 and 45 as in C7 §9.3. |
| UltimateConfig101 | 37,290 | 12e0b612 | The 323 block, with the `Spider323` kill switch, after the 319 block. |
| UltimateClient101 | 65,972 | 72401280 | Lines 70–71. |

### Installed fingerprints (final, after pass 3; pass-1 values in brackets)

Pass 3 changed three rows: SpiderChoreography323 99,607 / 532361ae (pass 2: 92,613 / 1c0cf072), SpiderData323.target 19,759 / 0b480e94, SpiderUltPreview323 20,976 / 57e0266a. The other rows below are unchanged since pass 2.

| Module | Bytes | FNV |
|---|---|---|
| SpiderChoreography323 | 99,607 | 532361ae (79,252 / bd2121cc) |
| SpiderStage323 | 12,796 | 9f57b9ab (12,588 / 64a16d33) |
| SpiderFX323U | 35,581 | 7470082d (34,926 / 6c9be441) |
| SpiderDirector323 | 22,861 | b253fa42 (20,925 / e7ab564b) |
| SpiderData323 | 7,626 | 4dd14882 (7,288 / d735e97b) |
| SpiderData323.poses | 15,969 | 2954e5bc (e82cd790) |
| SpiderData323.spider | 36,016 | 0d0c5101 (35,380 / b996d34a) |
| SpiderData323.target | 19,759 | 0b480e94 (19,520 / 6c107194) |
| SpiderData323.camera | 12,993 | 680383f4 |
| SpiderData323.webs | 3,925 | fd1505b8 |
| SpiderData323.fx | 9,788 | c3c42184 |
| SpiderUltPreview323 | 20,976 | 57e0266a (19,072 / 09e1c066) |
| SpiderUltPreview323.QA323 | 12,586 | 182cd4a9 |
| SpiderUltPreview323.ActorsShim323 | 3,119 | be9a9219 |

The four edited game scripts (step 19) and their `_pre324d` backups were not touched in pass 2.

### Measured constants (G1, Studio Edit raycasts on clones of the copied x1.6 cars, PreciseConvexDecomposition)

| Constant | Value |
|---|---|
| roofH | 9.648 (crown); ROOF_Y 57.648 |
| Roof camber (y at x = 0, 1.25, 2.0, 2.5, 3.0, 3.5, 4.0) | 0, −0.14, −0.35, −0.64, −0.99, −1.73, −4.85 |
| roofHW | flat ±0.15 only to 1.25; **walkable (≤ 50°) 3.0, used** |
| CAR_HW (side surface at y −1.2 / −2.3 / −4 / −6) | 3.14 / 3.65 / 3.93 / 4.04; `consts.carHW` 4.04 |
| Nose roof (x = 0) | y 0 at z ≈ 8.5; falls to −3.63 at z 1 |
| Nose centre fin | 0.7–0.83 high, z 9.5–15.5 |
| Nose sides (x = ±0.85) | about −0.07 beyond z 9 |
| Nose front | vertical face at z 0 for y −7.5…−5; windshield slope 31–67° above it |
| Stand point SP | fallback (0, −0.22, 8.0); Y_SP = 3.10 |
| skirtY | −12.048 |
| Sun (17.6 / 41) | (−0.948, 0.100, 0.301): azimuth −107.6° from −z, elevation 5.7° |
| vC / Z0 | 36 / 487.508 |
| g_c | 84 (C2) |
| Perch P | (−24.5, 200, 372): `hmap.json` 200.0 |
| W-A | (18.0, 128, 300); hand-to-anchor distance 92.2 → 86.4 (6.3 % shorter, ≤ 12 %) |
| W-V | (−17.9, 86, 59.1) |
| Stitch anchors | as C4, with S9 at y 66 (B7) |

### Strand-rendering facts (R-57, read from SpiderWebs316)

1. Beams use `TextureMode = Wrap` with `TextureLength = 1.6`, so a lengthening line keeps its texel spacing and does not stretch.
2. `FaceCamera = true`.
3. Lines bow from attachment axes: each attachment's X axis is the Catmull–Rom tangent, with `CurveSize = |tangent| / 3`.

### Deviations (before → after, reason)

All 157 data edits (70 in pass 1, 87 in pass 2) are listed with before and after text in `Pending323/spider323/src/data/_editlog.txt`, reproduced by `tools/gen_data.py`. The pass-2 edits are summarised under pass 2 FIXED; the pass-1 groups are:

- **Build-sheet edits as specified:**
  - W-A anchor (18, 128, 300) in the hand constraint and the webs (B7, step 13.2).
  - R05 orientation keys re-solved with up = unit(A − root), changing them 1.95°–2.78° (step 13.3).
  - S9 y 66 (B7).
  - B5 heights from ROOF_Y and Y_SP.
  - B9 cue edits.
  - R-39 (a) for S04.
- **G1 placeholders:**
  - `ROOF_HW−x` uses roofHW 3.0 and the roof y at that x.
  - The C-16 palm stays at the designed x 3.20 but sits on the cambered shoulder (y −1.29). The C-14 knock v0 changes 2.3 → −1.39 so the catch stays continuous; the east speed of 16.3 is kept.
  - The target's root keys during 13.75–15.00 are lowered 0.25 for the camber.
  - `CAR_HW` uses the side surface at each wall-step height (3.65 and 3.14).
- **Fallback stand point** (no nose ledge):
  - SP = (0, −0.22, 8.0).
  - Zip keys rescaled to the new front edge at z 8.97; the landing, C-29 plants, W-Z anchor and C-29 burst moved to the front edge.
  - The 1228/60 drop key becomes a settle (0, 2.77, 8.97).
  - Lenses S13, S14a, S15 and S16 move +9.8 in z. S16 uses the fallback heights +9.0 → +14.5 (B5).
- **Validator rule 9** (> 150° between keys): one Euler-midpoint key inserted in each of four segments:
  - Spider-Man 3.85;
  - the zip arm, where the hurdle Right arm also becomes (40, 0, 8) so the arm swings forward;
  - target 554/60 and 754/60.
- **QA-ANI-01 pop fixes** (smallest ramp changes):
  - arms start the push-off throw at 2.50 / 2.65;
  - the toe release takes 5 frames;
  - W-A aim fades over 4.85–4.90;
  - FLIP_TUCK hold 3 → 1, then linear;
  - the W-P, W-V and twin-yank hand releases take 6–7 frames;
  - the W-Z aim ramp takes 3 frames;
  - run / hurdle blends take 0.10;
  - the target's look after the flip starts at 12.10;
  - the Middle reaction blendIn is 0.08;
  - the left fist is declared as a snap for the two-handed uppercut.
- **QA-ANI-04 / QA-CAM-03:** the swing-catch key at 4.4667 eases `linear` instead of `out`. The `out` ease started the swing at 3× speed: a 4.8-stud root jump in one frame.
- **Composer implementation choices** (C7 left them open, or they fix a found defect):
  - the clip `rootMotion` default is `keep`;
  - root keys are cubic Hermite with time-based Catmull–Rom tangents, clamped at height extrema and at pause keys, and overridden by `vel`;
  - squad uses inner slerps without the shortest-path flip;
  - the tuck solve works both ways in [0, 2], falling back to the closest approach;
  - the look yaw keeps the layer's side for targets behind (pass 2 replaced this with a yaw fade behind the head);
  - the S03 `lead` is a 0.20 s look-ahead;
  - four-decimal times snap to the 60 fps grid at compile;
  - key-layer translations are lerped, not Catmull–Rom;
  - pendulum, follow and velocity-orient roots are not implemented, since no data uses them;
  - stand-ins play the whole scene rather than swapping at a cut;
  - the composer decodes the clip packs itself, so it never requires Anim323, which another agent is editing.
- **Probe fix:** C8's QA323 listing had C-10 as the right arm and C-11 as the left; R-20 wins, so they are swapped.

---

## The owner's Play checklist (C8 §6; steps unchanged, "What to look for" updated in pass 2)

No agent starts or stops Play. The owner presses the keys and says "done".

**Before Play (lead, in Edit):**
- Set the attribute `SpiderQA323 = true` on `ReplicatedStorage.SpiderCombat`. It prints one `[SpiderQA323]` summary line per scene and shows a timecode at the bottom, in Studio only.
- Owner: in Task Manager, check that at least 8 GB of memory is free. Close the Roblox Player and any other Studio windows.
- Start each run's recording with **Win+Alt+R**; stop it when control returns.

**Session A (about 10 minutes):**
1. Press **Play** (F5). Pick Spider-Man and join the round.
2. **Cold run:** stand 10–30 studs from a bot (or press F8 → SPAWN COMBAT AI), aim at it and press **T**. Touch nothing until control returns.
3. **First-person run:** zoom fully in and press T on another bot. The perch must show the whole masked Spider-Man.
4. **Esc mid-shot:** press T; at about 6 s press Esc, wait 2 s, press Esc again. The scene keeps playing, with no camera jump.
5. **Second T:** during a scene, press T again at about 12 s. Nothing changes.
6. **Reset mid-hang:** press T; at about 14 s (he is hanging off the car) press Esc → Reset Character → Reset. The scene ends. After respawn the normal camera, HUD and arena lighting are back, with no letterbox, fog or sky left over.
7. **After respawn:** press T once more (the third cycle).
8. Press **Stop** (Shift+F5) and say "done".

**Session B:** the lead first sets `SpiderQA323FX = false` (effects off; bodies, camera and webs stay). One recorded run; optionally use the 4:3 device emulator.

**Session C:** in the lobby before joining, open Settings:
- VISUALS: REDUCED FLASHES on, CAMERA SHAKE off;
- AUDIO: VOICE SUBTITLES off.

Do one recorded run, then switch them back on a later lobby visit.

**Optional sessions:**
- **D:** two clients, only with at least 12 GB free (Test → Clients and Servers → 2 players).
- **E:** Incoming Replication Lag.
- **F (last, because it may end the round):** at about 10 s, switch the Test tab to Current: Server and run `workspace:SetAttribute("MapReady", false)` in the command bar, then `true`. Both cameras must restore.

**What to look for:**
- The 17.00 kick lands as the damage number drops.
- Fluid motion everywhere except the three hits that are meant to snap: the jab (9.35), the heel (10.35) and the uppercut (11.2).
- Pass-2 fix windows; each should now read smooth: the push-off (2.5–2.7), the swing release (4.8–4.9), the yank (10.9), the hang-to-vault (14.4–14.9), the hammer and landing (12.9–13.2), the zip (19.8–20.3).
- Feet stay planted in the fight (5.4–12.9), on the hang and vault (14.75–14.97) and at the brace (20.6–28.5). Watch for the hips dipping when a foot locks (the new foot lock lowers the root by up to 1 stud): it should read as a knee bend, not a drop.
- Heads turn smoothly: no head flip when the other fighter passes behind (it now eases to straight ahead).
- If a bot larger or smaller than the default spawns, the blows still connect and C-09 just misses. Note any pop, with the time. Pass 3 behaviour to look for:
  - small targets hop into the hook (0.8: a 0.9 hop) and Spider-Man crouches into the uppercut;
  - big targets crouch to block his jab, cross and heel, and shuffle-step between blows;
  - at 2.3 and above (Patient Zero, giant abilities) the hook, the hammer and the flying kick may not meet exactly (FOUND 1 of pass 3).
- The end of the scene (28.3–28.5): control returns with no hitch.
- The bullet-nose stand point reads as "braced at the front".
- The five voice lines play with matching captions.
- There is one warm flash at 17.00 only.

**After each session (lead):**
- Once Play has stopped, read the Output (`[SpiderQA323]` lines and errors from the 323 modules).
- Move the recordings from `%USERPROFILE%\Videos\Captures` to `04 Characters and Pop Culture/SMASH Roster/Media/Spider 323/07 Play/`.
- Mark every step passed, failed or not run.
- **Clear `SpiderQA323` and `SpiderQA323FX` before the owner saves.**

**Kill switch** (if the new cut misbehaves): set the attribute `Spider323 = false` on `ReplicatedStorage.SpiderCombat.UltimateConfig101`. Servers started afterwards play the 319 cut unchanged.

**Full revert:**
1. Restore the four `UltimateBackups/*_pre324d` scripts (and the streaming list with them).
2. Optionally remove the two VO attributes.

The new modules and assets are inert once reverted.

Press **Ctrl+S, then Publish** when satisfied.
