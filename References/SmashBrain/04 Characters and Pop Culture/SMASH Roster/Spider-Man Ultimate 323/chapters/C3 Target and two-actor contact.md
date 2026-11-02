---
title: "Spider-Man Ultimate 323 — C3 Target and two-actor contact"
tags: [spider-man, ultimate, cutscene, phase-b, chapter, update-323, animation, contact, choreography, r6]
date: 2026-10-22
status: phase-b-chapter
implementation: false
---

# C3 — Victim and two-actor contact choreography

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [03 Current cutscene teardown](../03%20Current%20cutscene%20teardown.md) · [C7 Technical implementation and data](C7%20Technical%20implementation%20and%20data.md)

**Purpose.** This chapter makes the target a believable fighter with its own intentions, and makes every contact between the two bodies, and between each body and the train, land exactly at its time for any target size from 0.8 to 1.6. It specifies the target's whole performance: root segments, layers and constraints. It also expands the brief's contact ledger (§7.3) into witnesses with positions, tolerances, enforcing constraints and QA tests. Under brief §11.4, contacts and timing in this chapter win over chapter 2, and chapter 2 re-poses Spider-Man to meet the witnesses given here. The positions were not estimated: they were solved numerically from the real R6 rig, the real clip data decoded offline from the recovery save, and the brief's event times. Where the brief's nominal blocking could not produce a contact with R6 reach, this chapter refines it (as §7.5 invites) and lists every deviation at the end.

## 0. Conventions, sources and constants

**Spaces.** All positions are **train space** unless marked (brief §4.1): x east, y up (roof surface y = 0), z toward the rear. The target is in train space for the whole cut. Times are τ (spec times, brief §8.2); every time is on the 60 fps grid. Scale is `s` (the target double's scale, clamped to 0.8–1.6). Positions are given at s = 1; §6 gives the rules and the worked values for other scales.

**Facing.** Yaw 0 faces south (−z), the direction of travel; yaw 180 faces north (+z). Positive yaw turns an actor to its own left (Root +Y, brief §9.5). During the fight Spider-Man faces south (yaw 0) and the target faces north (yaw 180). So the target's **right side is west** and its left side is east; Spider-Man's right side is east.

**Car layout.** The measured layout from C7 (K6) is used: Nose [0.34, 22.59], gap [22.59, 23.39], Mid [23.39, 45.79]. Roof edge = `ROOF_HW` (measured in G1). Car side surface = `CAR_HW` (measured; about 4.0).

**How the numbers were produced (offline, no Studio).**
- **Code.** The recovery save `Archive/SmashUniverse_AutoRecovery_20261022_2145.rbxl` was read with `rbxl.py`. Module sizes match the teardown (CinematicActors104 12,176 B, SpiderData319 3,183 B, UltimateConfig101 36,281 B). The work dumps are in `%LOCALAPPDATA%\Temp\claude\sp323b\C3\out`.
- **Rig.** The `StarterCharacter` Motor6D C0/C1 values were read from the save. They are the standard R6 values.
- **Clips.** Every `HitPack323`, `TacPack323`, `MovePack323` and `SpiderClips316` clip used here was decoded with the same codec as `Anim323` / `SpiderMotion316`. Each was run through forward kinematics in the exact convention of `CinematicActors104.Pose` (`Part1 = Part0 · C0 · (C0rot⁻¹ · pose · C0rot) · C1⁻¹`).
- **Checks.** The FK reproduces the brief's sign table: Shoulder +X swings forward, Root +X leans back, Root +Y turns left, Neck +X lifts the chin.
- **Solvers.** Contact geometry, reach shells, head clearances and body overlaps were solved with small scripts (`blocking.py`, `final.py`, `scale_final.py`, `hammer3.py`, `c09final.py`).
- **Hardware note.** The owner's i9-14900KF crashed natively under unpinned numpy (as the memory notes warn). The heavy solves were therefore pinned to the E-cores.

**R6 constants (multiply every length by s).**

| Quantity | Value | Use |
|---|---|---|
| Root (HumanoidRootPart) above the soles, standing | 3.00 | stance heights |
| Shoulder pivot | torso (±1.0, +0.5, 0) | arm reach origin |
| Arm end-face centre ("fist") | pivot + (±0.5, −1.5, 0) at rest; **1.581 from the pivot** | strike reach shell |
| Horizontal arm (Shoulder X +90°) | fist at torso (±1.5, +0.5, −1.5): 1.0 in front of the torso face | punch reach |
| Hip pivot | torso (±1.0, −1.0, 0) | leg reach origin |
| Sole centre | pivot + (∓0.5, −2.0, 0); **2.062 from the pivot** | kick reach shell, plant solve |
| Horizontal leg (Hip X +90°) | sole 2.0 ahead of the hip pivot, 1.5 in front of the torso face | kick reach |
| Head centre / head witness sphere | torso (0, +1.5, 0); radius **0.625** (Head mesh at scale 1.25) | near miss, clearances |
| Part boxes | torso 2×2×1, limbs 1×2×1, fist face 1×1 | overlap tests |
| Root yaw 30° | adds 0.5 of reach on the leading shoulder | punches |
| Stance root height for a front/back stagger d (each foot ±d) | 1 + √(4 − d²): d 0.55 → 2.92, d 0.6 → 2.91, d 0.8 → 2.83 | root keys |

**Clip facts that drive this chapter (measured at 60 Hz, 1×).**

| Clip | Length | What it really does | Max joint step per frame | Use here |
|---|---|---|---|---|
| `TacPack323/Slash1` | 1.20 | Coil 0–0.333 (arm behind and up), strike 0.333–0.40 (Root yaw −41° → +45°), fist ends **low** (root y −0.4…−0.6, 1.5–2.0 forward). Legs in a split (Hip ±67°), the rear sole 1.77 above the front one, so no root height plants both feet. | 40.6° (Right, 0.40 s); 4 frames over 30° | **not used** (see §5.1) |
| `TacPack323/Slash3` | 0.417 | A right-to-left hook arc, but the whip is 60°/frame | 60.4° | not used |
| `TacPack323/BlockStart`, `BlockIdle` | 0.35 / 3.0 loop | A one-hand **blade** guard: fists at belly/chest height (root y ≈ 0), crossed to the right. `02 R6 Animation/SMASH Production/Animations 323.md` already found it unreadable without a blade. | ≤ 1° | **not used**; key guards replace it |
| `TacPack323/BlockBreak` | 0.85 | Guard knocked back: Root +17° back, +28° twist at 0.10, arms flung open, then low | 12.6° | block impacts (first 0.45 s) and the guard break |
| `TacPack323/StanceA` | 2.03 loop | Sword-over-shoulder arm (Shoulder X −166°), Root leaning **back** 6–12°, Root y −0.33 | 0.6° | **not used** |
| `TacPack323/StanceB` | 3.73 loop | Relaxed stance, arms low, feet planted (drift ≤ 0.1), gentle sway | 0.6° | arm sway layer in S01 |
| `HitPack323/Light1`, `Light2` | 0.25 | Keys Root, Neck and legs only. Forward lurch: Root X −18.4°, yaw ±8.3° at 0.033–0.067; head forward 0.45, then back | 11.9° | the two web yanks |
| `HitPack323/Medium1` | 0.383 | Recoil back with a twist: Root X +34°, yaw −58° at 0.20; head back 1.07, pushed to its left | 15.8° | guard break |
| `HitPack323/Heavy1` | 0.50 | Deep back-bend (Root X +38°, yaw −63° at 0.133), then sways to its right; feet spread 2.8 | 19.3° | uppercut launch (airborne) |
| `HitPack323/Middle` | 0.50 | Centre blow: folds (Root X −17° at 0.067), then recoils +26°; arms fling out; soles lift up to 0.66 | 38.1° at 1×; **28.6° at 0.75×** | kick reaction at 0.75× |
| `HitPack323/DownedHit` | 1.583 | Root (+90.5°, y −2.56) lays the torso supine under an upright root; jolts at 0.08–0.30. Legs splay up to 50°. | 34.0° at 1×; 26.3° at 0.85× | slam, arms/neck only, 0.85× |
| `HitPack323/Stunned` | 2.0 loop | Dazed sway, Neck −45°, Root X −16.7° | 0.6° | 40 % head loll while lying |
| `MovePack323/Land` | 0.633 | Superhero landing: Root X −60…−78°, **roll +64…+70°**, Root y −1.0…−1.65, left hip roll up to 25° | 42.1° at 1×, 28.7° at 0.7× | **not used** (fails QA-ANI-08) |
| `SpiderClips316` M1 / M2 / M3 / M4 | 0.42 each | M1 jab = **left** fist at root (−0.35, +0.86, −2.00) at 0.10. M2 cross = **right** fist (+0.22, +0.91, −2.36) at 0.11. M3 spin heel = right sole (−0.56, −0.08, −2.19) at 0.16. M4 uppercut = fists (+0.38, +0.89, −1.88) and (−0.42, +1.04, −1.69) at 0.12. Each clip ends in the pose the next one starts from. | — | Spider-Man's strike shells (C2 owns the clips) |

`Anim323` runtime facts reused as defaults:
- A hit one-shot fades in over 0.05 s and out over 0.12 s.
- A block impact plays the first 0.45 s of BlockBreak on the upper body: fade in 0.10, out 0.20, weight max(guard, 0.5).
- A guard break plays the whole 0.85 s of BlockBreak on the upper body: fade in 0.08, out 0.12.
- A launched knockdown plays DownedHit, then GetUp.
- `A.Pick(rx, rz, tier)` takes the attacker's position in the victim's root space:
  - side 1 if rx ≥ 0 (attacker on the victim's right);
  - for tier 3, `Middle` if rz < 0 and |rx| < 0.35·(−rz);
  - a blow from behind (rz > |rx|) plays the Light clip.

## 1. The target's role and acting notes

The vault's rule for a cinematic opponent is that the receiver must help explain the hero's achievement. It tracks the threat, braces, redirects momentum and attempts a plausible route. Its reactions follow visible contact, never precede it, and it is never a prop that floats through poses (`01 Cutscenes/Cinematic Atlas/Cutscene direction/Preserving the opponent as a believable participant.md`). Each beat below states what the target wants and does, and who is winning. Reactions stay short, in keeping with the owner's "boom boom bam" pacing (`99 Vault Administration/Rules/Owner preferences.md`, 2026-10-13).

| Beat | What the target wants | How it moves | Who is winning | Believability notes |
|---|---|---|---|---|
| B1–B4 (0–5.40) | To ride the train it has taken; it does not know he is coming | Braced against the 36 stud/s wind, facing forward (south), weight low, head scanning the canyon 0.9–1.5 | the target (unaware) | A rider, not an idle: lean into the wind, arms out for balance |
| B5 (5.35–8.00) | To deal with the intruder | Turns toward the landing sound over its left shoulder in two pivot steps, raises its fists, walks in with intent (two strides), loads a big right hook | the target (it has the initiative) | Each step is a planted support change. The wind-up must read as a promise of the hook (`14 Studio Production/Knowledge/Concepts/Startup threat and recovery as promises.md`). |
| B6 (8.00–9.25) | To land the haymaker | Lunges; the hook sweeps across in front of his face and misses by 0.43–0.57; it over-commits, then springs back into a high guard | Spider-Man (he read it) | The miss is a real near miss. The target's commitment shows on the miss, not only on a hit (`…Combat Animation Studies/Production Lab/01 Build an R6 punch from support through recovery.md`, miss preview) |
| B7 (9.25–12.75) | To survive the counter, then to punish | Covers up high (jab, cross pushed back 0.15 and 0.30), drops the guard to cover the body against the spin (the heel breaks it), is yanked in, eats the uppercut, back-flips in the air and lands on its feet like a cat | Spider-Man, until the landing | Defensive choices: high guard → low guard → open. Each blow is answered by a different body part. |
| B8 (12.75–14.55) | Payback | Pounces straight back with a double-fist hammer from the top of its leap, lands, walks to the edge, stomps at his fingers | **the target** | Its best moment. It sets the stakes, so it must look strong and deliberate. |
| B9 (14.55–15.95) | To finish him | The stomp hits bare metal; it is jarred and nearly topples at the edge, watches him sail over, turns | Spider-Man | It reacts to what it sees (head up as he passes), not on a timer |
| B10 (15.95–17.55) | To keep its balance | Yanked off balance by two lines, staggers two steps toward him, arms flailing; takes both feet in the chest, flies flat over the car gap and slams onto the cab roof | Spider-Man (decisive) | The stagger brings its chest onto the kick's line; it never steps in by itself |
| B11–B12 (17.55–20.65) | Nothing: it is dazed | Lies on its back, head lolling; jolts when the pin web hits; a small struggle | — | Never invisible: it is in S11a's foreground and under the zip in S12b |
| B13–B16 (20.65–28.50) | To get free | One more struggle (21.0–21.6), then still under the cocoon (25.60) | Spider-Man | Defeated and safe. No injury detail; the cocoon is a clean wrap. |

**Identity rules for the target.**
- The double keeps the player's costume, weapons, capes and accessories. `CinematicActors104` leaves the target's double untouched (only the caster's double drops replaced props), and the owner's costume-integrity rule forbids changes.
- Props are excluded from contact witnesses and the body-overlap test (QA-ANI-12 uses the six R6 parts). They are included in the visual scale review (§6.5).
- The target never uses `SpiderClips316` or `BlenderClips177/178` SpiderMan clips, never fires a web, and never takes a web pose. Its body language (heavier stance, brawler guard, pack reactions) stays different from Spider-Man's springy idle.
- Look-alike targets (bots often wear Spider-Man) are separated by:
  - the cool rim light versus the warm key (brief §4.5);
  - the screen-direction law (he is screen-left until the vault, brief §6);
  - this chapter's rule that in every two-shot from S05 to S10 the target's head differs from Spider-Man's by at least 0.6 in screen height or 2.0 in depth. The geometry in §3 satisfies this, because the target is always lower (lunging, crouched, airborne above him or staggering).

## 2. Reach and spacing rules for this cut

### 2.1 Reach shells

A rigid R6 limb cannot bend. A contact is therefore possible only when the witness lies on the striking limb's **reach shell**: at 1.581·s (arm) or 2.062·s (leg) from the limb pivot. The `strike` constraint can only re-aim the limb (two-DOF aim, twist preserved, C7 §3). It can never shorten or stretch it. The vault records the same lesson: fixed-length reach makes impossible targets visible, and the fix is a staging decision, not a bigger hit region (`02 R6 Animation/Cinematic Atlas/Support and contact lab/Fixed-length reach makes impossible targets visible.md`). Rules:

1. At each strike contact the witness must lie on the shell within 0.02 studs. The re-aim from the clip's natural direction must be ≤ 15° at s = 1 and ≤ 30° at any scale.
2. If a scale breaks rule 1, the target adapts (pose height, then a z shift, §6), never the limb length.
3. Contacts are measured to **surfaces**, not part centres (`…Support and contact lab/Contact witnesses belong on surfaces rather than object centers.md`). The v319 jab and cross were 1.44 from the head **centre**, which is a 0.9 miss; its fighters stood 1.6 apart and overlapped (`Blender/Spider316/ult/v319/asbuilt319.md`).

### 2.2 Measured strike separations (s = 1)

Root-to-root separation along the facing axis at each contact, solved from the clip poses and the witnesses in §3:

| Contact | Striker / limb | Separation (z) | Lateral (x) | Notes |
|---|---|---|---|---|
| C-09 near miss | target right fist past his head | 2.55 | 1.25 | hook; target root 33.40, his 35.95 |
| C-10 jab | Spider-Man left fist (M1) | 3.45 | 0.71 | on the guard's right forearm |
| C-11 cross | Spider-Man right fist (M2) | 3.73 | 0.65 | on the centre of the guard |
| C-12 spin heel | Spider-Man right sole (M3) | 3.42 | 0.45 | on the dropped guard |
| C-13 uppercut | both Spider-Man fists (M4) | 2.59 | 0.01 | under the chin line |
| C-14 hammer | both target fists | 1.90 (target 1.1 higher) | 0.00 | from the top of its leap |
| C-25 kick | both Spider-Man soles | (airborne) | — | on the chest plane z 36.55 |

The brief's nominal fight spacing (4.0–5.4 at the guard contacts, 1.8 at the uppercut) would have repeated the v319 misses. This chapter's blocking (§3, §4) replaces it.

### 2.3 Guard geometry

The pack's blade guard does not read without a blade, so the target uses two key-pose guards. Both were solved for head clearance and to present the forearm to the incoming strike:

| Guard | Shoulders (R / L) | Root / Neck | Fist ends (target-local, s = 1) | Clearance to its own head |
|---|---|---|---|---|
| `GUARD_HIGH` | (135, 45, −40) / (135, −45, 40) | (−6, 0, 0) / (−5, 0, 0) | (±0.59, +1.10, −1.45): fists side by side in front of the chin, forearms sloping back to the shoulders | 0.72 |
| `GUARD_MID` | (95, 25, −35) / (95, −25, 35) | (−8, 0, 0) / (−8, 0, 0) | (±0.59, +0.23, −1.57): forearms across the chest | > 1.0 |

The faces that point toward the attacker are the fist **end faces** (forwardness 0.88) and the forearm's outer-lower face (+Z arm-local, 0.44). The forearm witnesses sit on these faces.

### 2.4 Separation outside contacts and support rules

- **QA-ANI-12** (overlap ≤ 0.2) is a hard test. The design margin is stricter: outside contact windows ([t_c − 0.10, t_c + 0.15]), any two parts of different actors keep ≥ 0.15 of air. Measured closest approaches in this blocking (s = 1):
  - hook sweep: air 0.43 (fist to head);
  - hammer: 0.198 (arms to head), 0.238 (torso to head);
  - otherwise > 0.5.
- **Plants:**
  - The sole **edge** stays ≥ 0.6 from a car gap: no sole centre with z in (21.49, 24.49) or within 1.1 of a car end.
  - The sole edge stays ≥ 0.5 from the roof edge: |x| ≤ ROOF_HW − 1.0 for sole centres.
  - The declared exceptions are the stomp (C-19) and the edge hand (C-16).
- **Planted is a spatial condition.** A plant holds the sole centre (not the whole box) at a fixed train-space point. A pivot rotates the foot about that centre. Travel with the moving train is not sliding: plants are measured in train space (`…Combat Animation Studies/Production Lab/02 Design rigid-leg R6 kicks without imaginary knees.md`, support on a translating platform).

## 3. The expanded contact ledger

**Owner** = which chapter's motion must satisfy the row (C3 sets the witness). **Enforced by** = the constraint in the spec (C7 §2.6). Witness offsets are part-local at s = 1. Positions are train space at s = 1. "Hold" = ≤ 0.05/frame and ≤ 0.10 total (QA-ANI-05).

### 3.1 Spider-Man's support contacts (C2 performs; C3 fixes the witnesses)

| Id | τ | Witness | Position (train unless city) | Tolerance | Enforced by | QA |
|---|---|---|---|---|---|---|
| C-01 | 0.00–2.25 | `palm_R` = Right Arm (0, −1, 0) | city: capstone top at P + (+0.55, 0, −0.45) (P solved in 4.6) | hold | hand R, city | ANI-05 |
| C-02 | 0.00–2.65 | `sole_L`, `sole_R` | city: P + (∓0.5, 0, +0.25) | hold | plant ×2, city | ANI-05, 07 |
| C-03 | 2.65–2.70 | `toe_R` = Right Leg (0, −1, −0.5) | city: capstone outer edge | hold, then lift at 2.70 | plant R (toe) | ANI-05 |
| C-04 | 5.10–5.30 | `palm_R`, `sole_L`, `sole_R` | palm (0.35, 0, 36.30); soles (−0.90, 0, 37.40), (0.10, 0, 37.55) at 5.10 → each −1.2 z by 5.25 | **declared slide** 1.2 along −z, then hold | plant ×2 + hand, slide | ANI-06 |
| C-16 | 13.30–14.72 | `palm_L` | (ROOF_HW − 0.30, 0, **34.40**), arm over the edge, outside the car | hold (train) | `hang` root + hand L | ANI-05 |
| C-20a | 14.80 | `sole_R` on the side wall | (CAR_HW, −2.30, 34.85), the side surface measured from the copied car mesh in G1 (baked, not a runtime raycast) | ≤ 0.1, 2 frames | strike RLeg at side point | ANI-10 |
| C-20b | 14.90 | `sole_L` on the side wall | (CAR_HW, −1.20, 35.20) | ≤ 0.1, 2 frames | strike LLeg | ANI-10 |
| C-21 | 15.60 | soles, landing behind | L (−1.10, 0, 42.10), R (−0.10, 0, 41.90) | hold | plant ×2 | ANI-05 |
| C-22 | 16.30 | `sole_R`, run step 1 | (0.00, 0, 41.30) | hold to 16.45 | plant R | ANI-05 |
| C-23 | 16.45 (toe-off 16.60) | `sole_L`, run step 2 | (−0.90, 0, 40.60); 4.6 from the target's root | hold, toe lifts 16.60 | plant L | ANI-05 |
| C-26 | 17.30 | `palm_R`, `sole_L`, `sole_R` (three-point) | palm (0.45, 0, 36.70); soles (−0.85, 0, 37.70), (0.05, 0, 37.95); C2 may move ≤ 0.3 | hold | plant ×2 + hand | ANI-05, 07 |
| C-28 | 19.95 | `toe_L`, last contact before the zip | Nose roof (0.40, 0, 20.80) | hold, lift 19.95 | plant L | ANI-05 |
| C-29 | 20.30 | soles on the nose's front roof edge | (∓0.5, roof, 0.80) (roof height measured in G1, baked) | hold to the drop (20.35) | plant ×2 | ANI-05, 07 |
| C-30 | 20.60–25.30 | soles on the stand point; `back` to the windshield | measured `standPoint` (brief §7.4); back within 0.3 of the glass | **declared slide** 0.4 along −z, 22.30–23.05, else hold | plant ×2 + back hand-style constraint ⟂C7 | ANI-06 |
| C-31 | 25.30–28.50 | soles at the stand point | standPoint after the slide | hold | plant ×2 | ANI-05 |

C2 owns the poses for these rows. C3 only fixes the points. C-16 and the stomp share z = 34.40 because Spider-Man is knocked straight east from his hammer position (§5.5).

### 3.2 The target's support contacts

The brief lists C-05…C-08, C-15, C-17…C-19, C-24 and C-27. The other target support intervals (`C-T1`…`C-T8`) are added here so that QA-ANI-05 covers every interval of the target too.

| Id | τ (lift → plant, hold) | Foot | Position (x, z), y = 0 | Notes |
|---|---|---|---|---|
| C-T1 | 0.00–5.40 | R | (0.80, 27.95) | rider stance, facing south, stagger 0.55 |
| C-T1 | 0.00–5.70 | L | (−0.20, 26.85) | pivots in place during turn 1 |
| C-05 | lift 5.40 → plant 5.65, hold to 6.45 | R | (−0.70, 27.75) | turn 1 (to yaw 95); pivot on L |
| C-06 | lift 5.70 → plant 5.95, hold to 6.80 | L | (0.30, 28.85) | turn 2 (to yaw 180); pivot on R |
| C-07 | lift 6.45 → plant 6.60, hold to 7.90 | R | (−0.70, 29.95) | stride 1 (passing step, 2.2) |
| C-08 | lift 6.80 → plant 6.95, hold to 7.75 | L | (0.30, 31.55) | stride 2 (passing step, 1.6); stance root 30.75 |
| C-T2 | lift 7.75 → plant **7.95**, hold to 9.40 (then the declared slides; lifts 10.55) | L | (0.55, 32.60) | lunge front foot (lands as the world slows); stays the guard's lead foot |
| C-T2 | R pushes off, lifts 7.90 | R | — | rear leg trails while airborne behind |
| C-T3 | plant 9.25, hold to 9.40 | R | (−0.60, 32.00) | recovery re-plant; guard stance L (0.55, 32.60), R (−0.60, 32.00), root (−0.05, 2.99, 32.30); **declared slides** below |
| C-T3s | 9.40–9.50 | L, R | both −0.15 z | **declared slide** (jab block push) |
| C-T3s | 9.70–9.80 | L, R | both −0.30 z | **declared slide** (cross block push); stance after: L (0.55, 32.15), R (−0.60, 31.55) |
| C-T4 | lift 10.45 → plant 10.60 | R | (−0.40, 30.40) | guard-break stagger step back |
| C-T4 | lift 10.55 → plant 10.70 | L | (0.80, 30.49) | second stagger step; root (0.20, 2.98, 30.45) |
| C-T5 | lift 10.90 → plant 11.10 | R | (−0.40, 32.04) | yank stumble step forward, the torso 16° ahead of the feet, root (0.20, 2.76, 31.75); both feet lift when τ leaves 11.25 (after the hold) |
| C-T6 | plant 12.25, hold to 12.60 (L) / 12.40 (R) | L / R | L (0.70, 30.70), R (−0.30, 28.80) | first landing, wide (±0.95) so the root touches down at 2.76; crouch to 2.10 with the legs translated 0.66 into the torso |
| C-T7 | R lift 12.40 → plant 12.60, hold to 12.75 | R | (−0.30, 31.60) | driving step; L lifts 12.60; take-off 12.75 from R |
| C-15 | plant 13.20 (τ; real 13.233) | L, R | L (0.70, 33.95), R (−0.30, 33.45) | lands from the hammer leap at root 2.96; shallow crouch to 2.40 (legs translated 0.6) |
| C-17 | lift 13.60 → plant 13.75 | L | (ROOF_HW − 1.05, 33.40) | step to the edge (turning east) |
| C-18 | lift 13.90 → plant 14.05 | R | (ROOF_HW − 1.95, 34.40) | stomp stance root (ROOF_HW − 1.50, 2.95, 33.90), yaw 270 |
| C-19 | R lifts 14.20, **plants 14.75** | R | (ROOF_HW − 0.20, 34.40): the declared edge contact | ≥ 0.5 from `palm_L` (gone at 14.72); see §5.5 |
| C-T8 | R lift 15.05 → plant 15.25; L lift 15.30 → plant 15.50 | R / L | R (1.60, 34.30), L (1.10, 34.95) | steps back from the edge |
| C-T8 | R lift 15.75 → plant 15.95; pivot on L | R | (0.10, 33.85) | turn to face north; stance root (0.60, 2.92, 34.40) |
| C-24 | R lift 16.20 → plant 16.35; L lift 16.40 → plant 16.50 | R / L | R (0.10, 35.45), L (0.90, 36.45) | twin-yank stagger; root (0.40, 2.89, 36.00); both lift when τ leaves 17.00 (after the hold) |
| C-27 | 17.50–17.65, then hold to 28.50 | `back` = Torso (0, 0, +0.5) | (0.00, 0.00, 19.00) → (0.00, 0.00, 16.00) | **declared slide** 3.0 along −z (ease out2), then hold |

### 3.3 Two-body contacts

| Id | τ | Witness on the receiver (part-local, s = 1) | Train position (s = 1) | Striker | Tolerance | Enforced by | QA |
|---|---|---|---|---|---|---|---|
| C-09 | 9.05–9.15 (pass 9.10) | `missPass` on Spider-Man: head centre + (0.45, −0.05, −1.25) in **train axes** (head-local (0.04, −0.59, −1.19) for the reference slip pose) | (−0.96, 4.34, 35.07); his head centre (−1.41, 4.39, 36.32) | target `Right` | air 0.5 ± 0.15 at every frame of the window (measured 0.43–0.57) | target `strike` Right → `missPass`, window 0.10 | ANI-11 |
| C-10 | 9.40 | `forearm_R` = target Right Arm (0, −0.75, +0.5) | (−1.11, 3.79, 33.76) | Spider-Man `Left` (M1) | ≤ 0.25; penetration ≤ 0.1 | Spider-Man `strike` Left, window 0.08 | ANI-10 |
| C-11 | 9.70 | `guardCentre` = target Right Arm (−0.3, −1.0, 0) (inner edge of the right fist, centre of the guard) | (−0.48, 3.85, 33.56) | Spider-Man `Right` (M2) | ≤ 0.25 | strike Right, 0.08 | ANI-10 |
| C-12 | 10.40 (hold 2f) | `forearmMid_R` = target Right Arm (0, −0.6, +0.5) in `GUARD_MID` | (−1.06, 2.88, 33.08) | Spider-Man `RLeg` (M3 heel) | ≤ 0.25, hold 2 frames | strike RLeg, 0.10, hold 2 | ANI-09, ANI-10 |
| C-13 | 11.25 (hold 2f) | `chinLine_L` = target Torso (−0.45, 0.85, −0.5); `chinLine_R` = Torso (+0.45, 0.85, −0.5) | (0.62, 3.45, 32.45) and (−0.28, 3.38, 32.46) | Spider-Man `Right`→`chinLine_L`, `Left`→`chinLine_R` (M4) | ≤ 0.25 each, hold 2 | two strikes, 0.10, hold 2 | ANI-10 |
| C-14 | 12.95 (hold 2f) | `shoulderTop_L` = Spider-Man Torso (−1.25, 1.0, 0.1); `shoulderTop_R` = Torso (+1.25, 1.0, 0.1) | (−1.05, 3.80, 34.41) and (1.45, 3.80, 34.41) | target `Right`→`shoulderTop_L`, `Left`→`shoulderTop_R` | ≤ 0.3 each, hold 2 | two target strikes, window 0.12, hold 2 | ANI-10 |
| C-25 | 17.00 (hold 3f) | `chest_L` = target Torso (+0.5, 0.35, −0.5); `chest_R` = Torso (−0.5, 0.35, −0.5) | (−0.10, 3.15, 36.55) and (0.90, 3.15, 36.55) | Spider-Man `RLeg`→`chest_R`, `LLeg`→`chest_L` | **≤ 0.2** each, hold 3 frames | two strikes (C2), window 0.12, hold 3 | ANI-09, ANI-10, CON |

Every witness name above is added to the C7 witness tables. Spider-Man's table gains `missPass`, `shoulderTop_L` and `shoulderTop_R`. The target's table gains `forearm_R`, `forearm_L` (mirror (0, −0.75, +0.5) on Left Arm), `guardCentre`, `forearmMid_R`, `forearmMid_L`, `chinLine_L`, `chinLine_R`, `chest_L` and `chest_R`, plus C7's required names (`chin` = Head (0, −0.6, −0.3)). The `missPass` offset is the only one defined in train axes about a part centre. C7's actor refs are part-local, so this needs an `offSpace = "train"` field (⟂C7). The part-local equivalent above is exact only for the reference slip pose.

### 3.4 Per-frame witness windows

The τ clock freezes during the holds, so frames inside a hold repeat the contact position.

**C-09, the near miss** (s = 1). Fist end centre and its air to the head sphere, from `c09final.py`:

| τ | 9.0500 | 9.0667 | 9.0833 | **9.1000** | 9.1167 | 9.1333 | 9.1500 |
|---|---|---|---|---|---|---|---|
| fist (x, y, z) | (−1.43, 4.57, 34.15) | (−1.34, 4.48, 34.48) | (−1.18, 4.39, 34.78) | (−0.96, 4.32, 35.05) | (−0.68, 4.26, 35.27) | (−0.36, 4.22, 35.43) | (−0.02, 4.20, 35.52) |
| air | 1.07 | 0.77 | 0.60 | **0.57** | 0.48 | 0.43 (min) | 0.56 |

The fist sweeps west to east in front of his face at 0.28–0.34 studs/frame (19 studs/s). The minimum air (0.43) is two frames after 9.10. QA-ANI-11 (0.35–0.65) passes at every frame. Before 9.05 the fist is behind the target's head (cocked) and in slow motion, so its air is greater than 1.5.

**C-10, C-11 and C-12.** The guard witness is static (≤ 0.01/frame) for the 6 frames before each contact, because the target holds its guard and its root. From the contact frame the block impact moves the witness back along −z by the declared slide (0.15 or 0.30 over 6–7 frames: 0.025–0.043/frame). The forearm recoils up and back by up to 0.12/frame through the BlockBreak layer. At C-12 the 2-frame hold freezes everything for frames 624–625.

**C-13.** The target holds the `YANKED` lean from 11.10. Both chin-line witnesses are static (≤ 0.02/frame) for frames 669–674, then held for frames 675–676. They then rise at the launch velocity (18 studs/s = 0.30/frame) from τ 11.25.

**C-14.** Both witnesses ride Spider-Man's rising root (+0.03/frame, frames 774–776). The target's fist ends arrive from above-south at ≤ 0.30/frame:

| Frame | Fists above the witness |
|---|---|
| 775 | 0.45 |
| 776 | 0.18 |
| **777** | on the witness (≤ 0.3) |
| 778 | held (hold frame) |
| 779 (τ 12.9667) | drop with his Heavy2 at the start of the knock (−y 0.08/frame) as both target fists release |

**C-25.** The target stands staggered (root still from 16.55), so both chest witnesses are static (≤ 0.01/frame) for frames 1014–1019. They are held for frames 1020–1022 (the 3-frame hold). They then leave at the flight velocity (−34 studs/s z, 0.57/frame).

## 4. The target's performance, B1–B16

The complete data is in §8. This section explains it beat by beat. Root keys use C7's tuple `{t, pos, yaw, pitch, roll, ease}`, where the ease on a key shapes the segment that ends at that key.

### 4.1 Root segments (one per frame, tiling 0–28.50)

| Seg | τ | Kind | Content |
|---|---|---|---|
| R1 | 0.00–5.40 | keys | hold (0.30, 2.91, 27.40), yaw 0 |
| R2 | 5.40–6.00 | keys | turn over the left shoulder: (0.30, 2.91, 27.40) yaw 0 → 5.70 (−0.10, 2.94, 27.45) yaw 95 → 6.00 (−0.20, 2.92, 28.30) yaw 180 (`smooth`); peak root yaw 9°/frame |
| R3 | 6.00–7.30 | keys | 6.45 hold → 6.60 (−0.20, 2.92, 29.40) → 6.80 hold → 6.95 (−0.20, 2.83, 30.75) → 7.30 hold |
| R4 | 7.30–9.10 | keys | wind-up 7.75 (−0.20, 2.94, 30.75), the coil raising the root; lunge with authored slow motion, root height following the planted front leg: 7.85 (z 30.91, y 2.78), 7.95 (31.74, 2.62), 8.05 (32.26, 2.87), 8.95 (33.01, 2.92), 9.05 (33.31, 2.86), **9.10 (0.25, 2.83, 33.40)** |
| R5 | 9.10–10.40 | keys | recovery 9.35 (−0.05, 2.99, 32.30); slides 9.50 (z 32.15) and 9.80 (z 31.85); hold to 10.40 |
| R6 | 10.40–11.25 | keys | stagger 10.70 (0.20, 2.98, 30.45); hold to 10.85; yank stumble 11.10 (0.20, 2.76, 31.75); hold to 11.25 |
| R7 | 11.25–12.25 | ballistic | p0 (0.20, 2.76, 31.75), v0 (0, 18, −2), g 36, rot0 yaw 180, spin about local +X **1 turn** (`smooth`): the back-flip. Apex 11.75 at (0.20, 7.26, 30.75), i.e. 4.5 above the launch. Lands 12.25 at (0.20, 2.76, 29.75). |
| R8 | 12.25–12.75 | keys | crouch 12.40 (0.20, 2.10, 29.80) → driving step 12.60 (0.20, 2.61, 31.15) → take-off 12.75 (0.20, 2.96, 31.55), end velocity (0, 8.10, 4.75) |
| R9 | 12.75–13.20 | ballistic | p0 (0.20, 2.96, 31.55), v0 (0, 8.10, 4.75), g 36, yaw 180, no spin. At **12.95: (0.20, 3.86, 32.50)**. Apex 12.975, lands 13.20 at (0.20, 2.96, 33.69). |
| R10 | 13.20–15.70 | keys | land crouch 13.35 (0.20, 2.40, 33.75) → rise 13.60 (0.30, 2.96, 33.80) → 13.75 (ROOF_HW − 2.20, 2.95, 33.85) yaw 225 → 14.05 (ROOF_HW − 1.50, 2.95, 33.90) yaw 270 → 14.50 (ROOF_HW − 1.60, 2.98, 33.90) → stomp 14.75 (ROOF_HW − 1.25, 2.77, 33.95) → 15.00 (ROOF_HW − 1.20, 2.85, 33.95) → 15.25 (1.90, 2.92, 34.20) yaw 240 → 15.50 (1.10, 2.92, 34.35) yaw 210 → 15.70 (0.70, 2.92, 34.40) yaw 200 |
| R11 | 15.70–17.00 | keys | 16.15 (0.60, 2.92, 34.40) yaw 180 → 16.20 hold → 16.35 (0.40, 2.92, 35.20) → 16.50 (0.45, 2.90, 35.95) → 16.55 (0.40, 2.89, 36.00) → 17.00 hold |
| R12 | 17.00–17.50 | ballistic | p0 (0.40, 2.89, 36.00), v0 (−0.80, 4.22, −34.0), g 36, yaw 180, spin about local +X **0.25 turn** (`out`): lands flat on its back at (0.00, 0.50, 19.00). Over the car gap (τ 17.39) the root is at y 1.85 and the lowest part at 1.2. |
| R13 | 17.50–28.50 | keys | (0.00, 0.50, 19.00) yaw 180 pitch 90 → 17.65 (0.00, 0.50, 16.00) (`out2`, the declared skid) → hold to 28.50 |

Boundary continuity (C7 validator rule 7):
- R8→R9 ends with the leap velocity, so the boundary is continuous.
- R6→R7 (11.25) and R11→R12 (17.00) are **impulse boundaries**: velocity jumps from rest to the launch velocity at a hit, inside a hit-stop hold. The brief's own design implies these jumps.
- Proposal ⟂C7: a boundary flag `impulse = true` that exempts these two boundaries from the 5 % velocity rule, as QA-ANI-04 already exempts contacts. The alternative is a 3-frame keys ramp (360 and 680 studs/s²) that reads as mush. See Open question 1.

**Gravity.** The brief's own launch numbers (up 18 studs/s, apex 0.5 s later, 4.5 high) imply 36 studs/s². This chapter therefore uses **g_t = 36** for all three target arcs, so that one body has one gravity. With g = 36 the kick flight's vertical speed is 4.22, not the brief's "≈ 9". At 9 up the target would still be 2.4 above the roof at 17.50.

### 4.2 Layer stacks per beat

Evaluation order: base keys → clips → overlay keys → noise. Masks use C7 names.

**B1–B4, the rider (0.00–5.45).**
- Keys `T_RIDER` (full, override, 0.00–5.45, blendOut 0.25).
- Clip `TacPack323/StanceB` (from 0, speed 0.8, loop, mask `{"Right","Left"}`, weight 0.35): life in the arms.
- Noise on Root (0.8°, 1.3 Hz, seed 31): wind buffet.
- Head scan: keys on `head`, 0.90 Neck yaw −30 → 1.20 +30 → 1.50 0 (`smooth`).

**B5, the turn and approach (5.40–7.75).**
- Keys `T_RIDER` → 5.70 `T_TURN` → 6.00 `T_READY` (full).
- Two `T_STRIDE_R` / `T_STRIDE_L` passing-step keys: 6.45–6.60 (peak 6.55) and 6.80–6.95 (peak 6.90). The swing hip goes −16° → +30° → +20°, the arms counter-swing ±15° on top of the guard, and the torso dips 0.04 at the passing frame.
- Wind-up keys 7.30 `T_READY` → 7.60 `T_COCK` (`smooth`) → 7.75 `T_COCK` (hold).
- `look` at Spider-Man's head from 5.40 (lead 6 frames, maxYaw 80, rootShare 0.2): the head finds him before the body turns. Head-before-body is also the vault's searching-attention lesson (`…Cinematic acting and aftermath studies/Betrayed - keeping aftermath active through searching attention.md`).

**B6, the lunge and the hook (7.75–9.35), slow motion authored directly.** The world runs at 10 % over 7.95–9.05 (brief §4.4). The target's keys are placed so that its natural lunge (0.45 s of natural time from 7.75 to 9.10) is spread over the real window:

| Natural time | 0 | 0.10 | 0.20 | 0.255 | 0.345 | 0.40 | 0.45 |
|---|---|---|---|---|---|---|---|
| τ | 7.75 | 7.85 | 7.95 | 8.05 | 8.95 | 9.05 | 9.10 |

The key poses:
- `T_COCK` 7.75.
- `T_HOOK_MID` 8.60 (still in the slow motion). The torso uncoils, the right arm swings out at shoulder height and the fist comes around behind his left (west) side.
- `T_HOOK_PASS` 9.10.

The right arm is steered by a `strike` constraint to `missPass` (t 9.10, window 0.10). The torso pitches into the punch; Root yaw +35° drives the right shoulder forward. The left arm pulls back; the rear leg trails in the air.

`T_RECOVER` = `GUARD_HIGH` by 9.35 (`out`). It replaces the brief's `BlockStart` (§2.3).

**B7, the guard sequence (9.35–10.85).**
- Base `GUARD_HIGH` keys, with noise (Root 0.6°, 0.5 Hz breathing).
- Block impacts use clip `TacPack323/BlockBreak` from 0, speed 1, mask `{"Root","Neck","Right","Left"}`:
  - jab: 9.40–9.85, weight 0.45, blendIn 0.05, blendOut 0.20;
  - cross: 9.70–10.15, weight 0.55, same blends.
- The two declared slides run alongside (§3.2).
- 10.00–10.20: keys `GUARD_HIGH` → `GUARD_MID` (`smooth`), root drop 0.1. The target sees the spin coming and covers its body: a defensive choice the audience can read.
- Guard break at 10.40:
  - Clip `HitPack323/Medium1` from 0, speed 1, 10.40–10.85, mask `{"Root","Neck","Right","Left"}`, weight 1, blendIn 0.03, blendOut 0.15. A Root share of 0.7 is applied through a Root-only overlay at −0.3, so the twist is about 40° and the planted legs never twist more than 40°.
  - Clip `TacPack323/BlockBreak` from 0, mask `"arms"`, weight 0.6, 10.40–11.00: the forearms flung open.
  - Keys `T_STAGGER` at 10.70.

**B7, the yank and the uppercut (10.75–11.25).**
- W-P sticks at 10.75 on `chest` = Torso (0, 0.35, −0.5), at (0.20, 3.33, 30.95).
- Yank at 10.85: clip `HitPack323/Light1` from 0, mask `{"Root","Neck"}` (its leg keys conflict with the plants), weight 1, 10.85–11.10. Then keys `YANKED` 11.05–11.25. The stumble step is in §3.2 (C-T5).
- Arms open (`YANKED` arms out ±35–40°): the chin line is exposed.

**B7 into B8, the launch and the cat landing (11.25–12.75).**
- Clip `HitPack323/Heavy1` from 0, speed 1, mask `{"Neck","Right","Left","RLeg","LLeg"}` (the body rotation comes from R7's spin), 11.25–11.75, blendIn 0.03.
- Keys `T_TUMBLE` 11.60–12.05 (chin tucked, legs pitched up toward the chest for the flip).
- Keys `T_LANDPREP` 12.05–12.25 (legs down, arms out).
- Keys `T_LAND_CROUCH` 12.25–12.40: the owner's tucked-leg crouch. The root key drops to 2.10; the pose carries no Root translation. Both legs are translated up into the torso by t = (1 + √(4 − d²)) − y_root, where d is each sole's front/back offset from its hip. That is 0.66 at y 2.10 with d 0.95, so the planted rigid legs still reach the roof. The same rule gives the 0.6 of `T_LAND_CROUCH_B` (y 2.40, d 0.25). The front leg is pitched into the torso, hip roll ≤ 8°, one arm out toward the roof. It replaces `MovePack323/Land`, which rolls the torso 64–70° and splays a hip 25° (§0).
- 12.40–12.80 `T_HAMMER_RAISE`: both arms straight overhead, back arched 10°, the driving step under it.

**B8, the hammer (12.75–13.25).**
- Keys `T_HAMMER_RAISE` (12.75) → `T_HAMMER_STRIKE` 12.95 (`in`). The Root joint goes +10° → −60° (the dive) and the arms swing down through 9 frames (≤ 7°/frame per joint).
- Two `strike` constraints, Right → `shoulderTop_L` and Left → `shoulderTop_R` (t 12.95, window 0.12, hold 2), take the fist ends exactly onto his shoulders. The solved shoulder angles are (119.3, 59.0, −0.2) and (119.3, −59.0, 0.2).
- 13.00–13.20: keys back to `T_LANDPREP` (Root −60° → −10°, arms releasing up and out), then `T_LAND_CROUCH_B` 13.20–13.40 (the shallow crouch; the narrow landing stance needs only 0.6 of leg translation), then `T_READY` by 13.65.
- `look` at Spider-Man's head 11.75–13.20.

**B8, the edge and the stomp (13.60–15.00).**
- Keys `T_READY` → `T_STOMP_CHAMBER` 14.50 (the right hip X +70°: the whole rigid leg pitched up and forward, torso back 10° as counterweight, head down at his hand) → `T_STOMP_DOWN` 14.75 (`in`, 15 frames) → `T_JARRED` 14.90 → `T_READY` 15.20.
- `look` at `palm_L` of Spider-Man 13.60–14.7167 (frame 883), then at his head 14.90–15.40 (lead 3 frames, maxPitch 60: it looks up as he sails over).

**B9–B10, the turn, the twin yank and the kick (15.00–17.50).**
- Steps (§3.2, C-T8) with keys `T_READY`.
- Twin lines stick at 16.10 on `chest_L` and `chest_R` (shared with C-25), at (0.10/1.10, 3.27, 34.90).
- Yank at 16.20: clip `HitPack323/Light2` from 0, mask `{"Root","Neck"}`, 16.20–16.45. Then keys `KICKED` 16.40–17.00 (torso forward 10°, arms out-forward, off balance).
- Kick at 17.00:
  - Clip `HitPack323/Middle` from 0, **speed 0.75**, mask `{"Neck","Right","Left","RLeg","LLeg"}`, 17.00–17.50, blendIn 0.03 (the hold shows the first frame), blendOut 0.08.
  - Overlay keys `T_FLIGHT` 17.10–17.45, weight 0.5: legs swinging up over the hips as R12 rotates the body 90° back. This is the "half tumble" read.

**B10–B16, lying, pinned, cocooned (17.50–28.50).**
- Clip `HitPack323/DownedHit` from 0, speed 0.85, mask `{"Neck","Right","Left"}`, 17.50–19.35 (its last frame is reached at 19.36 and held).
- Base keys `T_LYING` for the legs (17.50 jolt key `T_LYING_JOLT` at 17.60: legs bounce up 25°, back by 17.75).
- From 19.35:
  - hold DownedHit's last frame through a `T_LYING` key;
  - clip `HitPack323/Stunned` (loop, mask `"head"`, weight 0.4): the head lolls (brief S11a);
  - noise on Root (0.5°, 0.3 Hz): breathing.
- 20.1167 pin shot (frame 1207): keys `T_PINNED` at 20.20 (head lifts, arms jerk out 12°), settles by 20.45.
- 21.00–21.60 struggle: keys `T_STRUGGLE_A` / `T_STRUGGLE_B` alternating every 0.15 s (21.00, 21.15, 21.30, 21.45), then `T_LYING` at 21.60. The steps are ≤ 25° per joint over 9 frames.
- 25.40–25.60: `T_COCOONED` (arms to the sides, legs together) before W.cocoon wraps at 25.60. It stays still to 28.50 (noise 0.4°).
- `look` at Spider-Man's head 20.00–20.30 (the zip passing over). Its head turns to follow the shadow overhead: the dazed enemy still notices.

### 4.3 Hit reactions: direction logic

The rule follows `A.Pick`: side 1 when the attacker is on the victim's right. Two refinements:
1. A **pull** twists the victim *toward* the line. Use the Light variant whose Root yaw points at the line's far end: Light1 yaws +8° (to its left), Light2 −8° (to its right).
2. A **blocked** blow is not a hit. It plays the block impact, as `Anim323` itself does.

| Blow | τ | Attacker in the target's root space | A.Pick would give | Used | Why |
|---|---|---|---|---|---|
| Jab, cross | 9.40, 9.70 | front, rx ≈ +0.7 (he is west = its right) | Light1/Medium1 | BlockBreak first half, weight 0.45 / 0.55 | blocked |
| Spin heel | 10.40 | front, rx ≈ +0.45 | Medium1 | **Medium1** + BlockBreak (arms) | A.Pick agrees; the guard breaks |
| W-P yank | 10.85 | line from his right wrist (x ≈ +1.0) pulls north-east, toward the target's front-left | — | **Light1** | twists toward the line |
| Uppercut | 11.25 | front, centred (rx ≈ 0.01) | Middle | **Heavy1** (no Root) | Middle is kept for the finisher; side 1 matches rx ≥ 0 |
| Hammer, on Spider-Man | 12.95 | target front-above, centred | Middle | **Heavy2** (C2) | forced: the knock must go east (his right), toward the camera-side edge. Heavy2 pushes the head +0.48 to the victim's right and down. |
| Twin yank | 16.20 | lines from x ≈ −0.6 pull north-west, toward the target's front-right | — | **Light2** | twists toward the lines |
| Kick | 17.00 | front, centred | Middle | **Middle** 0.75× | A.Pick agrees |
| Slam | 17.50 | ground | — | DownedHit 0.85× | the game's launched-knockdown clip |

No runtime mirroring is needed: the HitPack 1/2 pairs are already mirror images, and `mirror = false` everywhere. The brief's prose assigned Light2 to the web-pull and Light1 to the twin yank. With the measured ±8° yaw that would twist the target away from the line (deviation 9).

## 5. The two-body set pieces

### 5.1 The near miss (C-09)

**Why not `Slash1`.** Decoded, its strike ends at the attacker's belly height (root y −0.4…−0.6), so it can never pass at head height. It rotates Root yaw 86° in 0.067 s (4 frames over 30° at 1×). Its split legs cannot both plant. Mapping it to the brief's beats also fails: played at 1× from 7.30, its measured impact frame (0.392) arrives at 7.69, 1.4 s before the locked fist pass at 9.10. The hook is therefore authored with keys and steered by a strike constraint, as the R6 punch study recommends: support first, the body leads the fist, and the miss preview is part of the design (`02 R6 Animation/Development Encyclopedia/Combat Animation Studies/Production Lab/01 Build an R6 punch from support through recovery.md`).

**Geometry (s = 1).**
- Spider-Man's reference slip at 9.10 (C2 must reproduce the head position, not necessarily these angles):
  - root (−1.00, 3.00, 35.95);
  - Root (12, 0, 16): 12° back, 16° to his left (west);
  - Neck (8, −15, 0);
  - head centre at **(−1.41, 4.39, 36.32)**, tolerance ±0.08 in x and z, ±0.05 in y.
- The target's lunge root is (0.25, 2.83, 33.40). Its right fist passes `missPass` = (−0.96, 4.34, 35.07) at 9.10, travelling west to east, 1.25 in front of his face, and is 0.45 east of it at the pass.
- Clearances: no body overlap (target torso and legs ≥ 0.6 from him). The front-foot plant at (0.55, 32.60) is 2.7 from his nearest sole.
- The fist passes between his face and the east camera in frames 546–549, which is what S06 asks for.

**Why the brief's numbers could not work.** At 7.85 the target was 5.4 from him. R6 reach (2.2 from the root including a 35° yaw) cannot close that without travel. This chapter therefore:
- moves the two approach strides to land the stance root at 30.75;
- lunges 2.85 over 0.45 s of natural time;
- plants the front foot at 7.95, not 7.85: at 7.85 the foot would have to be 1.7 ahead of the root, beyond the rigid leg.

### 5.2 The guard sequence (C-10 to C-12)

It reads as a fighting conversation, each beat answering the last (`Combat Animation Studies/Anime and Fighting Games/04 Naruto and Sasuke - purposeful hand-to-hand choreography.md`):
- the target covers high;
- the left jab lands on the outer face of its right forearm;
- the right cross goes "down the middle" into the inner edge of the right fist, where the two fists meet;
- each impact pushes it back on its feet (declared slides 0.15 and 0.30);
- it reads the spin and drops to `GUARD_MID`;
- the heel smashes the dropped right forearm and the guard breaks.

The two hands are distinct (left jab, right cross), and the non-striking arm holds its own guard role (`…Animation Direction/02 Give compact R6 punch combinations a clear vocabulary.md`).

| | Spider-Man's required root (C2) | Target root | Re-aim at s = 1 |
|---|---|---|---|
| C-10 jab (M1 at 0.10) | (−0.76, 2.93, 35.75) | (−0.05, 2.99, 32.30) | 0.1° |
| C-11 cross (M2 at 0.11) | (−0.70, 2.94, 35.88) | (−0.05, 2.99, 32.15) | 0.1° |
| C-12 heel (M3 at 0.167) | (−0.50, 2.96, 35.27) | (−0.05, 2.99, 31.85) | 0.1° |

The root heights 2.93–2.96 are the exact zero-re-aim values. A standing root of 3.0 is allowed with ≤ 5° re-aim. Spider-Man steps from his slip position (−1.30, 36.00) east 0.54 and in 0.25 into the jab. He settles 0.13 back for the cross (its reach is 0.36 longer and the target slid 0.15), and steps in 0.6 during the spin.

C-12 satisfies the owner kick standard (`02 R6 Animation/Development Studies/Animation and rigging/R6 crouches and kicks owner standard.md`):
- 0.29 s of anticipation (9.95–10.24);
- M3's root yaw sweep > 300°;
- a 2-frame contact hold (the hit-stop);
- recovery by 10.70 to his planned stance at (−0.40, 35.10).

### 5.3 The uppercut launch (C-13)

- The target is yanked into a forward stumble: `YANKED`, torso 16° forward, head down, arms open.
- M4's two fists rise into the chin line at 11.25, 2-frame hold. Spider-Man's required root is (0.21, 2.64, 34.34) for zero re-aim (2.78 with a 5° down re-aim): his anticipation crouch (10.95–11.13) rises through the contact.
- The launch (R7) is a clean ballistic arc with one full backward somersault. The apex is 4.5 above the launch at 11.75, as in the brief, with only 1.0 of backward drift; the brief's 2.5 would put the landing 7 studs from him.
- The target lands on its feet at 12.25, facing him, in a tucked crouch.
- The 2-frame hold at 11.25 freezes the contact pose. The impulse boundary (§4.1) starts the climb on frame 677.

**Why a land-and-pounce.** The brief's single arc cannot exist: an apex at 11.75 with contact at 12.95, where the hammer's root (3.86) is *higher* than the launch root (2.76), has no real-gravity solution. With apex time 0.5 and contact 1.7 after launch, y(1.7) = y₀ − 0.595·g < y₀ for every g > 0. This chapter keeps every locked event (uppercut 11.25, apex 11.75 ±0.05, hammer 12.95, edge catch 13.30) with two honest arcs and a planted landing between. The vault calls this connecting a grounded recovery to the next attack (`…Cutscene contact and continuity studies/Dragons - connecting a grounded recovery to the next attack.md`).

### 5.4 The hammer (C-14)

From the top of its pounce (R9: apex 12.975, root (0.20, 3.86, 32.50) at 12.95), the target dives. Its Root joint is pitched 60° forward and both fists come down onto his shoulder tops.

Spider-Man's required state at 12.95 (contact wins over C2):
- root (0.20, 2.80, 34.40), rising out of `READY_LOW`;
- torso pitch ≤ 10° (5° solved);
- head centre (0.20, 4.29, 34.40).

He is "just starting to spring". A deeper crouch puts his head into the target's torso.

**Measured clearances:**
- the target's arms bracket his head with 0.198 of air;
- target torso to his head: 0.238;
- fist shell error 0.05 (inside the 0.3 tolerance);
- target legs > 1.9;
- no overlap.

The bodies differ in height by 1.1 and the higher body owns the action. The SM2 reveal frames show the same staging: two airborne partners at clearly different heights, the upper one carrying the next contact (viewed `…/Frames/spider-rescue-impact/00567.750s.jpg`).

**After the hold:**
- Spider-Man takes Heavy2 and is thrown east: he crosses the roof edge at 13.15 and his left palm catches at 13.30 at (ROOF_HW − 0.30, 0, 34.40).
- The target's arc carries it north over the space he vacates. The parts are ≥ 0.25 apart from frame 779 on, provided C2's knock leaves at ≥ 16 studs/s east.
- The target uprights and lands at 13.20 τ (13.233 real) at (0.20, 2.96, 33.69): C-15, 0.02 from the brief's 13.25.

### 5.5 The stomp and the hand (C-16, C-19)

- **Stance.** The target turns east and stands with its support foot at ROOF_HW − 1.05, the edge rule. Its root is at ROOF_HW − 1.50.
- **Wind-up.** It chambers the whole right leg (14.20–14.50).
- **Stomp.** The leg drives down for 15 frames onto (ROOF_HW − 0.20, 0, 34.40), exactly where his palm was. The body leans in and the root drops to 2.77.
- **Required hand clearance (C-19).** He lets go at 14.72. By 14.75 his left palm must be ≥ 0.5 from the stomping sole's box; 0.8 is preferred.
  - This needs a release flick (left Shoulder Z outward, ≥ 10 studs/s at the hand), because the web line is already hauling him **up** (taut 14.70).
  - C2 owns the flick. The camera S08b/S09 sees the empty metal take the hit, with sparks (C4).

### 5.6 The vault line clearance (QA-WEB-04)

During 14.55–15.20 every target part stays inside the box x ∈ [ROOF_HW − 3.0, ROOF_HW + 0.2], y ∈ [0, 5.2], z ∈ [32.8, 35.3]. The stomp, `T_JARRED` (arms forward-out ±35°, never sideways) and the look-up all fit inside it. For web V to pass ≥ 1 stud from that box:
1. W-V's origin (his right wrist) at 14.55–14.70 is at z ≥ 36.3 (z_hand + 1.9) and outside the car side (x ≥ CAR_HW + 0.3). His body trails north 35° in the wind and his right arm reaches up and back toward the anchor.
2. The line must run north as it rises: the anchor is north of the wrist, so z grows along the line.
   - Rechecked against C4's moved anchor, city (−17.9, 86, 59.1). That is train (−17.9, 28.35, ≈57.2) at fire, receding north at 36 studs/s.
   - Assumed wrist path (C2 confirms): (4.3, −0.5, 36.3) until 14.72, then (4.4, 0.6, 36.4) at 14.80, (4.2, 1.8, 36.5) at 14.90, (3.4, 3.2, 36.8) at 15.00 and (1.0, 5.2, 38.0) at 15.20.
   - Minimum distance from the line to the target box, solved offline: 1.26 at fire, 1.27 at taut, 1.30 at 14.80–14.90, 1.50 at 15.00 and 2.70 at 15.20. QA-WEB-04 passes with 0.26 of margin.
   - The line's elevation falls from 43° to 26° as the anchor recedes. The earlier "≥ 45° rise" rule is withdrawn: the clearance comes from rule 1 and the northward run, not the steepness.
3. His body, hauled up the side and rising backward (14.72–15.20), keeps its torso centre at z ≥ 36.1 whenever x < CAR_HW and y < 5.5, giving ≥ 0.3 of air to the box.

### 5.7 The twin yank and the kick (C-25)

- The target, turned north at (0.60, 34.40), is jerked off balance by two lines (stick 16.10 on `chest_L`/`chest_R`).
- It staggers two planted steps to (0.40, 2.89, 36.00) by 16.55. Its chest plane is then at z 36.55, 4.6 from his spring toe (C-23).
- At 17.00 both of his soles land on the chest witnesses at y 3.15 (≤ 0.2, 3-frame hold).
- The target's reaction is `Middle` at 0.75× (its arms fling, it folds and recoils) on a flat ballistic flight at −34 studs/s, matching the brief's "≈ 33".
- The flight crosses the car gap at τ 17.39 with its lowest part 1.2 above roof level and slams flat on its back at 17.50 at (0.00, 0.50, 19.00).
- The vault's armored-target study separates arrival, established contact and departure (`…Cutscene contact and continuity studies/Spider-Man 2 - keeping an armored target readable through contact and separation.md`; frame 570.500 viewed):
  - the 3-frame hold is the established relationship;
  - the target's 0.5 s flight keeps it in frame long enough to read the result;
  - Spider-Man stops following at 17.05, with no sticky attachment.

### 5.8 The slam and the skid (C-27)

- The target's back witness meets the Nose roof at 17.50 and skids 3.0 along −z (`out2`, 17.50–17.65) to z 16.00. Dust and sparks (C4) are declared with the slide.
- The lying body then spans z 14.5 (head, toward the nose) to 19.0 (soles), clear of the gap (≥ 3.5) and of the cab front.
- The lurch at 17.60 pitches the car; the lying body is in train space and rides it.
- Spider-Man's zip (20.05–20.20) must keep his lowest part ≥ 0.5 above the lying target's highest part (y 1.3 in the DownedHit end pose), so his lowest point stays ≥ 1.8 while over z 13.5–19.5.
- The pin witness for W-N1 is `chest` at (0.00, 1.00, 15.65). The cocoon (C4) is centred on the root (0.00, 0.50, 16.00), extent about 1.4 × 1.4 × 4.6.

## 6. Target-size adaptation

### 6.1 The problem, measured

Shifting the target along z and re-aiming Spider-Man's limbs (brief §9.6 rules 1–3) works at s = 1 but fails elsewhere. At s = 1.3 the guard witnesses rise 1.1 above his jab, and the needed re-aims are 54–115°. At s = 1.6 the shell cannot be met at all (shell errors up to 1.56). The vault predicts exactly this: a taller torso changes shoulder height and longer arms change reach, so validate each supported variant at important poses and author an adaptation rather than hiding the mismatch (`02 R6 Animation/Development Studies/Animation and rigging/Scale variants without stretching contact logic.md`; `…/Two-actor contact as a shared spatial solve.md`).

### 6.2 The rule (composer, at `new()`)

1. `s = clamp(GetScale or torso.Size.Y / 2, 0.8, 1.6)`, logged once if clamped (brief §9.6). All target offsets, pose translations and root keys scale about the roof (y × s; x × s about the car centreline). Root keys' z values do not scale.
2. **Height match.** For each Spider-Man strike k (C-10, C-11, C-12, C-13), read his natural strike end height h_k: the clip end at his authored root at the contact frame. Choose the target's pose parameter p_k that puts the witness at h_k:
   - guards: the shoulder X angle of `GUARD_HIGH`/`GUARD_MID`, clamped to 40–170°, with Y and Z kept;
   - the uppercut: the chin-line band height on the torso front, clamped to torso-local y −0.6…+0.95.
3. **Shell shift.** Solve the smallest z shift Δz_k with |witness − pivot| = L within 0.02. Apply it through C7's `scaleShift` keys, which re-solve before each contact inside the target's non-planted intervals.
4. **Slides absorb the differences.** The declared block slides become z_k − z_(k+1). If a slide would reverse (the target pressing in) or fall under 0.05, it is cancelled (hold). Up to 0.3 of the deficit then goes into Spider-Man's step-in before the next strike (C2). This is the one place where his motion changes with scale (deviation 12).
5. **Target strikes and arcs.** For the target's own contacts (C-09, C-14) and its arcs, solve the target root against Spider-Man's fixed geometry:
   - C-09: lift the root so the arm elevation at the pass is ≤ 50°.
   - C-14: keep the arm and head clearance ≥ 0.12; the shoulder witnesses move outward to ±(1.25 + 0.6(s − 1)) so wider fists clear his head.
   - Launch R7: v0 is unchanged and p0 scales.
   - Pounce R9: v_y solves y(12.95) = y_c(s); landing time = the first frame its lowest sole reaches the roof (C-15 moves up to ±0.1).
   - Kick flight R12: v_y = 9.0 − 4.78 s, v_z = (19.0 − z_root)/0.5.
   - Lying root y = 0.5 s; the skid stays 3.0.
6. **Residual target.** Every contact within its tolerance (0.25; 0.2 for C-25; 0.3 for C-14) and every re-aim ≤ 30°. If a solve fails, the harness reports `C3-SCALE-FAIL <contact> <s>` and the composer uses the s = 1 relative pose scaled about the receiver's witness. This is the truthful fallback.

### 6.3 Worked examples (solved with `scale_final.py` and `scale3.py`)

**Spider-Man's strikes.** Each cell is pose parameter / Δz / re-aim:

| s | C-10 jab | C-11 cross | C-12 heel | C-13 uppercut (R / L fist) |
|---|---|---|---|---|
| 0.8 | arm X 170° / +0.73 / 10.1° | 170° / +0.51 / 8.9° | 127° / +0.53 / 12.6° | band +0.95 / +0.11, +0.22 / 25.9°, 20.9° → with his crouch 0.45 lower at contact: ≤ 12° |
| 1.0 | 135° / 0 / 0.1° | 135° / 0 / 0.1° | 95° / 0 / 0.1° | +0.90, +0.75 / −0.08, +0.08 / 0.8°, 1.2° |
| 1.3 | 100° / −0.47 / 13.1° | 99° / −0.27 / 6.1° | 50° / +0.23 / 14.1° | +0.05, −0.10 / −0.03, +0.14 / 5.2°, 6.4° |
| 1.6 | 74° / −0.34 / 25.5° | 72° / 0.00 / 12.0° | 40° (clamp) / +0.55 / 25.2° (heel aims +0.57 up) | −0.50, −0.60 / 0.00, +0.21 / 10.1°, 11.4° |

Stance roots per contact (z_10, z_11, z_12) and the resulting slides:
- 0.8: 33.03, 32.66, 32.38 → slides 0.37, 0.28.
- 1.0: 32.30, 32.15, 31.85 → 0.15, 0.30.
- 1.3: 31.83, 31.88, 32.08 → both slides cancelled; his step before the cross shortens by 0.05 and before the heel by 0.20.
- 1.6: 31.96, 32.15, 32.40 → slides cancelled; his steps shorten by 0.19 and 0.25.

**The target's strikes and the kick:**

| s | C-09 target root (lift) / air | C-14 target root / Root pitch / witness x / head air | C-25 chest (y, z) / target root z | Kick flight v0 |
|---|---|---|---|---|
| 0.8 | (0.20, 3.10, 33.81), lift +0.90: a leaping hook / 0.51 | (0.20, 3.30, 33.00) / −40° / ±1.25 / 0.21 | 2.52, 36.55 / 36.11 | (−0.64, 5.18, −34.2) |
| 1.0 | (0.25, 2.83, 33.40) / 0.57 (min 0.43) | (0.20, 3.86, 32.50) / −60° / ±1.25 / 0.20 | 3.15, 36.55 / 36.00 | (−0.80, 4.22, −34.0) |
| 1.3 | (0.33, 3.58, 32.16) / 0.62 | (0.20, 3.50, 31.75) / −60° / ±1.43 / 0.23 | 4.10, 36.55 / 35.84 | (−1.04, 2.79, −33.7) |
| 1.6 | (0.40, 4.40, 31.44); arm 8° down / 0.46 | (0.20, 5.50, 33.25) / −30° / ±1.61 / 0.22 | 5.04, 36.55 / 35.67 | (−1.28, 1.35, −33.3) |

### 6.4 What changes on screen (notes for C1, C2 and C4)

- **0.8.** The hook becomes a small leaping hook (a hop of 0.9). The uppercut lands under the jaw with Spider-Man crouched lower. The target's head in the S05–S07 two-shots is about 0.9 lower than his. C1: no change.
- **1.3.** The guard sits at chest height of a taller body, the uppercut hits the sternum, and the hammer dives more steeply. C1: raise the S07/S08a aim height by 1.5·(s − 1) = +0.45; the target's head reaches about 5.8.
- **1.6.** The giant blocks low (forearms at its belly = his face height). The uppercut hits its stomach. The flying kick must peak higher: his soles at 5.04 at contact, his parabola apex about 1.9 above the brief's (C2). The hammer comes almost straight down from 5.5.
  - C1: aim +0.9 in S07–S10b. S10b's push-in end K must use the scaled chest witness. Check that the target's head (about 7.1) stays inside the letterbox at 16:9, or widen by 4°.
  - C4: hit stacks sit on the witnesses, not part centres, so they scale with them.
- **All scales.** The lying target's length is 4·s: its soles reach z 19.0 + 3(s − 1) — 20.8 at 1.6, still 1.8 from the gap. The cocoon extent scales by s.

### 6.5 The scale test list (for C8)

Run the harness at s = 0.8, 1.0, 1.3 and 1.6 with a plain R6 double, then at 1.0 with three costume extremes:
- a cape (Superman);
- a bulky armour (Doomsday-style block avatar);
- a held weapon (Joker's crowbar).

Record:
- every C-row's residual and the re-aim angle;
- QA-ANI-12 overlap on the six R6 parts;
- a still at each contact frame from the shot camera and from a side diagnostic camera;
- a note whether any prop visibly passes through the other body. A prop overlap is reported, never "fixed" by hiding the prop.

## 7. Collision and penetration rules

| Surface | Rule | Exceptions | QA |
|---|---|---|---|
| Roof (y = 0, flat part) | sole penetration ≤ 0.1; no other part below y −0.05 while standing; lying back witness at y 0 ± 0.08 | none | ANI-07, ANI-13 |
| Roof edges (x = ±ROOF_HW) | sole centres within ROOF_HW − 1.0 | C-19 stomp sole at ROOF_HW − 0.2; C-16 palm at ROOF_HW − 0.3 | ANI-05 |
| Car gap [22.59, 23.39] and car ends | no sole centre in (21.49, 24.49); airborne bodies over the gap keep the lowest part ≥ 0.5 above y 0 (the target's flight: 1.2) | none | ANI-13 |
| Car side walls (x = ±CAR_HW) | bodies ≥ 0.1 outside the side surface | C-20 soles ≤ 0.1 on it | ANI-13, ANI-10 |
| Windshield / nose front | Spider-Man's back ≤ 0.3 from the glass (C-30) and never inside it; the lying target clear of the cab glass (z ≥ 13.6 at all scales) | none | ANI-13 |
| Undercarriage / beam | no body part below the roof plane except Spider-Man's hanging body outside the side (13.30–14.95) | his toes brushing the undercarriage are a declared spark FX contact, not a penetration (≤ 0.05) | ANI-13 |
| City (walls, cornices, lamps) | the target never leaves the train; Spider-Man's off-train arcs (S03–S04, the knock east 12.95–13.30) stay ≥ 0.5 from any city part (the knock stays inside x ≤ CAR_HW + 1.5). The live city meshes cannot be raycast (CanQuery false, box collision), so every city clearance is baked offline from the mesh bounds and the heightmap, never queried at runtime. | none | ANI-13 |
| Other actor | parts ≥ 0.15 apart outside contact windows; at contacts the touching parts may overlap ≤ 0.1 (penetration) and other parts ≥ 0.15 | none | ANI-12 |
| Webs | QA-WEB-04 (§5.6); W-P and W-Y end on `chest`/`chest_L`/`chest_R` and are cut, never left attached, after their release | — | WEB-01, WEB-04 |

The composer must not enforce these by pushing bodies at runtime. They are authoring guarantees checked by the harness (C8). A failure is fixed in the root keys or poses here, never with a runtime collision solver or by stretching a limb.

## 8. The `actors.target` data and the target-only poses

The block below is a Lua table literal in C7's schema (§2.5–2.6) at s = 1. Comments are on their own lines. Spider-Man-side contact constraints for C-10…C-13 and C-25 are listed afterwards for C2 to paste into `actors.spider.cons`.

```lua
-- poses child: target-only poses (C3). Joint values {rx, ry, rz[, x, y, z]} in the game convention (brief 9.5).
local TARGET_POSES = {
	T_RIDER = { Root = {-8, 0, 0}, Neck = {4, 0, 0}, Right = {20, 0, 18}, Left = {20, 0, -18}, RLeg = {-16, 0, 3}, LLeg = {16, 0, -3} },
	T_TURN = { Root = {-4, 10, 0}, Neck = {0, 25, 0}, Right = {40, 0, 25}, Left = {35, 0, -25}, RLeg = {-10, 0, 4}, LLeg = {12, 0, -4} },
	T_READY = { Root = {-4, 0, 0}, Neck = {-4, 0, 0}, Right = {110, 35, -30}, Left = {110, -35, 30}, RLeg = {-16, 0, 3}, LLeg = {16, 0, -3} },
	T_STRIDE_R = { Root = {-6, 0, 0}, RLeg = {30, 0, 3}, LLeg = {-14, 0, -3}, Right = {95, 35, -30}, Left = {125, -35, 30} },
	T_STRIDE_L = { Root = {-6, 0, 0}, RLeg = {-14, 0, 3}, LLeg = {30, 0, -3}, Right = {125, 35, -30}, Left = {95, -35, 30} },
	T_COCK = { Root = {-10, -20, 0}, Neck = {4, 25, 0}, Right = {-35, 0, 55}, Left = {100, -20, 20}, RLeg = {-20, 0, 4}, LLeg = {18, 0, -4} },
	T_HOOK_MID = { Root = {-12, 0, 0}, Neck = {6, 0, 0}, Right = {40, -40, 80}, Left = {30, 0, 25}, RLeg = {-25, 0, 0}, LLeg = {28, 0, 0} },
	T_HOOK_PASS = { Root = {-15, 35, 0}, Neck = {5, -30, 0}, Right = {95, 0, 40}, Left = {-25, 0, 25}, RLeg = {-28, 0, 0}, LLeg = {32, 0, 0} },
	GUARD_HIGH = { Root = {-6, 0, 0}, Neck = {-5, 0, 0}, Right = {135, 45, -40}, Left = {135, -45, 40}, RLeg = {-17, 0, 3}, LLeg = {17, 0, -3} },
	GUARD_MID = { Root = {-8, 0, 0}, Neck = {-8, 0, 0}, Right = {95, 25, -35}, Left = {95, -25, 35}, RLeg = {-17, 0, 3}, LLeg = {17, 0, -3} },
	T_STAGGER = { Root = {12, -35, 5}, Neck = {15, -20, 0}, Right = {60, 0, 70}, Left = {40, 0, -55}, RLeg = {-20, 0, 6}, LLeg = {10, 0, -6} },
	YANKED = { Root = {-16, -8, 3}, Neck = {-20, -15, 0}, Right = {25, 0, 35}, Left = {20, 0, -40}, RLeg = {-15, 0, 3}, LLeg = {20, 0, -3} },
	T_TUMBLE = { Root = {0, 0, 0}, Neck = {-25, 0, 0}, Right = {60, 0, 20}, Left = {60, 0, -20}, RLeg = {60, 0, 5}, LLeg = {55, 0, -5} },
	T_LANDPREP = { Root = {-10, 0, 0}, Neck = {10, 0, 0}, Right = {40, 0, 45}, Left = {40, 0, -45}, RLeg = {15, 0, 4}, LLeg = {-10, 0, -4} },
	T_LAND_CROUCH = { Root = {-25, 0, 0}, Neck = {20, 0, 0}, Right = {60, 0, 25}, Left = {-30, 0, -40}, RLeg = {60, 0, 6, 0, 0.66, 0}, LLeg = {20, 0, -6, 0, 0.66, 0} },
	T_LAND_CROUCH_B = { Root = {-15, 0, 0}, Neck = {15, 0, 0}, Right = {50, 0, 30}, Left = {30, 0, -30}, RLeg = {25, 0, 4, 0, 0.6, 0}, LLeg = {10, 0, -4, 0, 0.6, 0} },
	T_HAMMER_RAISE = { Root = {10, 0, 0}, Neck = {15, 0, 0}, Right = {175, 15, -10}, Left = {175, -15, 10}, RLeg = {-10, 0, 0}, LLeg = {25, 0, 0} },
	T_HAMMER_STRIKE = { Root = {-60, 0, 0}, Neck = {20, 0, 0}, Right = {119.3, 59.0, -0.2}, Left = {119.3, -59.0, 0.2}, RLeg = {36, 0, 0}, LLeg = {11, 0, 0} },
	T_STOMP_CHAMBER = { Root = {10, 0, 0}, Neck = {-20, 0, 0}, Right = {30, 0, 35}, Left = {30, 0, -35}, RLeg = {70, 0, 0}, LLeg = {-5, 0, 0} },
	T_STOMP_DOWN = { Root = {-8, 0, 0}, Neck = {-25, 0, 0}, Right = {20, 0, 30}, Left = {20, 0, -30}, RLeg = {35, 0, 0}, LLeg = {-18, 0, 0} },
	T_JARRED = { Root = {-12, 0, 0}, Neck = {-15, 0, 0}, Right = {60, 0, 35}, Left = {60, 0, -35}, RLeg = {30, 0, 0}, LLeg = {-15, 0, 0} },
	KICKED = { Root = {-10, 0, 0}, Neck = {-10, 0, 0}, Right = {45, 0, 30}, Left = {45, 0, -30}, RLeg = {-15, 0, 3}, LLeg = {22, 0, -3} },
	T_FLIGHT = { Right = {100, 0, 30}, Left = {100, 0, -30}, RLeg = {45, 0, 6}, LLeg = {35, 0, -6} },
	T_LYING = { Neck = {5, 0, 0}, RLeg = {12, 0, 10}, LLeg = {-6, 0, -8} },
	T_LYING_JOLT = { Neck = {-25, 0, 0}, RLeg = {37, 0, 10}, LLeg = {18, 0, -8} },
	T_PINNED = { Neck = {-30, 0, 0}, Right = {10, 0, 40}, Left = {10, 0, -40}, RLeg = {20, 0, 8}, LLeg = {-10, 0, -8} },
	T_STRUGGLE_A = { Neck = {-15, 15, 0}, Right = {35, 0, 30}, Left = {-10, 0, -30}, RLeg = {22, 0, 8}, LLeg = {-8, 0, -6} },
	T_STRUGGLE_B = { Neck = {-15, -15, 0}, Right = {-10, 0, 30}, Left = {35, 0, -30}, RLeg = {-8, 0, 6}, LLeg = {22, 0, -8} },
	T_COCOONED = { Neck = {-5, 0, 0}, Right = {0, 0, 6}, Left = {0, 0, -6}, RLeg = {0, 0, 2}, LLeg = {0, 0, -2} },
}

-- target child (C3). Train space, s = 1. The composer applies chapter 3 section 6 for other scales.
local TARGET = {
	witness = {
		sole_R = {"Right Leg", {0, -1, 0}}, sole_L = {"Left Leg", {0, -1, 0}},
		toe_R = {"Right Leg", {0, -1, -0.5}}, toe_L = {"Left Leg", {0, -1, -0.5}},
		heel_R = {"Right Leg", {0, -1, 0.5}}, heel_L = {"Left Leg", {0, -1, 0.5}},
		palm_R = {"Right Arm", {0, -1, 0}}, palm_L = {"Left Arm", {0, -1, 0}},
		fist_R = {"Right Arm", {0, -1, 0}}, fist_L = {"Left Arm", {0, -1, 0}},
		chest = {"Torso", {0, 0.35, -0.5}}, back = {"Torso", {0, 0, 0.5}},
		head = {"Head", {0, 0, 0}}, chin = {"Head", {0, -0.6, -0.3}},
		guard_R = {"Right Arm", {0, -0.75, 0.5}}, guard_L = {"Left Arm", {0, -0.75, 0.5}},
		forearm_R = {"Right Arm", {0, -0.75, 0.5}}, forearm_L = {"Left Arm", {0, -0.75, 0.5}},
		guardCentre = {"Right Arm", {-0.3, -1.0, 0}},
		forearmMid_R = {"Right Arm", {0, -0.6, 0.5}}, forearmMid_L = {"Left Arm", {0, -0.6, 0.5}},
		chinLine_L = {"Torso", {-0.45, 0.85, -0.5}}, chinLine_R = {"Torso", {0.45, 0.85, -0.5}},
		chest_L = {"Torso", {0.5, 0.35, -0.5}}, chest_R = {"Torso", {-0.5, 0.35, -0.5}},
	},
	scaleShift = { {9.35, contact = "C-10"}, {9.50, contact = "C-11"}, {9.80, contact = "C-12"}, {11.10, contact = "C-13"},
		{12.75, contact = "C-14"}, {16.55, contact = "C-25"} },
	root = {
		{ kind = "keys", space = "train", t0 = 0.00, t1 = 5.40, keys = {
			{0.00, {0.30, 2.91, 27.40}, 0, 0, 0, "hold"}, {5.40, {0.30, 2.91, 27.40}, 0, 0, 0, "hold"} } },
		{ kind = "keys", space = "train", t0 = 5.40, t1 = 6.00, keys = {
			{5.40, {0.30, 2.91, 27.40}, 0, 0, 0, "smooth"}, {5.70, {-0.10, 2.94, 27.45}, 95, 0, 0, "smooth"},
			{6.00, {-0.20, 2.92, 28.30}, 180, 0, 0, "smooth"} } },
		{ kind = "keys", space = "train", t0 = 6.00, t1 = 7.30, keys = {
			{6.00, {-0.20, 2.92, 28.30}, 180, 0, 0, "hold"}, {6.45, {-0.20, 2.92, 28.30}, 180, 0, 0, "hold"},
			{6.60, {-0.20, 2.92, 29.40}, 180, 0, 0, "smooth"}, {6.80, {-0.20, 2.92, 29.40}, 180, 0, 0, "hold"},
			{6.95, {-0.20, 2.83, 30.75}, 180, 0, 0, "smooth"}, {7.30, {-0.20, 2.83, 30.75}, 180, 0, 0, "hold"} } },
		{ kind = "keys", space = "train", t0 = 7.30, t1 = 9.10, keys = {
			{7.30, {-0.20, 2.83, 30.75}, 180, 0, 0, "hold"}, {7.75, {-0.20, 2.94, 30.75}, 180, 0, 0, "smooth"},
			{7.85, {-0.02, 2.78, 30.91}, 180, 0, 0, "in2"}, {7.95, {0.05, 2.62, 31.74}, 180, 0, 0, "linear"},
			{8.05, {0.08, 2.87, 32.26}, 180, 0, 0, "out2"}, {8.95, {0.18, 2.92, 33.01}, 180, 0, 0, "linear"},
			{9.05, {0.22, 2.86, 33.31}, 180, 0, 0, "in2"}, {9.10, {0.25, 2.83, 33.40}, 180, 0, 0, "out2"} } },
		{ kind = "keys", space = "train", t0 = 9.10, t1 = 10.40, keys = {
			{9.10, {0.25, 2.83, 33.40}, 180, 0, 0, "hold"}, {9.35, {-0.05, 2.99, 32.30}, 180, 0, 0, "smooth"},
			{9.40, {-0.05, 2.99, 32.30}, 180, 0, 0, "hold"}, {9.50, {-0.05, 2.99, 32.15}, 180, 0, 0, "out2"},
			{9.70, {-0.05, 2.99, 32.15}, 180, 0, 0, "hold"}, {9.80, {-0.05, 2.99, 31.85}, 180, 0, 0, "out2"},
			{10.40, {-0.05, 2.99, 31.85}, 180, 0, 0, "hold"} } },
		{ kind = "keys", space = "train", t0 = 10.40, t1 = 11.25, keys = {
			{10.40, {-0.05, 2.99, 31.85}, 180, 0, 0, "hold"}, {10.70, {0.20, 2.98, 30.45}, 180, 0, 0, "out"},
			{10.85, {0.20, 2.98, 30.45}, 180, 0, 0, "hold"}, {11.10, {0.20, 2.76, 31.75}, 180, 0, 0, "smooth"},
			{11.25, {0.20, 2.76, 31.75}, 180, 0, 0, "hold"} } },
		{ kind = "ballistic", space = "train", t0 = 11.25, t1 = 12.25, impulse = true, p0 = {0.20, 2.76, 31.75}, v0 = {0, 18, -2},
			g = {0, -36, 0}, rot0 = {180, 0, 0}, spin = { axis = {1, 0, 0}, turns = 1, ease = "smooth" }, orient = "spin" },
		{ kind = "keys", space = "train", t0 = 12.25, t1 = 12.75, keys = {
			{12.25, {0.20, 2.76, 29.75}, 180, 0, 0, "hold"}, {12.40, {0.20, 2.10, 29.80}, 180, 0, 0, "out"},
			{12.60, {0.20, 2.61, 31.15}, 180, 0, 0, "smooth"}, {12.75, {0.20, 2.96, 31.55}, 180, 0, 0, "in2", vel = {0, 8.10, 4.75}} } },
		{ kind = "ballistic", space = "train", t0 = 12.75, t1 = 13.20, p0 = {0.20, 2.96, 31.55}, v0 = {0, 8.10, 4.75},
			g = {0, -36, 0}, rot0 = {180, 0, 0}, spin = { axis = {1, 0, 0}, turns = 0, ease = "linear" }, orient = "spin" },
		{ kind = "keys", space = "train", t0 = 13.20, t1 = 15.70, keys = {
			{13.20, "auto", 180, 0, 0, "hold"}, {13.35, {0.20, 2.40, 33.75}, 180, 0, 0, "out"},
			{13.60, {0.30, 2.96, 33.80}, 180, 0, 0, "smooth"}, {13.75, {"ROOF_HW-2.20", 2.95, 33.85}, 225, 0, 0, "smooth"},
			{14.05, {"ROOF_HW-1.50", 2.95, 33.90}, 270, 0, 0, "smooth"}, {14.20, {"ROOF_HW-1.50", 2.95, 33.90}, 270, 0, 0, "hold"},
			{14.50, {"ROOF_HW-1.60", 2.98, 33.90}, 270, 0, 0, "smooth"}, {14.75, {"ROOF_HW-1.25", 2.77, 33.95}, 270, 0, 0, "in"},
			{15.00, {"ROOF_HW-1.20", 2.85, 33.95}, 270, 0, 0, "out"}, {15.25, {1.90, 2.92, 34.20}, 240, 0, 0, "smooth"},
			{15.50, {1.10, 2.92, 34.35}, 210, 0, 0, "smooth"}, {15.70, {0.70, 2.92, 34.40}, 200, 0, 0, "smooth"} } },
		{ kind = "keys", space = "train", t0 = 15.70, t1 = 17.00, keys = {
			{15.70, {0.70, 2.92, 34.40}, 200, 0, 0, "hold"}, {16.15, {0.60, 2.92, 34.40}, 180, 0, 0, "smooth"},
			{16.20, {0.60, 2.92, 34.40}, 180, 0, 0, "hold"}, {16.35, {0.40, 2.92, 35.20}, 180, 0, 0, "smooth"},
			{16.50, {0.45, 2.90, 35.95}, 180, 0, 0, "smooth"}, {16.55, {0.40, 2.89, 36.00}, 180, 0, 0, "out2"},
			{17.00, {0.40, 2.89, 36.00}, 180, 0, 0, "hold"} } },
		{ kind = "ballistic", space = "train", t0 = 17.00, t1 = 17.50, impulse = true, p0 = {0.40, 2.89, 36.00}, v0 = {-0.80, 4.22, -34.0},
			g = {0, -36, 0}, rot0 = {180, 0, 0}, spin = { axis = {1, 0, 0}, turns = 0.25, ease = "out" }, orient = "spin" },
		{ kind = "keys", space = "train", t0 = 17.50, t1 = 28.50, keys = {
			{17.50, {0.00, 0.50, 19.00}, 180, 90, 0, "hold"}, {17.65, {0.00, 0.50, 16.00}, 180, 90, 0, "out2"},
			{28.50, {0.00, 0.50, 16.00}, 180, 90, 0, "hold"} } },
	},
	body = {
		{ kind = "keys", t0 = 0.00, t1 = 7.80, mode = "override", mask = "full", blendIn = 0, blendOut = 0.05, keys = {
			{0.00, pose = "T_RIDER", ease = "hold"}, {5.40, pose = "T_RIDER", ease = "hold"}, {5.70, pose = "T_TURN", ease = "smooth"},
			{6.00, pose = "T_READY", ease = "smooth"}, {6.45, pose = "T_READY", ease = "hold"}, {6.55, pose = "T_STRIDE_R", ease = "smooth"},
			{6.60, pose = "T_READY", ease = "smooth"}, {6.80, pose = "T_READY", ease = "hold"}, {6.90, pose = "T_STRIDE_L", ease = "smooth"},
			{6.95, pose = "T_READY", ease = "smooth"}, {7.30, pose = "T_READY", ease = "hold"}, {7.60, pose = "T_COCK", ease = "smooth"},
			{7.80, pose = "T_COCK", ease = "hold"} } },
		{ kind = "clip", src = "TacPack323/StanceB", t0 = 0.00, t1 = 5.45, from = 0, speed = 0.8, loop = true, mask = {"Right", "Left"}, weight = 0.35, blendIn = 0, blendOut = 0.25 },
		{ kind = "keys", t0 = 0.90, t1 = 1.90, mode = "additive", mask = "head", blendIn = 0.05, blendOut = 0.1, keys = {
			{0.90, pose = { Neck = {0, 0, 0} }, ease = "hold"}, {1.20, pose = { Neck = {0, -30, 0} }, ease = "smooth"},
			{1.50, pose = { Neck = {0, 30, 0} }, ease = "smooth"}, {1.90, pose = { Neck = {0, 0, 0} }, ease = "smooth"} } },
		{ kind = "keys", t0 = 7.75, t1 = 9.40, mode = "override", mask = "full", blendIn = 0.05, blendOut = 0.05, keys = {
			{7.75, pose = "T_COCK", ease = "hold"}, {8.60, pose = "T_HOOK_MID", ease = "smooth"},
			{9.10, pose = "T_HOOK_PASS", ease = "in2"}, {9.35, pose = "GUARD_HIGH", ease = "out"}, {9.40, pose = "GUARD_HIGH", ease = "hold"} } },
		{ kind = "keys", t0 = 9.35, t1 = 10.45, mode = "override", mask = "full", blendIn = 0.05, blendOut = 0.03, keys = {
			{9.35, pose = "GUARD_HIGH", ease = "hold"}, {10.00, pose = "GUARD_HIGH", ease = "hold"},
			{10.20, pose = "GUARD_MID", ease = "smooth"}, {10.45, pose = "GUARD_MID", ease = "hold"} } },
		{ kind = "clip", src = "TacPack323/BlockBreak", t0 = 9.40, t1 = 9.85, from = 0, speed = 1, mask = "upper", weight = 0.45, blendIn = 0.05, blendOut = 0.20 },
		{ kind = "clip", src = "TacPack323/BlockBreak", t0 = 9.70, t1 = 10.15, from = 0, speed = 1, mask = "upper", weight = 0.55, blendIn = 0.05, blendOut = 0.20 },
		{ kind = "clip", src = "HitPack323/Medium1", t0 = 10.40, t1 = 10.85, from = 0, speed = 1, mask = "upper", weight = 1, blendIn = 0.03, blendOut = 0.15 },
		{ kind = "keys", t0 = 10.40, t1 = 10.85, mode = "additive", mask = {"Root"}, blendIn = 0.03, blendOut = 0.15, keys = {
			{10.40, pose = { Root = {0, 0, 0} }, ease = "hold"}, {10.60, pose = { Root = {-10, 17, 0} }, ease = "out"},
			{10.85, pose = { Root = {0, 0, 0} }, ease = "smooth"} } },
		{ kind = "clip", src = "TacPack323/BlockBreak", t0 = 10.40, t1 = 11.00, from = 0, speed = 1, mask = "arms", weight = 0.6, blendIn = 0.03, blendOut = 0.15 },
		{ kind = "keys", t0 = 10.45, t1 = 11.30, mode = "override", mask = "lower", blendIn = 0.05, blendOut = 0.05, keys = {
			{10.45, pose = "GUARD_MID", ease = "hold"}, {10.70, pose = "T_STAGGER", ease = "out"}, {11.05, pose = "YANKED", ease = "smooth"},
			{11.30, pose = "YANKED", ease = "hold"} } },
		{ kind = "clip", src = "HitPack323/Light1", t0 = 10.85, t1 = 11.10, from = 0, speed = 1, mask = {"Root", "Neck"}, weight = 1, blendIn = 0.03, blendOut = 0.10 },
		{ kind = "keys", t0 = 11.00, t1 = 11.30, mode = "override", mask = "upper", blendIn = 0.08, blendOut = 0.05, keys = {
			{11.00, pose = "YANKED", ease = "hold"}, {11.30, pose = "YANKED", ease = "hold"} } },
		{ kind = "clip", src = "HitPack323/Heavy1", t0 = 11.25, t1 = 11.75, from = 0, speed = 1, mask = {"Neck", "Right", "Left", "RLeg", "LLeg"}, weight = 1, blendIn = 0.03, blendOut = 0.15 },
		{ kind = "keys", t0 = 11.60, t1 = 13.65, mode = "override", mask = "full", blendIn = 0.15, blendOut = 0.05, keys = {
			{11.60, pose = "T_TUMBLE", ease = "hold"}, {12.05, pose = "T_TUMBLE", ease = "hold"}, {12.20, pose = "T_LANDPREP", ease = "smooth"},
			{12.25, pose = "T_LAND_CROUCH", ease = "out"}, {12.40, pose = "T_LAND_CROUCH", ease = "hold"},
			{12.75, pose = "T_HAMMER_RAISE", ease = "smooth"}, {12.80, pose = "T_HAMMER_RAISE", ease = "hold"},
			{12.95, pose = "T_HAMMER_STRIKE", ease = "in"}, {13.10, pose = "T_LANDPREP", ease = "out"},
			{13.20, pose = "T_LAND_CROUCH_B", ease = "out"}, {13.40, pose = "T_LAND_CROUCH_B", ease = "hold"},
			{13.65, pose = "T_READY", ease = "smooth"} } },
		{ kind = "keys", t0 = 13.60, t1 = 16.45, mode = "override", mask = "full", blendIn = 0.05, blendOut = 0.05, keys = {
			{13.60, pose = "T_READY", ease = "hold"}, {14.20, pose = "T_READY", ease = "hold"},
			{14.50, pose = "T_STOMP_CHAMBER", ease = "smooth"}, {14.75, pose = "T_STOMP_DOWN", ease = "in"},
			{14.90, pose = "T_JARRED", ease = "out"}, {15.20, pose = "T_READY", ease = "smooth"}, {16.45, pose = "T_READY", ease = "hold"} } },
		{ kind = "clip", src = "HitPack323/Light2", t0 = 16.20, t1 = 16.45, from = 0, speed = 1, mask = {"Root", "Neck"}, weight = 1, blendIn = 0.03, blendOut = 0.10 },
		{ kind = "keys", t0 = 16.40, t1 = 17.05, mode = "override", mask = "full", blendIn = 0.08, blendOut = 0.03, keys = {
			{16.40, pose = "KICKED", ease = "smooth"}, {17.05, pose = "KICKED", ease = "hold"} } },
		{ kind = "clip", src = "HitPack323/Middle", t0 = 17.00, t1 = 17.50, from = 0, speed = 0.75, mask = {"Neck", "Right", "Left", "RLeg", "LLeg"}, weight = 1, blendIn = 0.03, blendOut = 0.08 },
		{ kind = "keys", t0 = 17.10, t1 = 17.45, mode = "override", mask = {"Right", "Left", "RLeg", "LLeg"}, weight = 0.5, blendIn = 0.08, blendOut = 0.05, keys = {
			{17.10, pose = "T_FLIGHT", ease = "hold"}, {17.45, pose = "T_FLIGHT", ease = "hold"} } },
		{ kind = "keys", t0 = 17.45, t1 = 28.50, mode = "override", mask = "lower", blendIn = 0.05, blendOut = 0, keys = {
			{17.50, pose = "T_LYING", ease = "hold"}, {17.60, pose = "T_LYING_JOLT", ease = "out"}, {17.75, pose = "T_LYING", ease = "smooth"},
			{1207 / 60, pose = "T_LYING", ease = "hold"}, {20.20, pose = "T_PINNED", ease = "out"}, {20.45, pose = "T_LYING", ease = "smooth"},
			{21.00, pose = "T_LYING", ease = "hold"}, {21.15, pose = "T_STRUGGLE_A", ease = "smooth"}, {21.30, pose = "T_STRUGGLE_B", ease = "smooth"},
			{21.45, pose = "T_STRUGGLE_A", ease = "smooth"}, {21.60, pose = "T_LYING", ease = "smooth"},
			{25.40, pose = "T_LYING", ease = "hold"}, {25.60, pose = "T_COCOONED", ease = "smooth"}, {28.50, pose = "T_COCOONED", ease = "hold"} } },
		{ kind = "clip", src = "HitPack323/DownedHit", t0 = 17.50, t1 = 19.35, from = 0, speed = 0.85, mask = {"Neck", "Right", "Left"}, weight = 1, blendIn = 0.03, blendOut = 0.25 },
		{ kind = "keys", t0 = 19.20, t1 = 28.50, mode = "override", mask = {"Neck", "Right", "Left"}, blendIn = 0.25, blendOut = 0, keys = {
			{19.35, pose = "T_LYING", ease = "hold"}, {1207 / 60, pose = "T_LYING", ease = "hold"}, {20.20, pose = "T_PINNED", ease = "out"},
			{20.45, pose = "T_LYING", ease = "smooth"}, {21.00, pose = "T_LYING", ease = "hold"}, {21.15, pose = "T_STRUGGLE_A", ease = "smooth"},
			{21.30, pose = "T_STRUGGLE_B", ease = "smooth"}, {21.45, pose = "T_STRUGGLE_A", ease = "smooth"}, {21.60, pose = "T_LYING", ease = "smooth"},
			{25.40, pose = "T_LYING", ease = "hold"}, {25.60, pose = "T_COCOONED", ease = "smooth"}, {28.50, pose = "T_COCOONED", ease = "hold"} } },
		{ kind = "clip", src = "HitPack323/Stunned", t0 = 19.35, t1 = 25.40, from = 0, speed = 1, loop = true, mask = "head", weight = 0.4, blendIn = 0.3, blendOut = 0.2 },
		{ kind = "noise", t0 = 0.00, t1 = 5.40, joints = {"Root"}, amp = 0.8, hz = 1.3, seed = 31 },
		{ kind = "noise", t0 = 9.35, t1 = 10.40, joints = {"Root"}, amp = 0.6, hz = 0.5, seed = 32 },
		{ kind = "noise", t0 = 19.35, t1 = 28.50, joints = {"Root"}, amp = 0.5, hz = 0.3, seed = 33 },
	},
	cons = {
		{ kind = "plant", foot = "RLeg", witness = "sole", space = "train", at = {0.80, 0, 27.95}, t0 = 0.00, t1 = 5.40, blendIn = 0, blendOut = 0.03 },
		{ kind = "plant", foot = "LLeg", witness = "sole", space = "train", at = {-0.20, 0, 26.85}, t0 = 0.00, t1 = 5.70, blendIn = 0, blendOut = 0.03 },
		{ kind = "plant", foot = "RLeg", witness = "sole", space = "train", at = {-0.70, 0, 27.75}, t0 = 5.65, t1 = 6.45, blendIn = 0.03, blendOut = 0.03 },
		{ kind = "plant", foot = "LLeg", witness = "sole", space = "train", at = {0.30, 0, 28.85}, t0 = 5.95, t1 = 6.80, blendIn = 0.03, blendOut = 0.03 },
		{ kind = "plant", foot = "RLeg", witness = "sole", space = "train", at = {-0.70, 0, 29.95}, t0 = 6.60, t1 = 7.90, blendIn = 0.03, blendOut = 0.05 },
		{ kind = "plant", foot = "LLeg", witness = "sole", space = "train", at = {0.30, 0, 31.55}, t0 = 6.95, t1 = 7.75, blendIn = 0.03, blendOut = 0.03 },
		{ kind = "plant", foot = "LLeg", witness = "sole", space = "train", at = {0.55, 0, 32.60}, t0 = 7.95, t1 = 9.40, blendIn = 0.03, blendOut = 0 },
		{ kind = "plant", foot = "RLeg", witness = "sole", space = "train", at = {-0.60, 0, 32.00}, t0 = 9.25, t1 = 9.40, blendIn = 0.03, blendOut = 0 },
		{ kind = "plant", foot = "LLeg", witness = "sole", space = "train", at = {0.55, 0, 32.45}, t0 = 9.50, t1 = 9.70, blendIn = 0, blendOut = 0 },
		{ kind = "plant", foot = "RLeg", witness = "sole", space = "train", at = {-0.60, 0, 31.85}, t0 = 9.50, t1 = 9.70, blendIn = 0, blendOut = 0 },
		{ kind = "plant", foot = "LLeg", witness = "sole", space = "train", at = {0.55, 0, 32.15}, t0 = 9.80, t1 = 10.55, blendIn = 0, blendOut = 0.03 },
		{ kind = "plant", foot = "RLeg", witness = "sole", space = "train", at = {-0.60, 0, 31.55}, t0 = 9.80, t1 = 10.45, blendIn = 0, blendOut = 0.03 },
		{ kind = "plant", foot = "RLeg", witness = "sole", space = "train", at = {-0.40, 0, 30.40}, t0 = 10.60, t1 = 10.90, blendIn = 0.03, blendOut = 0.03 },
		{ kind = "plant", foot = "LLeg", witness = "sole", space = "train", at = {0.80, 0, 30.49}, t0 = 10.70, t1 = 11.25, blendIn = 0.03, blendOut = 0 },
		{ kind = "plant", foot = "RLeg", witness = "sole", space = "train", at = {-0.40, 0, 32.04}, t0 = 11.10, t1 = 11.25, blendIn = 0.03, blendOut = 0 },
		{ kind = "plant", foot = "LLeg", witness = "sole", space = "train", at = {0.70, 0, 30.70}, t0 = 12.25, t1 = 12.60, blendIn = 0, blendOut = 0.03 },
		{ kind = "plant", foot = "RLeg", witness = "sole", space = "train", at = {-0.30, 0, 28.80}, t0 = 12.25, t1 = 12.40, blendIn = 0, blendOut = 0.03 },
		{ kind = "plant", foot = "RLeg", witness = "sole", space = "train", at = {-0.30, 0, 31.60}, t0 = 12.60, t1 = 12.75, blendIn = 0.03, blendOut = 0 },
		{ kind = "plant", foot = "LLeg", witness = "sole", space = "train", at = {0.70, 0, 33.95}, t0 = 13.20, t1 = 13.60, blendIn = 0, blendOut = 0.03 },
		{ kind = "plant", foot = "RLeg", witness = "sole", space = "train", at = {-0.30, 0, 33.45}, t0 = 13.20, t1 = 13.90, blendIn = 0, blendOut = 0.03 },
		{ kind = "plant", foot = "LLeg", witness = "sole", space = "train", at = {"ROOF_HW-1.05", 0, 33.40}, t0 = 13.75, t1 = 15.30, blendIn = 0.03, blendOut = 0.03 },
		{ kind = "plant", foot = "RLeg", witness = "sole", space = "train", at = {"ROOF_HW-1.95", 0, 34.40}, t0 = 14.05, t1 = 14.20, blendIn = 0.03, blendOut = 0.03 },
		{ kind = "plant", foot = "RLeg", witness = "sole", space = "train", at = {"ROOF_HW-0.20", 0, 34.40}, t0 = 14.75, t1 = 15.05, blendIn = 0, blendOut = 0.03 },
		{ kind = "plant", foot = "RLeg", witness = "sole", space = "train", at = {1.60, 0, 34.30}, t0 = 15.25, t1 = 15.75, blendIn = 0.03, blendOut = 0.03 },
		{ kind = "plant", foot = "LLeg", witness = "sole", space = "train", at = {1.10, 0, 34.95}, t0 = 15.50, t1 = 16.40, blendIn = 0.03, blendOut = 0.03 },
		{ kind = "plant", foot = "RLeg", witness = "sole", space = "train", at = {0.10, 0, 33.85}, t0 = 15.95, t1 = 16.20, blendIn = 0.03, blendOut = 0.03 },
		{ kind = "plant", foot = "RLeg", witness = "sole", space = "train", at = {0.10, 0, 35.45}, t0 = 16.35, t1 = 17.00, blendIn = 0.03, blendOut = 0 },
		{ kind = "plant", foot = "LLeg", witness = "sole", space = "train", at = {0.90, 0, 36.45}, t0 = 16.50, t1 = 17.00, blendIn = 0.03, blendOut = 0 },
		{ kind = "strike", limb = "Right", witness = "fist_R", at = { actor = "spider", witness = "missPass" }, t = 9.10, window = 0.10, hold = 0, t0 = 8.95, t1 = 9.25 },
		{ kind = "strike", limb = "Right", witness = "fist_R", at = { actor = "spider", witness = "shoulderTop_L" }, t = 12.95, window = 0.12, hold = 2, t0 = 12.80, t1 = 13.05 },
		{ kind = "strike", limb = "Left", witness = "fist_L", at = { actor = "spider", witness = "shoulderTop_R" }, t = 12.95, window = 0.12, hold = 2, t0 = 12.80, t1 = 13.05 },
		{ kind = "look", at = { actor = "spider", witness = "head" }, lead = 6, maxYaw = 80, maxPitch = 45, rootShare = 0.2, t0 = 5.40, t1 = 9.05 },
		{ kind = "look", at = { actor = "spider", witness = "head" }, lead = 4, maxYaw = 70, maxPitch = 50, rootShare = 0, t0 = 9.25, t1 = 11.20 },
		{ kind = "look", at = { actor = "spider", witness = "head" }, lead = 4, maxYaw = 90, maxPitch = 60, rootShare = 0, t0 = 11.75, t1 = 13.20 },
		{ kind = "look", at = { actor = "spider", witness = "palm_L" }, lead = 4, maxYaw = 70, maxPitch = 60, rootShare = 0, t0 = 13.60, t1 = 883 / 60 },
		{ kind = "look", at = { actor = "spider", witness = "head" }, lead = 3, maxYaw = 90, maxPitch = 60, rootShare = 0, t0 = 14.90, t1 = 15.40 },
		{ kind = "look", at = { actor = "spider", witness = "head" }, lead = 4, maxYaw = 80, maxPitch = 45, rootShare = 0.1, t0 = 15.70, t1 = 16.95 },
		{ kind = "look", at = { actor = "spider", witness = "head" }, lead = 3, maxYaw = 60, maxPitch = 60, rootShare = 0, t0 = 20.00, t1 = 20.30 },
	},
}
```

Notes on the data:
- `"ROOF_HW-1.50"` style values are placeholders that Phase C replaces with numbers after G1 (C7 draft mode).
- `vel` on R8's last key, `impulse` on R7/R12 and `offSpace` for `missPass` are ⟂C7 field proposals.
- Every time is on the 60 fps grid. Times that are not multiples of 0.05 are written as `n / 60` expressions (frame 883 = letGo 14.7167, frame 1207 = pinShot 20.1167).

**Constraints C2 pastes into `actors.spider.cons`:**

```lua
-- Spider-Man strike constraints owned by C3 (C2 keeps the clip layers; these enforce the witnesses).
local SPIDER_CONTACT_CONS = {
	{ kind = "strike", limb = "Left", witness = "fist_L", at = { actor = "target", witness = "forearm_R" }, t = 9.40, window = 0.08, hold = 0, t0 = 9.30, t1 = 9.50 },
	{ kind = "strike", limb = "Right", witness = "fist_R", at = { actor = "target", witness = "guardCentre" }, t = 9.70, window = 0.08, hold = 0, t0 = 9.60, t1 = 9.80 },
	{ kind = "strike", limb = "RLeg", witness = "sole_R", at = { actor = "target", witness = "forearmMid_R" }, t = 10.40, window = 0.10, hold = 2, t0 = 10.25, t1 = 10.55 },
	{ kind = "strike", limb = "Right", witness = "fist_R", at = { actor = "target", witness = "chinLine_L" }, t = 11.25, window = 0.10, hold = 2, t0 = 11.10, t1 = 11.35 },
	{ kind = "strike", limb = "Left", witness = "fist_L", at = { actor = "target", witness = "chinLine_R" }, t = 11.25, window = 0.10, hold = 2, t0 = 11.10, t1 = 11.35 },
	{ kind = "strike", limb = "RLeg", witness = "sole_R", at = { actor = "target", witness = "chest_R" }, t = 17.00, window = 0.12, hold = 3, t0 = 16.85, t1 = 17.10 },
	{ kind = "strike", limb = "LLeg", witness = "sole_L", at = { actor = "target", witness = "chest_L" }, t = 17.00, window = 0.12, hold = 3, t0 = 16.85, t1 = 17.10 },
}
-- Spider-Man witnesses added by C3 (part-local, s = 1):
-- missPass = {"Head", {0.04, -0.59, -1.19}} with offSpace train alternative {0.45, -0.05, -1.25}
-- shoulderTop_L = {"Torso", {-1.25, 1.0, 0.1}}, shoulderTop_R = {"Torso", {1.25, 1.0, 0.1}}
```

**Declared slides for `slides`:**
- `{actor = "target", witness = "sole", t0 = 9.40, t1 = 9.50, dist = 0.15, dir = {0, 0, -1}, space = "train"}`
- the same at 9.70–9.80 with dist 0.30;
- `{actor = "target", witness = "back", t0 = 17.50, t1 = 17.65, dist = 3.0, dir = {0, 0, -1}, space = "train"}` (C-27).

**Declared snaps:** none for the target. Every target layer is ≤ 28.7° per frame by the speeds chosen above. The key layers ≤ 25° per frame need C8's probe to confirm after constraint solving.

## Open questions for the lead

1. **Impulse boundaries.** C-13 and C-25 start launches from rest, which the §9.3 continuity rule (velocity within 5 %) forbids. *Default:* adopt `impulse = true` boundaries (exempt like QA-ANI-04), only at hit-stop contacts.
2. **The brief's hammer arc is impossible** (one ballistic arc with apex 11.75 and contact above the launch at 12.95). *Default:* land-and-pounce (R7 + R8 + R9), all locked events kept.
3. **Target gravity.** *Default:* g_t = 36 for all target arcs (implied by the brief's launch); the kick flight rises at 4.22, not 9.
4. **Clip substitutions** (Slash1, StanceA, BlockStart/BlockIdle, Land → keys). *Default:* accept. Each fails a measured QA threshold or the readability finding already in `02 R6 Animation/SMASH Production/Animations 323.md`.
5. **C-10/C-11 hands** (left jab, right cross, native to M1/M2). *Default:* accept. Swapping breaks the clip chain's continuity.
6. **Scale rule 4** moves ≤ 0.3 of the residual into Spider-Man's step at s ≥ 1.3, against brief §9.6 rule 2. *Default:* accept; the alternative is the target stepping toward him after being blocked.
7. **Spider-Man's required poses** (head at 9.10, rising torso at 12.95, wrist z ≥ 36.3 at 14.55, left-hand flick by 14.75). *Default:* binding on C2 under §11.4.
8. **Hammer side.** A.Pick gives Middle for a centred hammer; the cut needs an east knock. *Default:* force Heavy2.
9. **ROOF_HW-relative x values** in the data. *Default:* Phase C substitutes measured numbers before validation (draft mode until G1).
10. **Costume props** on the target (capes, armour, weapons) may visibly overlap Spider-Man at C-13/C-14/C-25 at large scales. *Default:* report in the scale test; never hide owner costume pieces.

## Conflicts with the master brief

Locked items (event times in 8.1, holds, train profile, spaces, screen direction, spec format, DamageAt, Duration) are **all kept**. These are the deviations from the brief's unlocked text, with the reason for each:

1. **`Slash1` not used** for the lunge (S05/S06). Its strike ends at belly height, it has 4 frames over 30° at 1×, and its split stance cannot plant. At 1× its impact lands at 7.69, not 9.10. The hook is keys plus a strike-aim constraint.
2. **`StanceA` not used** (S01, S05): a sword-over-shoulder arm leaning back. Replaced by `T_RIDER`/`T_READY` keys plus a `StanceB` arm layer.
3. **`BlockStart`/`BlockIdle` not used**: a blade guard at belly height. Replaced by `GUARD_HIGH`/`GUARD_MID`. `BlockBreak` is kept.
4. **`MovePack Land` not used** for the target's landings: torso roll 64–70° and hip roll 25° fail QA-ANI-08; arm 42°/frame. Replaced by `T_LAND_CROUCH` (12.25) and the shallower `T_LAND_CROUCH_B` (13.20), owner-standard tucked crouches.
5. **C-10 is the left fist and C-11 the right** (§7.3 says right then left), matching `Spider316_M1`/`M2`.
6. **The launch and hammer**: two arcs with a cat landing at 12.25 and a pounce 12.75–13.20 replace "turns over at the apex and drops onto him". Backward drift at the apex is 1.0, not 2.5.
7. **Blocking refined** (allowed by §7.5, listed for the reconciler). The brief's 4.0–5.4 fight spacing was beyond R6 reach.

| Item | Brief | This chapter |
|---|---|---|
| Target start | z 26.0 | z 27.40 |
| Lunge peak | about 30.4 | 33.40 |
| Guard roots | 31.0 / 30.4 | 32.30 / 32.15 / 31.85 |
| Uppercut roots (target / Spider-Man) | 30.8 / 32.6 | 31.75 / 34.34 |
| Hammer roots (target / Spider-Man) | 31.5 / 32.8 | 32.50 / 34.40 |
| Hand and stomp z | 33.0 | 34.40 |
| Twin yank and kick target root | 34.0 | 36.0 |
| Spider-Man's run before the spring | z 42 → 39 | z 42 → 40.6 (still 4.6 from the target) |
| Slipped head x at 9.10 | — | −1.41 (14° lean → 16°) |

8. **The lunge's front-foot plant at 7.95**, not 7.85 (at 7.85 the foot would be 1.7 ahead of the root).
9. **Light1/Light2 swapped** (W-P → Light1, W-Y → Light2) so the ±8° yaw twists toward the pulling line.
10. **Kick flight vertical speed 4.22** (g_t = 36), not "≈ 9"; horizontal −34 as briefed.
11. **Impulse boundaries** at 11.25 and 17.00 conflict with the §9.3 boundary velocity rule (proposal: `impulse = true`).
12. **§9.6 rule 2** ("Spider-Man's motion unchanged") cannot hold at s ≥ 1.3. Up to 0.3 of residual goes into his step-in, and the target's guard height and z adapt (a fourth rule beyond the brief's three).
13. **C-15 (13.25)** lands at 13.233 at s = 1 and moves up to ±0.1 at other scales (not an 8.1 event).
14. **Spider-Man at 12.95** must be rising (root 2.8, torso pitch ≤ 10°), not crouched in `READY_LOW`. A crouch puts his head into the diving target.
15. **Two declared slides for the target** (0.15 and 0.30) replace the unlabelled "slides back 0.3".
16. **The stomp lands at ROOF_HW − 0.2 with the support foot at ROOF_HW − 1.05**, as the edge rule demands.
17. **Web V's anchor (cross-chapter change, C4).** C4 moved the anchor to city (−17.9, 86, 59.1), down from the brief's ≈ 100 (which floated above the 90-high west block). QA-WEB-04 was rechecked against the shorter, flatter line: minimum 1.26 ≥ 1.0. This chapter's former "≥ 45° rise" rule in §5.6 is replaced by the north-running rule. The requirement that his right wrist sit at z ≥ 36.3 at fire is unchanged and is now the binding margin.
18. **The dazed loll (S11a)** uses `Stunned` at 40 % on the head only, not the upper body. On a body lying on its back, the clip's standing Root and arm keys would twist the torso off the roof.
19. **Clearance solves are baked offline.** The city meshes cannot be raycast at runtime (CanQuery false). Where the brief says "raycast", the car side, roof and nose positions are measured from the copied meshes in G1 and city clearances are baked.

## Ledger adoptions

Added in the reconciliation pass (02 §6): every ledger entry that names C3 in "Applies to" or as a proposal will be listed here as adopted (with the section) or rejected (with the brief §11 reason). No entries have been reconciled at the time of writing.

## Reference receipts

| Id | Source | Time / file | Review mode | Taken | Not taken | Limitation |
|---|---|---|---|---|---|---|
| RC3-01 | *Spider-Man 2* (2004), elevated-train fight (M1) | memory | memory | an exchange on a moving roof; the enemy hits back hard and puts the hero over the side | any staging specifics, dialogue, music | no footage in the vault (brief §3.3) |
| RC3-02 | *The Amazing Spider-Man 2* (2014), Times Square spider-sense (M4) | memory | memory | the threat moves slowly toward a calm hero, then real time snaps for the evasion | effects, dialogue | memory only |
| RC3-03 | *Marvel's Spider-Man 2* reveal, `01 Cutscenes/Cinematic Atlas/Cutscene contact and continuity studies/Frames/spider-rescue-impact/00570.500s.jpg` | 570.5 s | sampled frame viewed (1280 px) | hand and foot on different regions of the receiver; arrival, contact and departure as separate risks (C-14 two-fist contact, C-25 hold then departure) | electrical effects, brightness | one still; no contact frame can be certified |
| RC3-04 | same, `…/00567.750s.jpg` | 567.75 s | sampled frame viewed | two airborne bodies at clearly different heights; the higher one owns the next action (C-14 staging, the launch) | the web line to the lamp, costume | one still |
| RC3-05 | Marvel Rivals *Friendly Neighborhood* trailer, traced combat sheet `04 Characters and Pop Culture/SMASH Roster/Media/Spider 319/ref - Marvel Rivals trailer 14.8-16.9 s combat (traced).jpg` | 14.8–16.9 s | sheet viewed (21 cells) | contacts at about one arm length; hits on the torso of a larger armoured target that stays upright and readable; the attacker circles; a bigger receiver's chest sits at the attacker's head height (§6 scale reasoning) | comic flourishes (16.8–16.9, banned by the owner), effects | 0.1 s sampling; game camera |
| RC3-06 | `HitPack323`, `TacPack323`, `MovePack323`, `SpiderClips316` decoded from the recovery save | every clip in §0 | data, FK at 60 Hz | contact frames, reaches, per-frame joint steps, root drops, which clips break QA | — | game-convention data; no visual review in Studio (closed) |
| RC3-07 | `Blender/Spider316/ult/v319/asbuilt319.md` | v319 contact table | read | contacts were measured to part centres (jab and cross 1.44 = miss); fighters 1.6 apart interpenetrated; slam snapped 127° | — | Blender previs only |
| RC3-08 | `02 R6 Animation/SMASH Production/Animations 323.md` | hit mapping, guard note | read | A.Pick side logic; the unarmed blade-guard finding; block impact and guard-break blends | gameplay mappings | Edit-mode verified, not Play-tested |
| RC3-09 | Vault notes (read in full): `02 R6 Animation/Development Studies/Animation and rigging/` (Two-actor contact…, A contact ledger…, Scale variants…, Blend windows…, R6 crouches and kicks owner standard); `14 Studio Production/Knowledge/Concepts/` (Confirmed outcomes…, Startup threat…, Support contacts…); `14 Studio Production/Knowledge/Comparisons/Foot contact versus whole body coordination.md`; `90 Research Archive/Campaigns/Cinematic VFX Atlas 2026-10-15/` (Cutscene contact and continuity studies, all 8; Support and contact lab, all 6; Cinematic acting and aftermath studies, all 6; Cutscene direction/Preserving the opponent… and Aerial exchanges…); `02 R6 Animation/Development Encyclopedia/Combat Animation Studies/` (Claude brief, Production Lab 01–03, Animation Direction 02, Roblox Combat 01–03, Anime and Fighting Games 02 and 04) and `Animation Research/09 Evaluate R6 contact reachability before adding IK.md` | — | read | the shared spatial solve; surface witnesses; fixed-length reach; support ledgers; the receiver-intent column; miss previews; per-beat question and answer; truthful fallback | — | written guidance; their own media were not re-viewed except RC3-03…05 |

*Contact witness geometry for this chapter was solved offline at s = 0.8, 1.0, 1.3 and 1.6. No Studio, Play or harness run has verified it yet (Studio closed, 2026-10-22). C8's probes and the lead's Play check are the acceptance.*
