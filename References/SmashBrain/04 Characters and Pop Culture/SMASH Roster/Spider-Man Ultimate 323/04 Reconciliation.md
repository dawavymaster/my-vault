---
title: "Spider-Man Ultimate 323 — 04 Reconciliation"
tags: [spider-man, ultimate, cutscene, reconciliation, update-323]
date: 2026-10-23
status: reconciliation
implementation: false
---

# 04 Reconciliation

Related: [00 Master brief](00%20Master%20brief.md) · [01 Chapter plan](01%20Chapter%20plan.md) §2 · [02 Note ledger plan](02%20Note%20ledger%20plan.md) §6 · [04a Ledger adoptions](04a%20Ledger%20adoptions.md) · [05 Build sheet](05%20Build%20sheet.md) · [Rules](../../../99%20Vault%20Administration/Rules/INDEX.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)

This is the reconciliation pass of plan 01 §2 and 02 §6, run after all eight chapters and all six ledgers were written. It covers:

- every cross-chapter conflict and every chapter-versus-brief deviation, each with **one** resolved value, the reason and the text it overrides;
- the hand-off (`⟂Cn`) replacements;
- every chapter's and every ledger's open questions;
- the ledger proposals;
- the consistency check;
- the decisions that only the owner can make.

The chapters and the brief are **not edited**. This file and [05 Build sheet](05%20Build%20sheet.md) override them where they say so, and Phase C builds from 05.

**Order of authority used for every row.** This is brief §11, applied in this order:

1. Owner rules: `99 Vault Administration/Rules/INDEX.md` and the dated lines of `99 Vault Administration/Rules/Owner preferences.md` (newer lines win), plus the two decisions the owner made for this pass (§1).
2. The locked brief values: the event table 8.1, holds 8.2, train profile 4.4, spaces 4.1, screen-direction law, spec format 9.3, DamageAt 17.00 and Duration 28.50.
3. Live code facts, read offline from the recovery save.
4. The most physically verified chapter number: a measured or solved value beats a nominal one, and a value re-checked here beats both.
5. Within that, the chapter that owns the value (§11.4): C3 owns contacts, C1 framing, C7 data shapes, C8 thresholds, C4 effects and C5 audio.

**Status.** Offline only. No Studio call, no network and no upload was made. One value was re-checked against data in the vault: the web A anchor, against `Blender/Spider316/ult/v319/hmap.json` (R-15).

## 1. Owner decisions applied in this pass

| # | Owner decision (2026-10-23) | Effect |
|---|---|---|
| O-1 | Keep the existing voice lines as they are. The cutscene may play Spider-Man's already-uploaded lines, and C5's voice switch defaults ON. | C5's voice gate is **open**: `SPIDER323_VO = true`. Phase C sets the two attributes `SpiderVO_DLG01` and `SpiderVO_DLG04`, which point at ids already in the place, so nothing is uploaded. This overrides C5 §5.1's "closed by default", C5 open question 1 and C5 conflicts 2, 3 and 9 (R-61). |
| O-2 | No new uploads of any kind, voice included, unless unavoidable; prefer existing assets. | This confirms brief §1.3 and C5 §0.1. Every texture comes from `VFXTextures181` plus the web system's own ids; every sound from `Sound135`/`B` plus the five VO ids; every mesh is a copy of `Monorail188Assets`. Nothing in this reconciliation needs an upload. The score stays a named gap (R-67). The Eclipse/Forge route is authoring-only for the same reason (R-02). |

## 2. Resolved conflicts

**Columns.** *Resolved value* is binding on Phase C. *Overrides* names the exact text that loses. *Basis* gives the authority step from the list above and the evidence. 85 conflicts are resolved below.

### 2.1 Governing rules

| R | Conflict | Resolved value | Basis | Overrides |
|---|---|---|---|---|
| R-01 | **Frame-rate basis for the owner's frame counts.** The owner gives "3–6 strike frames, a 2-frame contact hold" and "snappy strikes 4–8 frames" with no rate. Brief §0 says frames are 60 fps. Vault notes and the 316 prompt count at 30 fps. | **Holds:** 60 fps frames, exactly as locked: 2 frames = 0.0333 s at 10.40, 11.25 and 12.95, and 3 frames = 0.0500 s at 17.00. **Strike length** is judged in seconds as 0.10–0.20 s (3–6 frames at 30 fps; C8 QA-ANI-09). **Anticipation** is 0.15–0.30 s and **recovery** 0.2–0.4 s. Every frame count in the spec carries `@60`. Both kicks pass: the heel spin runs 10.25→10.40 (0.15 s) with its leg extension in the last 4 frames, and the flying kick's extension runs 16.8833→17.00 (0.117 s). | The owner rule states no rate, so the brief lock decides the holds; C8 owns acceptance. Doubling the holds would break the locked ≤ 1.09× catch-up cap (a 0.10 s hold over 0.6 s needs 1.17×). | L04 Q1 default (a 3–6-frame sweep at 60 fps); C2 §9's unqualified "strike frames" wording; L01 Q1 and L03 Q2 (adopted only for the holds). The feel of the hold length goes to the owner as **D1**. |
| R-02 | **Eclipse Animator and VFX Forge** (owner tool rule, `99 Vault Administration/Rules/INDEX.md`, 2026-10-17) **against the runtime composer** (brief §1.3, §9). The ledgers default to "not used". | **Both tools are used as authoring tools. Neither is a playback path.** *Eclipse:* in Phase C, after the composer works, every library pose (C2 §10 and C3 §8) is loaded onto a dressed R6 double as a KeyframeSequence built from the spec, reviewed in Eclipse against its receipt, adjusted if needed, and imported back into `SpiderData323.poses` with the L05 Q2 converter (`pose = C0rot · Transform · C0rot⁻¹`, Pose In/Out swapped, legacy Cubic read as CubicV2). Every changed number is logged. The KeyframeSequences are never published as Animation assets and are deleted after import. *VFX Forge:* each `SpiderFX323U.PRESETS` entry is authored and previewed in Forge in Edit, using only `VFXTextures181` ids. The resulting property values are typed into PRESETS. The Forge runtime and its modules are not shipped, because the place's Forge runtime has Finished but no Clear (L03-0175), which breaks per-scene cleanup. | The owner rule wins (§11.1). Reconciled with O-2 (no uploads), with the live facts (the doubles have no Animator, and `CinematicActors104` removes it) and with QA-CON-05 (no Animation instances). | L01 Q2, L03 Q1, L04 Q2 and L05 Q2 ("keep the composer only", "Eclipse not used"); the NA-API verdicts of L03-0009, 0113, 0155 and 0162 (now adopted, see 04a). Owner confirmation is **D2**. |
| R-03 | **Length:** 28.50 s against the owner's "make it 40 seconds" (2026-10-16). | **28.50 s** (locked). | The newer owner request (2026-10-20, `01 Cutscenes/Production Guides/Spider-Man makeover - director prompt.md`) sets "at least 25 seconds", and newer lines win. Brief §3.4 also gives roster and story reasons. | The 2026-10-16 line in `Owner preferences.md`, superseded for this ultimate. |
| R-04 | **Skippable or not** (L01 Q4: the Sukuna and Gojo prompts list "skippable"). | **No skip.** The cut is interruptible exactly as today: server `Stop`, actor removed, respawn, render error, replaced, setup error, and the watchdog at 28.5 + 4 s. | Brief §1.3; plan rule 6 ("never propose … a skip feature"). C7 read `UltimateClient101` in full and found no shared skip path, so L01 Q4's condition is not met. | L01 Q4's conditional. |
| R-05 | **End cover** (K4): the brief says "to black at 28.50" and also "restores at ≥ 28.15 under black". | Fade to black **28.00 → 28.30** (smooth3). **Restore at the first frame with t ≥ 28.30.** Fade up to gameplay over 28.30 → 28.50. `Destroy` at 28.50. Letterbox and subtitles go at 28.30. | C7 §5.6. It is self-consistent, C5's audio fade matches it (R-63), and the bodies are already back at 27.50. | Brief S16 "Fade" line, brief §9.2 step 4 ("≥ 28.15") and C5's citation of 28.15. The locked `returnCover = 28.00` is unchanged. |
| R-06 | **Event timing inside the catch-up windows** (K5). Brief §8.2 says every event lands within one frame of its real time, but inside the 17.00 catch-up the picture lags by up to 0.05 s. | The spec stays in τ. `C.EventsReal = C.TauToReal(τ)` gives the real time the picture shows an event. Audio rows that must sit on the picture inside a catch-up use that mapped frame: 782/60, 790/60–802/60, 17.15 and 1040/60 (C5 §1.4). The picture is at most 0.05 s late, and the lag only shrinks (QA-FPS-02). | C7 §3.3 (computed); C8 QA-FPS-02. | Brief §8.2's "within one frame" sentence, for the four catch-up windows only. |
| R-07 | **τ catch-up shape** (L06 Q1 proposes a flat-topped trapezoid; C7 uses a constant rate). | **C7's constant rate:** 1.0667× over 0.5 s after each 2-frame hold and 1.0833× over 0.6 s after 17.00. | Both stay under the locked 1.09× cap, but the trapezoid peaks at 1.088–1.089× (0.001 margin) and the constant rate keeps 0.007. The rate step at the end of a catch-up is ≤ 8.3 %, about 150 studs/s² at 30 studs/s, which passes QA-ANI-04 (400). C7 owns the algorithm. | L06 Q1, L06-0452. |
| R-08 | **Brief times that fall between frames.** | Each moves to the nearest 60 fps frame, with a compensating clip `from`. senseRipple 8.02 → **481/60**; the fist ribbon start 9.12 → 547/60; 9.59 → 575/60; spin whoosh 10.24 → **614/60**; 10.52 → 631/60; 11.13 → 668/60; 11.33 → 680/60; the W-V stick 14.63 → **878/60**; letGo 14.72 → **883/60**; 16.09 → 965/60; 17.62 → 1057/60; pinShot 20.12 → **1207/60**; stitch sticks = fire + **5 frames** (0.0833 s). The validator rejects any time off the grid. | Plan rule 3; C7 §2.2 rule 2; C2, C4 and C5 already agree. | The off-grid times in brief §6 and §8.1. Their locked frame numbers already equal these values. |

### 2.2 Set, geometry and anchors

| R | Conflict | Resolved value | Basis | Overrides |
|---|---|---|---|---|
| R-09 | **Roof height:** brief ≈ 9.4 (C1 uses ROOF_Y 57.4); C7 measured the scaled mesh at 9.648. | Nominal **roofH = 9.648**, so **ROOF_Y = 57.648**. Gate G1 measures the final value by downward raycasts on the copied car (C7 §8.4) and writes `consts.roofH`. Every train-space value is relative to the measured roof. City-space lens and aim heights near the roof are regenerated from C1 §7's formulas (05 step 8). | Mesh-measured (C7 K7, `truth_monorail.json`). | Brief §4.3 "Expected ROOF_H ≈ 9.4"; C1's ⟂G1 nominal 57.4. |
| R-10 | **Car spans and train origin** (K6, C7 OQ7). | Train-space origin is the **nose chrome tip**. Bodies: Nose [0.34, 22.59], Mid [23.39, 45.79], Rear [46.59, 68.83]. Car roots at z 11.386, 34.586 and 57.786 (Rear yaw 180°). Gaps are [22.59, 23.39] and [45.79, 46.59]. No sole centre may sit in (21.49, 24.49). | Measured (C7 §8.3). C2 and C3 already use it. | Brief §4.1 spans Nose [0, 22.4], Mid [23.2, 45.6] and Rear [46.4, 68.8]. |
| R-11 | **Car height** (K7). | 12.9 (Nose incl. chrome) / 12.05 (Mid) including the undercarriage. The Nose chrome rises 0.83 above the roof plane, so G1 finds the walkable nose-roof surface where the target lies. | Measured. | Brief §4.3 "≈ 10.7 tall". |
| R-12 | **Track meshes and part budget** (K1–K3, C7 OQ2–4). | **Beam:** `M188_MR_Beam_06` Concrete + Steel, 15 segments at a 90-stud pitch, top 48.000, south end on z −400. **Pylons:** `M188_MR_Pylons_5` (Stone/Bronze/Gold) at z = −386 + 40k for k = 0…32, **skipping k = 5**. That gives 32 pylons and an 8.7-stud stub. **Track parts: 126.** The cost is measured in build step 9. | Measured. Beam_15 is bent, Beam_13 is not straight, and Pylons_4 is a 268-stud row with a station gap. | Brief §4.3 (Beam_06/13/14/15, Pylons_4 "a straight row") and §9.9 "track ≈ 45". |
| R-13 | **Stand point and Y_SP.** C1 used Y_SP = −2.9 (preferred) and +3.5 (fallback); C2's FK gives the chest at SP.y + 3.32 with SP nominal (0, −5.5, −1.8); C4 assumed wrists at (±2.4, −2.1, −1.2). | Nominal **SP = (0, −5.5, −1.8)** train. G1 measures it: the lowest nose-front surface ≤ 50° slope. Then **Y_SP = SP.y + 3.32**, nominal −2.18. Brace geometry follows C2 §8: root SP + (0, 2.82, 0.97), soles SP ± (0.85, 0, 0), torso back plane SP.z + 1.47, palms SP + (±2.56, 3.55, 0.93). If no such surface exists, the fallback stand point is the roof's front edge with Y_SP = +3.5 and C1 open question 3's heights. All C1 Y_SP and ROOF_Y terms are regenerated from C1 §7's formulas (05 step 8). | C2 owns the body FK; C1's formulas stay. | C1's ⟂C2 nominal −2.9; C4 §3.3's wrist assumption (the cab-corner wrap is computed each frame from the real wrist, so nothing else changes). |
| R-14 | **Raycasts or baked anchors.** The brief says cameras and webs "raycast the placed city"; the live city meshes are `CanQuery = false` with box collision. | **Nothing raycasts at runtime.** The perch P, every web anchor, every camera clearance and every plant point is solved offline and baked into the spec. The harness confirms them on C8's prepared stage clones (CanQuery true and `CollisionFidelity = Fidelity310`, eight-ray oracle) within 0.15 studs (QA-WEB-02), or with the `hmap.json` 2.5-D fallback if the oracle fails. Placed stage parts keep `CanQuery = true` for the harness only (C7 §4). | Live code fact; C1 #17, C3 #19, C4 #11 and C8 #7 agree. | Brief §4.1 (cornices), §4.6 steps 3 and 6, the §6 S14b note, and §7.3 "raycast-valid", which now means "verified on the clones". |
| R-15 | **Web A anchor.** Brief (23.9, 185, 312); C4 (25.0, 185, 312); C2 (23.9 or 25.0, 140, 290). | **W-A = city (18.0, 128, 300), normal (−1, 0, 0)**, on the street face of the 133.8-high east block. Fire 4.25, stick 4.35, taut 4.40, release 4.90 (unchanged). Phase C may slide it on the clones within x ∈ (16, 18], y 125–131 and z 292–312, and logs the move. | **Re-checked here against `hmap.json`.** At z 286–330 the east frontage steps from 0.5 (x 16) to 133.8 (x 18), to 177.6–179.4 (x 22–24), to 211 (x ≥ 26). (25.0, 140, 290) is inside the 177.6-high block. Lines from his swing path to any anchor at x > 20 cross the 133.8 block at y 125–132, which fails QA-WEB-03. (25.0, 185, 312) is a real face, but C2 showed the rope's low point would hang about 40 studs above the roof. The new anchor is 22.4 above his hand at 4.25 (hand y ≈ 105.6) and 43 above it at 4.40. On C2's unchanged swoop keys the hand-to-anchor distance falls monotonically: 92.5 at 4.40, 90.6 at 4.65, 87.7 at 4.80 and 85.0 at 4.90, an 8.1 % shortening (≤ 12 %). The line crosses x = 16 at y 120–126, above the 76–106 cornice band, with nothing under it. It stays on his **left** at the fire (left wrist correct). The swoop's orientation keys (up = unit(A − root)) move by about 3° and are recomputed (05 step 10). | Brief §4.6 step 4's starting guess; C4 §3.1 and §9 W-A `to`; C2 §5.3 and §10 W-A `hand` constraint position. |
| R-16 | **Web V anchor and line.** Brief ≈ (−17.9, 100, z + 30); C2 notes that the line lengthens while attached. | **W-V = city (−17.9, 86, 59.1), normal (+1, 0, 0)**: fire 14.55, stick 878/60, taut 14.70, release 15.20 (snap). The line is **authored as elastic**: it lengthens 48.4 → 55.7 while attached, and C4 eases its tension after 14.95. The vault arc is C2's keyed haul plus a train-space ballistic arc, not a pendulum. | `hmap.json` shows the west block 90.3 high at z 56–62 with no cornice at x −16, so y 100 is in the air (C4 #12, re-checked here). A city anchor on a 36 studs/s train cannot give a non-growing line without yanking him 20+ studs back (C2 §7). QA-WEB-04 rechecked at 1.26 ≥ 1.0 (C3 #17). | Brief S09 anchor; §7.2 "the pendulum around V"; QA-ANI-14's pendulum clause for V. |
| R-17 | **Swing model and landing velocity.** | The leap is a true parabola at **g_c = 84** (inside the brief's 60–120). The catch at 4.40 is a declared radial-velocity removal (impulse, R-29). **The swing 4.40–4.90 is C2's authored swoop**: the hand-to-anchor distance never grows, and speed falls monotonically 121.7 → 49. Release velocity is (0, 0, −49): **train + 13 studs/s** relative, pure −z, so the skid is straight. A 0.20 s parabola lands at train (−0.40, 3.0, 37.00) at 5.10, absorbing a vertical 16.8 studs/s with the Root drop. | C2 §5 solved it: the brief's pendulum has no landing solution (energy and geometry). The brief's own 1.2-stud skid in 0.15 s needs at least 8 studs/s average and 16 initial on a linear decay, so "≤ 8 studs/s relative" cannot hold. | Brief §4.6 step 4 ("pendulum"), §7.2 "true pendulum", S04 "at most 8 studs/s", and §9.3's pendulum use for A. The `pendulum` kind stays in the schema, unused. |
| R-18 | **C-04 skid timing.** S04 says 5.10–5.25, C-04 says 5.10–5.30, and C2's prose says 5.30. | **Declared slide 1.2 studs along −z over 5.10–5.25** (13 → 0 studs/s, s(t) = 13t − 13.3t² − 133t³), **hold 5.25–5.30**, plants from 5.25. | C3 owns contacts; C2 §10 data. | C2 §4.2/§5.4 prose ("5.10–5.30"). |
| R-19 | **Pose anchor values** (C2 #9, #10). | C2's solved poses (§10): `PERCH_CROUCH` Root X −45 with a 1.5 drop; `THREE_POINT_LAND` −40 with a 1.55 drop; `FLYING_KICK_EXT` hips 55 with root pitch +15 and torso back 35. The torso turns 38° during the rise and the root yaw swaps at the push-off: the leap heads ENE, toward the oncoming train. | C2 owns the pose numbers (brief §7.4: "style anchors; chapter 2 owns the numbers"). FK shows the brief's anchors cannot reach the stone or the chest. | Brief §7.4 anchor values; S02 "facing east-south-east" for the leap direction. |
| R-20 | **Jab and cross hands.** | **C-10 is the left fist** (`Spider316_M1`) and **C-11 the right fist** (`Spider316_M2`). | Measured from the clips; C2 #5 and C3 #5 agree. Mirroring would make the stance southpaw for two strikes. | Brief §7.3 C-10 "right fist" and C-11 "left fist". |
| R-21 | **Fight blocking, and C2's prose against C2's data.** | **C2 §10 and C3 §8 data are the values.** Target start z 27.40; guard roots 32.30 / 32.15 / 31.85; uppercut roots 31.75 (target) and 34.34 (Spider-Man); hammer roots 32.50 / 34.40; hand and stomp z 34.40; twin-yank target root 36.0; Spider-Man's run before the spring z 42 → 40.6; the kick contact root (0.40, 3.31, 39.25) at pitch +15 with the soles on the chest witnesses at z 36.55. Where C2's prose tables in §4.2–§4.10 and §5.4 differ (for example §4.4's jab root 34.80, §4.7's knock v0 14.9 and hang point (roofHW, 0, 33.0), §4.9's kick root 37.20), **the §10 data block wins**. It is the version reconciled with C3, as C2's own header says. | C3 owns contacts (brief §11.4); brief §7.5 allows the refinement; C2's prose predates its §10 reconciliation. | Brief §7.5 blocking table; C2 §4.2–§4.10 prose numbers. |
| R-22 | **The hammer path.** The brief has one arc from the apex at 11.75 down onto him at 12.95. | **Two ballistic arcs at g_t = 36** (C3 §4.1). R7 is a back-flip launch from (0.20, 2.76, 31.75) at v0 (0, 18, −2), apex 11.75 at +4.5, cat landing at 12.25. R8 crouches 12.40, drives 12.60 and takes off at 12.75. R9 is the pounce: v0 (0, 8.10, 4.75), at 12.95 at (0.20, 3.86, 32.50) for C-14, landing at τ 13.20 (C-15). Spider-Man is **rising** at 12.95 (`SPRING_RISE`, root 2.8, torso pitch ≤ 10°), not crouched. | The brief's arc is impossible: an apex at 11.75 with contact above the launch at 12.95 (C3 OQ2, L01-0138). Every locked event is kept, and QA-ANI-14 applies to both arcs. | Brief S08a ("turns over at the apex and drops"), §7.1 and §7.5 at 11.75–12.95; L01 Q3's keyed apex-hang default. |
| R-23 | **Gravities.** | Spider-Man: the leap at 84; the knock, vault and kick arcs at 60. Target: **36** for all arcs, so the kick flight's vertical speed is **4.22** (not ≈ 9). Gravity is stated per segment (`ballistic.g`). | C2 OQ2; C3 OQ3 (implied by the brief's own launch numbers). | Brief S10b "9 up"; §9.3's single `gCine` as the only gravity. |
| R-24 | **Target clip substitutions.** | `TacPack Slash1`, `StanceA`, `BlockStart`/`BlockIdle` and `MovePack Land` are **not used** by the target. Key poses replace them: `T_RIDER`/`T_READY` plus a `StanceB` arm layer, `GUARD_HIGH`/`GUARD_MID`, `T_LAND_CROUCH`/`_B`, and the hook as keys plus a strike-aim constraint. `BlockBreak`, `Light1`/`2`, `Medium1`, `Heavy1`, `Middle` (0.75×), `DownedHit` (0.85×, arms and neck) and `Stunned` (40 %, head only) are used as C3 §4.2 specifies. L05 Q1 (Slash1 timing) is moot. | C3 #1–4 and #18. Each substitute fixes a measured QA failure: Slash1 strikes at 7.69, has 4 frames over 30° and a split stance; Land has a 64–70° roll; the pack's blade guard does not read without a blade. | Brief S01, S05, S07 and §7.1 clip names; L05 Q1. |
| R-25 | **Reaction details.** | `Light1` on the W-P yank and `Light2` on the twin yank (swapped). The lunge's front-foot plant is at **7.95** (C-T2). The target's block pushbacks are **declared slides**: 0.15 over 9.40–9.50 and 0.30 over 9.70–9.80 along −z. C-15 lands at τ 13.20, real 793/60 by C7's τ map. A.Pick is overridden: Spider-Man's hammer reaction is forced to `Heavy2`, an east knock. | C3 #8, #9, #13, #15 and OQ8. C7 §3.3 maps τ 13.20 to real 13.2177; C3's "13.233" is superseded by C7's map. | Brief S05 "plants at 7.85"; S07 "slides back 0.3" (undeclared); the C-15 time 13.25 used by C5. |
| R-26 | **Scale rule 4.** | Add C3 §6.2 rule 4 to the composer: block slides absorb scale differences, a slide that would reverse or fall under 0.05 is cancelled, and **up to 0.3 of the residual goes into Spider-Man's step-in** before the next strike, at s ≥ 1.3. The target-strike and arc rules of C3 §6.2-5 apply too. If a solve fails, the harness reports `C3-SCALE-FAIL`. | C3 §6.1 measured that rules 1–3 fail at 1.3 and 1.6. | Brief §9.6 rule 2 ("Spider-Man's motion unchanged"). |
| R-27 | **Run clip.** | `LocoPack322/Run` (BZ1 Stylized Run 1) at **1.6×** on {Root, Neck, Right, Left}, with keyed legs planted at C2's touchdowns. | `Run2` steps 37.8°/frame and fails QA-ANI-01. The BZ1 pack is the owner's default walk/run (2026-10-21). | Brief S12b "Run2 legs". |
| R-28 | **QA-ANI-09 measurement.** | Root yaw and torso pitch are measured on the **Torso part's unwrapped world yaw/pitch**, with HRP yaw also reported. The test passes if either reaches ≥ 15° in [c − 0.3, c], and ≥ 30° yaw for the C-12 spin. Thresholds are unchanged. | C2 OQ8/#7: the M3 spin lives in the Root joint, so HRP yaw reads 0. | C8 QA-ANI-09 probe text ("unwrapped HRP yaw"). |
| R-29 | **Impulse boundaries.** | Add `impulse = true` to a root segment's start. It keeps the 0.05-stud position continuity but exempts velocity and orientation-rate continuity (validator rule 7). It is **allowed only at**: 4.40 (W-A catch), 11.25 (C-13 launch), 12.95 (C-14 knock), 13.30 (C-16 catch), 17.00 (C-25 launch), 1198/60 (W-Z zip start) and 20.30 (C-29 landing). Any other use is a validator error. QA-ANI-04's exemption windows add 4.40 and 1198/60 to C8's list. | C3 OQ1 and #11 (the brief's own design implies the jumps); C2 §10 uses the four non-contact ones. A 3-frame ramp would need 360–680 studs/s² and read as mush. | C3 OQ1's "only at hit-stop contacts"; brief §9.3's boundary rule for these seven instants. |
| R-30 | **C-20 constraint kind.** C3 names a 2-frame `strike` on the wall; C2 uses 2-frame `plant`s. | **2-frame `plant`s** at (CAR_HW, −2.30, 34.85) τ 14.7833–14.8167 (right) and (CAR_HW, −1.20, 35.20) τ 14.8833–14.9167 (left), with blend 1 frame. | Same effect; a plant is the schema's support constraint; C2 §10 data. | C3 §3.1 "strike RLeg/LLeg" for C-20. |
| R-31 | **Plants on crouched legs.** | The `plant` solver solves the hip aim **and** the leg's tuck translation y in [0, 2.0] when the target point is closer than the rigid reach (2.062·s). The residual is still reported. | C2 §1.5 and OQ7: rigid legs cannot shorten, and the owner's tucked-leg cheat is how every crouch holds its feet. | C7 §3.7 (aim only). |
| R-32 | **Look constraint and the Root share** (K8, L06 Q2). | The `rootShare` yaw (≤ 0.3) is applied in pass 1 before the plants (K8). It is forced to **0** while any strike or hand constraint on that actor has weight > 0 (L06 Q2). Neck aim last, the head leading by `lead` frames. | Both keep solved witnesses still: K8 for plants, L06 for strikes and C-16. | Brief §9.3 constraint order "plant, hand, strike, look" (C7 #K8). |
| R-33 | **Placeholders before G1.** | `"ROOF_HW-0.30"`, `"ROOF_HW-1.50"`, `"CAR_HW"`, `skirtY` (−(roofH + 2.4)) and `sp()` are replaced by numbers in the spec source **before** strict validation. Draft mode allows them only until G1. | C3 OQ9; C2 §10 notes; C4 §9 rules. | — |

### 2.3 Camera

| R | Conflict | Resolved value | Basis | Overrides |
|---|---|---|---|---|
| R-34 | **C1's camera moves** (C1 conflicts 1–17). | **Adopt C1 §7 in full.** S02: beyond the tower edge, high and south, looking north-down. S03: a north-east world-frame follow. S04: world-frame offsets with lag 0.06 and directional blends. S05: starts over his **right** shoulder. S06: reversed sweep (R-37). S07: 13.0 studs at 32°, launch to 56° at 13.4. S08a: keyed to the pounce at 48°. S09: low start, 78° → 55°, 45 % blend to anchor V. S11a: height 2.4. S11b: linear (R-35). S14a: (0.6, Y_SP + 0.2, −6.5) at 44°. S14b: (13, 100, −320) → (12.5, 97, −328). S15: east-front (R-36). S16: crane (R-38). S10b: 5.9-stud `out` recoil from real 17.05 and a 0.15 s aim hand-over. No event, hold, cut or space moves. | C1 owns framing (brief §11.4). Each change answers a measured failure of the shot's Information line or a §10 test. | Brief §6 rig lines for S02–S16. |
| R-35 | **S11b against QA-CAM-03.** | The push stays (0, 58, −240) → (0, 55, −352) over 18.25–19.10 with a **linear** ease (2.20 studs/frame). Lens 54° → 48°. | The ease-out starts at about 4.4 studs/frame and fails; the threshold may not be loosened. C1 #10, C8 #1 and L02 Q1 agree. | Brief S11b "ease-out". |
| R-36 | **S15 against the screen-direction law.** | (5.0, 57.0, −416.0) → (4.85, 57.0, −415.4) (smooth), aim (0, 51.5, −394), 50°, `side = neutral`, look-x −0.22. Heights regenerate with ROOF_Y and Y_SP (R-13). | The brief's (−5, 46, −401.5) looks about 68° east and fails QA-CAM-06 (C1 #13, C6 #9, C8 #2). | Brief S15 rig. |
| R-37 | **S06 orbit direction.** | Orbit around his head in `ref = "facing"`: azimuth **30° → 95° (9.00, smooth) → 100° (9.25)**, radius 3.2 → 3.6 → 4.0, height 0.3 → 0.8 → 0.6. The camera runs at full speed. | The brief's 35° → 110° ends behind him, so the dodge would read from the back of his head and the fist could not show at 8.02 (C1 §4.2). | Brief S06 rig; L04-0006 and L04-0025 (direction only). |
| R-38 | **S16 framing and the eight strands.** | Crane (0, 58.5, −417) → (0, 64, −419) on `out2` (heights regenerate: ROOF_Y + Y_SP + 4.0 and + 9.5). The aim is locked to his torso, offset (0, 1, 4) → (0, 1, 6). Lens 54 → 56. DOF focus 60, radius 45, near 0.5. **"Eight strands in frame" means each strand's first 12 studs from his hands.** Strand **L5 (W-S9) anchor lowered 4 studs to (−18, 66, −372.2)**, inside C4's ±4 tolerance (`hmap.json`: the west face is 102.7 high there), so a sixth anchor enters the picture. | The brief's crane puts him under the bottom bar from about 27.5 and shows 30 % fill (C1 §4.4, C4 #4). C1 OQ5 default. | Brief S16 rig; C4 §3.1 W-S9 y 70. |
| R-39 | **S04 against QA-CAM-03.** C1's nominal path peaks at 2.59 studs/frame, and C1 OQ1 proposes measuring relative to him. | **The 2.5 threshold stands, in city space.** If the built S04 exceeds it, Phase C applies this fix and stops at the first step that passes: (a) hold the follow offset at (−1, −9, 9) over 4.20–4.40 by inserting `{4.40, {−1, −9, 9}, "hold"}`, and move the (−0.5, −7.5, 9.5) key from 4.45 to 4.55; (b) raise the lag from 0.06 to 0.08; (c) slide the lens along its view axis per C1 §1.6. Re-measure and log. | A chapter may not loosen a §10 threshold (§11.4). | C1 OQ1's relative-measurement exception. |
| R-40 | **CameraShake off and ReducedMotion.** | `CameraShake = false` **or** `GuiService.ReducedMotionEnabled` → zero impulse shake **and** zero FOV punches (S07, S08a, S10b, S14c). The **S14a drift stays**, because it is part of the path. `ReducedFlashes` multiplies shake and punch by 0.4. | C1 OQ4; C8 QA-ACC-03 (acceptance wins). | C7 §2.7 ("drift counted as shake"; punches kept with shake off); L05-0165's drift clause. |
| R-41 | **Shake roll and direction.** | A 323 variant of `CinematicMath101.shake` with its **roll term zeroed** (a local copy in the composer; the shared module is not edited), plus a per-impulse `dir` as C1 §7 lists. | C1 §1.4; L01-0152 and L02-0067. QA-CAM-07's ±0.5° holds either way. | C7 §3.9's reuse of the stock function with roll. |
| R-42 | **Impulses across cuts.** | Trauma = Σ over the impulses of the **current and the previous shot**, on real t, so the 17.50 slam's tail continues into S11a. | C1 §1.3. | C7 §3.9, which sums the current shot only. |
| R-43 | **S06 near-plane clearance** (L05 Q3). | QA-CAM-04's actor clearance is **0.6 studs in S06** and stays 0.5 elsewhere. C1's orbit keeps 3.2 studs from the passing fist. | Tightening is allowed (§11.4); `NearPlaneZ` reaches −0.5 on some platforms. | QA-CAM-04's 0.5 for S06 only. |
| R-44 | **Camera restore** (L02 Q4). | Restore `CameraType`, `CameraSubject` (falling back to the current character's Humanoid), `FieldOfView`, `Focus`, `MouseBehavior` and `MouseIconEnabled` only if the lease is still ours. **Do not write back the 0.00 CFrame**, because the body returned to a new place at 27.50 and the default camera rebuilds from the subject. | The 0.00 CFrame is stale after the HOLD310 return. | Brief §9.7 "restore every saved value" and C7 §5.3, for CFrame only. |
| R-45 | **Declared camera exceptions** (L01 Q8–Q10, C8 checklist list). | Declared in the spec and reported, not failed: the S03 roll-back rate (16°/frame, an authored spin, not QA-CAM-02); the S10b −12 % FOV punch (CAMERA-06); noseSlam 17.50 sitting 3 frames before the 17.55 cut (both locked; S11a opens on the skid as a match on action); the return through black (CAMERA-23; locked fade). | Locked events and the brief's signature moves. | Vault checklist CAMERA-02, -06, -09 and -23 as gates. |
| R-46 | **S01 fill, the S01 alternate and the ultrawide S16.** | S01's fill-zone backdrop is accepted, with C4's haze; the "east pass-by" alternate is dropped (geometrically impossible in 0.30–1.70). At 21:9 S16 shows 26 % fill, accepted with the near-field blur. The brief's S03 line "sky at the bottom" is dropped, because the train is the Information line. | C1 OQ6, OQ7, OQ9 and #15. | Brief S01 alternate; S03 subject line. |

### 2.4 Webs, effects and light

| R | Conflict | Resolved value | Basis | Overrides |
|---|---|---|---|---|
| R-47 | **Trails or Beam ribbons.** | **No Trail instances.** The smears are composer-drawn **train-space Beam ribbons** (C4 §4.5). Each samples the limb witness at ages 0, 0.03, 0.06 and 0.09 s, clamped to the window start; it is drawn as three `VFX_trail_soft` Beams (two on Low), widths 0.55 → 0.06 × scale and transparency 0.35 → 1, fading over 0.05 s at t1. Windows: T_FIST 9.05–547/60, T_HEEL, T_UPPER, T_HAMMER 12.80–12.95, T_SOMER, T_KICKLEG and T_KICKARM (C4 §9). C7 adds `C.Witness(actor, {part, off}, τ)` and drops the `Smear323a/b` Trails. | A world Trail on a 36–54 studs/s train shears 2.2 studs rearward and can lead the fist (C4 §1.4, measured). | Brief "Trail" wording in S06, S07, S09, S10a/b and §9.1; C7 §6.1 Smear323a/b; the Trail lifetimes of L02-0026 and L06-0027 (kept in intent). |
| R-48 | **Stitch strands entering the cab.** | **The cab-corner wrap** (C4 §3.4). Where the wrist-to-anchor line crosses the side plane abs(x) = hw behind the measured front outline, the strand's `from` is re-pointed to the cab's front corner `{part = Nose Body, off}`, and a 2–3-stud `cornerBeam` runs from the wrist to the corner. Once wrapped, a strand stays wrapped. This is allowed only while `SpiderWebs316` matches 24,275 B / FNV-1a 1579663719 (0x5E27C167). On a mismatch: straight lines and a one-time log `web_wrap_unavailable`. With the fallback stand point it never triggers. | QA-WEB-03 fails without it from the preferred stand point. The protected module is untouched. | Brief S13 "straight strands from the hands"; brief §9.1 "SpiderWebs316 unchanged" stays true (only a handle field is written). |
| R-49 | **Cab trickle end.** | 20/s world-shed trickle to **19.90**, fading by **20.20** with the CAB light. | The brief contradicts itself (S11a "until 19.1" against S12a "sparks trailing"). | Brief S11a "until 19.1". |
| R-50 | **Target rim light once it lies on its back.** | From 17.50 the cool rim moves to Torso (0, 0.6, −2.4), a top-light 2.4 studs above the supine chest. Brightness and colour are unchanged. | The brief's offset would sit inside the roof (C4 #6). | Brief §4.5 "behind the torso" from 17.50. |
| R-51 | **ExposureCompensation and bloom.** | ExposureCompensation **0**, saved and restored. Bloom (0.3, 22, 1.25) is fixed; sun rays 0.05 (CinemaPost132). If G1 shows the sun disc near white in S11b, add a `light` key ExposureCompensation −0.15 for S11b only. If the Neon `GlassLit` windows bloom, that role becomes Glass with reflectance 0.3. | C4 #7, OQ6; C7 agrees. | Brief §4.5 (silent on exposure). |
| R-52 | **TimeScale in holds and in the slow motion.** | Every time-scaled emitter, bursts and streams alike, takes **TimeScale 0.05 during each hold**. The slow motion follows {(7.95, 1), (8.05, 0.1, smooth), (8.95, 0.1), (9.05, 1, smooth)}. The sense ripple and the ribbons are not time-scaled. TimeScale is written only on change. If QA-VFX-03 shows the engine does not slow emission, FX multiplies `Rate` by TimeScale. | C4 #8 (an extension, not a change) and OQ8. | Brief §8.2 "the FX bursts" (now all emitters). |
| R-53 | **Burst sizes.** | Counts as v319 (flare 1, dots ≤ 9, ring 1, sparks ≤ 26 at scale 1.45). Sizes are **camera-fitted** (`fit`): flare ≤ 0.45·H, opaque ring ≤ 0.55·H, dust ≤ 0.35·H, where H = 2·d·tan(FOV/2) from the live camera at the burst. | 319's flare would fill three times the S10b frame (C4 #5). | Brief §9.9 implicit v319 sizes. |
| R-54 | **The flash.** | **One screen flash only, at 17.00.** The warm frame RGB(255,170,110) shows at transparency **0.78 on frame 1020 and 0.84 on frame 1021**, latched so the first rendered frame with t ≥ 17.000 always shows it. ColorCorrection Brightness +0.04/+0.02 with Tint (255,228,200). With `ReducedFlashes` or `HitFlash = false` there is no frame; the vignette pulses to (60,20,20) at alpha 0.8, decaying with e^(−(t − 17)/0.08). The medium hits get no flash. | C4 §6.5 and OQ9. A 22 %-opaque warm wash leaves both soles readable on 1020, and C8 QA-VFX-02 checks it. L03 Q6's one-frame guarantee is met by the latch. | L02 Q3 / L02-0104 (move to frame 1021); the brief's implication of flashes "at the declared hits". |
| R-55 | **Stitch bite timing.** | Each stitch strand bites (goes taut) at **stick + 21 frames** (0.35 s): 1268, 1280, 1292, 1304, 1316, 1328, 1340, 1352, 1406 and 1451 (/60). | C4 = C5 (inside the brief's 0.3–0.4 s). | — |
| R-56 | **W-Z stick and its sounds.** | W-Z fires at 19.95 and sticks **1198/60** (one frame), before the zip pull. C5's `goo` and `rope` rows at 20.00 move to **1198/60**. | C4 ⟂C5: cause before effect. | C5 §8.2 rows 20.00 (W-Z). |
| R-57 | **Strand rendering unknowns** (L03 Q5, L03-0081, 0174, 0178). | Phase C reads `SpiderWebs316` offline from the recovery save and records three facts: whether a lengthening line stretches its texture or keeps texel spacing, whether the Beams face the camera, and whether lines bow from attachment axes. The module stays unchanged. Any limit is judged in the S14b and S16 stills and logged. | Report-only facts. | — |
| R-58 | **Sun direction** (L05 Q4). | At stage build, read `Lighting:GetSunDirection()` once and log it. It passes if the horizontal direction is within ±25° of −z and the elevation is 5–20°. Otherwise C4 picks the nearest ClockTime in 17.0–18.2 (the `light` whitelist) that passes, and logs it. If none passes, keep 17.6/41, re-aim the per-shot warm key, and report. | Brief §4.5's intent (sun down the avenue) wins over its two numbers; nothing in the vault measured it. | Brief §4.5's ClockTime/latitude as unconditional. |
| R-59 | **Cocoon and pin.** | The pin is W-N1, fired from the left wrist at 1207/60. It sticks at 20.1667 and the line releases at 20.20. Its splat is 2.0 studs on the target's chest and lives to the end (`follow = target Torso`). The cocoon is `W.cocoon{target, life = 3.9, color}` at 25.60 and counts as 2 lines. It wraps the whole double (head included); its staged cause is the pin. | `SpiderWebs316` is protected, so W.cocoon cannot leave the head out. | L02 Q5's growth effect and L02-0100's head-out (rejected); L02-0001 adopted as staging. |
| R-60 | **Gate G1 views.** | G1 judges the car at 4, 12 and 40 studs **and** from S01 (long lens, 120–170 studs, sunlit face), S08b (car side at about 5.6 studs, 80°), S13/S14a (nose and windshield at 4.5–9 studs) and S14c (nose 5.5 studs from the lens), checking chrome and glass under the low sun. The decision rule is unchanged: if it fails, change only trainScale (1.4–1.8) and colour, then stop and report. | L03 Q7, L03-0169. | Brief §4.3 G1 (three distances only). |

### 2.5 Audio

| R | Conflict | Resolved value | Basis | Overrides |
|---|---|---|---|---|
| R-61 | **Voice gate.** | **Open** (O-1). `local SPIDER323_VO = true`. Run C5 §8.3: set `SpiderVO_DLG01 = "rbxassetid://77175360359742"` and `SpiderVO_DLG04 = "rbxassetid://111000855586601"`. DLG02/03/05 already exist. Five lines, measured volumes .85 / 1.00 / .75 / .90 / 1.00 at 5.30, 9.15, 14.60, 18.45 and 26.05. Captions are the owner's exact text, plain white. | The owner decision; ids already in the place; no upload. | C5 §5.1 default (closed), §8.5 step 2 ("leave false"), OQ1, conflicts 2, 3 and 9. |
| R-62 | **Two silences, one `hush`.** | `hush = "contact"` stays as a guard. **Every fight bed ends at 1012/60** (16.867), so beds are silent over [16.88, 17.00]; rumble and air restart at 17.15 with a 0.40 s fade-in. **Every bed ends at 1489/60** (24.817) with a 0.03 s fade, so beds are silent over [24.83, 24.95]; air returns from 25.20 over 1.0 s. `CinemaAudio264` is unchanged. | Live code: one hush field. C5 §3.6–3.7 computed the windows; QA-AUD-03 passes on bed volume alone. A bed ending exactly at 24.833 would still sound at 24.83. | C7 §9.3's note (beds end at `"hushStop"` with fadeOut 0.01); C8 OQ7 ("end at 24.83"). |
| R-63 | **Audio stop time.** | `stop = 28.3`. The last beds fade over 28.00–28.30 with the picture; `Destroy` at 28.50. | It matches R-05; `returnCover` would cut the beds at 28.00. | C7 §9.3 `stop = "returnCover"`. |
| R-64 | **Cue table form, and cue edits from C3.** | C5's **numeric** times stay (they resolve to the same frames as C7's event names). Edits from the contact owner: C-05 thud 5.55 → **5.65**; C-06 thud 5.85 → **5.95**; C-15 thud 13.25 → **793/60**; the target pivot 15.80 → **15.95**; **add** `{12.25, B.thud, .35, 1.10}` for the target's cat landing (C-T6); W-Z rows per R-56. | C5 OQ6 (a missing event name cannot silently drop a row); C3 owns the target's plants. | C7 §9.3's event-name form; C5 §8.2 rows 5.55, 5.85, 13.25 and 15.80. |
| R-65 | **Late captions and the audio preload** (D1, D4). | The director removes `C.Subtitles` rows whose line began more than 0.25 s before its first `Update` (D1). It preloads the 35 bank ids and the 5 VO ids when the module loads, alongside the mesh preload (D4). | C5 OQ4/OQ5 and C8 OQ5 agree; otherwise QA-AUD-02 fails for late clients. | C7 §5.1 preload (meshes only). |
| R-66 | **Flexible events carry their cues.** | When Phase C moves an F± event (logged), every cue, burst and constraint keyed to it moves by the same delta (C5 §4.18). The build log records old time, new time and the rechecked tracks. | L03-0150, L03-0157. | — |
| R-67 | **Defaults that need no change.** | `servo` is the whine; if it loops as a pulse, swap the eight M rows to `B.charge`. The score is a named gap (nil), with beds standing in; any future track is owner-approved and licensed, never film music. Built-in `rbxasset://` sounds are unused. The `VoiceLines = false` setting does not affect cutscene dialogue. | C5 OQ7, OQ9, OQ10; C8 QA-ACC-06; O-2. | — |

### 2.6 Technical contract, schema and QA

| R | Conflict | Resolved value | Basis | Overrides |
|---|---|---|---|---|
| R-68 | **`new()` budget** (K9). | Measure each phase. If either `CinematicActors104.new` exceeds 25 ms on a client, or `new()` exceeds 60 ms, report the numbers. **Do not edit the shared module.** | Brief §9.9; C7 §10. | — |
| R-69 | **QA-LIF-07 reading** (K10, C8 #4). | Pass = the server's `Combat.Hit` log time is within one server frame of startedAt + 17.00, **and** the client shows the C-25 contact at τ 17.00 on the synced clock, **and** the client-observed health drop falls in [17.00, 17.15]. | The HUD is hidden and the real bodies are parked at HOLD310, so no damage number is visible. | Brief QA-LIF-07 "damage number at 17.0 s ± 1 frame". |
| R-70 | **Kill switch** (K11). | The attribute `Spider323 = false` on `UltimateConfig101` skips the 323 config block. The director then sees Duration ≠ 28.5 and plays the 319 cut. Unset means 323 is live. | C7 §9.5. Both sides key off the same config, so the timing contract cannot split. | Brief §9.1 (no kill switch). |
| R-71 | **C7 schema extensions** (C1 OQ2, C1 §7 header, C2, C3 and C4 ext fields). | **All adopted** into `C.Validate` and the evaluators. *Camera:* `side`; follow `frame = "world"`; `toTrain = {t0, t1, pos, ease}`; orbit `center = {mid = {"spider","target"}, lag, y}`; aim forms `mix = {A, B}, w`, `mid` with `y`/`dz`/`lag`, `toward` + `dist`, `lead = {window, dist}`, `off`, `dir = {yaw, pitch}`, `{web = id, at = "anchor"}`; `pitchMax`; `aimBlend = {t0, t1, rampIn, rampOut, to, w, mode = "dir"}`; `shake` rows with `dir`; `dof` focus `"aim"` or `{dist = n}`; FOV keys `"speed"` with `speedFov`; `pos = {base = actor ref with at, keys}` (S10b). *Actors:* segment `impulse` (R-29); key `vel`; key `split = true` (declared leg split for QA-ANI-15); witness `offSpace = "train"`; the plant tuck solve (R-31); look root share (R-32); `scaleShift` with rule 4 (R-26); per-segment `g`. *Webs:* `splatLife`, `wrap`, `strain`, `sag`; `to` as `{part, off}` on a car or body. *FX:* `layers`, `size`, `dir`, `behind`, `fit`, `mirror`, `env`, `lowTier`, `rateFrom.law = "v2"`, `where = {contact = "C-xx"}`, witness lists, grade key form `{τ, sat, con, bri, tint, vig, ease}`; `trail` rows render as ribbons (R-47). *API:* `C.Witness(actor, name or {part, off}, τ)`. | Without them, city-space lag misplaces train riders by 2.9–5 studs, S04's anchor leaves frame, the contacts lose exactness and the C4 data cannot be read. C7 owns data shapes and accepts additions; none changes brief §9.3's locked core. | C7 §2.6–§2.9 field lists (extended). |
| R-72 | **C8's requests to C7.** | Add the `run` pattern option (dt cycles landing on k/6 s checkpoints), `FX:Webs()` (handles by id), `FX:Stats()` (emission counters) and the Studio-only QA features: the `SpiderQA323` summary line, the timecode and `SpiderQA323FX = false`, gated by `RunService:IsStudio()` and the attribute. `EffectsQuality = "Low"` is honoured by FX and the stage. | C8 OQ3, OQ6. | — |
| R-73 | **Validator additions.** | Add to C7 §2.10: orientation continuity ≤ 2° and angular velocity ≤ 5 % at boundaries, except at impulse and declared-spin boundaries (L01-0061); strictly increasing keys with no duplicates (L06-0057); every cut on an exact frame (L06-0345); C2 §1.4 joint ranges as warnings (L06-0074); the impulse whitelist (R-29); loop-seam check at load, crossfading 0.1 s if a seam step is > 30° (L05-0021, L06-0203); weights in 0–1 (L06-0004); clip holds its last frame through blendOut (L06-0044); clamped Catmull–Rom tangents at local extrema of root height (L06-0062). | Ledger proposals accepted (§7). | C7 §2.10 (extended). |
| R-74 | **QA-ANI-01 strictness** (C8 OQ2, L01 Q6). | The brief's **30° per 60 Hz frame gates**. The 30 fps-equivalent and the per-second values (joints 900°/s, aim 120°/s) are reported. The probe self-test runs `legacy319` at **30 Hz** and must reproduce 81/29/16. | A chapter may not change a §10 threshold; the self-test needs the teardown's method. | — |
| R-75 | **Contact penetration band** (C8 OQ9, L01 Q7). | The §7.3 tolerances gate. The ANIM-15 band (−0.02 to +0.10) is **reported only**. | Same rule as R-74. | L01 Q7's "tighten where reachable" as a gate. |
| R-76 | **Probe methods that the brief's wording cannot measure literally.** | QA-ANI-14 by a least-squares parabola on τ; QA-ANI-12 by oriented part boxes; QA-VFX-03 by emission counters and property curves; QA-WEB-05 excluding pooled, disabled instances, whose pool must not grow (QA-LIF-04). | C8 #5, #6, #9, #10 (float32 precision, engine limits). | Brief QA-ANI-12 "bounding-box", QA-VFX-03 "particle counts", QA-WEB-05 "nothing survives". |
| R-77 | **Vault checklist rules the brief overrides on purpose.** | Reported, not failed: TIMING-04 (S06: 1.10 s slowed including ramps, camera at full speed); ANIM-21 (S14a 9 Hz tremble); **ANIM-22** (final pose hold: the salute stays at 27.40, back to `HERO_EASE` by 27.95, held under the fade); TIMING-08 (DLG_05 runs under the fade); CAMERA-02, -06, -09 and -23 (R-45). | Locked events; C8 list. | L01 Q11 (salute moved to 27.30 as the final hold), rejected. |
| R-78 | **Interrupt and Play additions.** | QA-LIF-03 interrupts at **3.0, 12.0, 16.98, 17.02 and 24.0**. Play session A includes a second T at about 12 s, Esc at about 6 s, a reset mid-hang at about 14 s, a fully zoomed-in activation and a third cycle after respawn (C8 §6). Two-client tests are optional, run only with ≥ 12 GB free memory. | L01-0052, L01-0026, L04-0110, L05-0238; C8 OQ8. | Brief QA-LIF-03 list (extended). |
| R-79 | **Real Studio pixels for G1** (C7 OQ5). | **Default:** atomic sessions plus `export` plus an offline Blender render (G1-offline), then the owner's recorded Play sessions for final visual acceptance. A two-call Studio capture (scene alive between calls) bends owner rule 12, so it goes to the owner as **D4**. | Owner Studio-safety rule; owner reference-first rule (visual review is still required, in Play). | — |
| R-80 | **The one slow-motion beat (S06)** against the owner's "little slow-motion" and "hit-stops rather than slow-motion" (C6 OQ4 and #7, L01 Q5). | **Keep S06:** 7.95–9.05 (1.10 s with ramps, 0.90 s at full slow), a perception beat, not a strike. The camera runs at full speed, and it is the cut's only slow motion. Declared as TIMING-04's exception. | The locked train profile; the owner's 2026-10-11 line asks for "little slow-motion", not none; every strike uses hit-stops. Two owner lines pull in different directions, so it goes to the owner as **D3**. | — |
| R-81 | **Reference receipts and wording** (C6 conflicts 1–6 and 10, OQ1–3, 5–10). | M1/M2 beats that no written source confirms are labelled "memory, unverified beat". The S03 roll-back is labelled "our device". S02's crouch receipt is SM2 88 s plus the owner's crouch image (120 s is a camera and light receipt only). S07 is cited as Rivals 14.8–16.7 s. S10 is credited to M6 only. Recalled film timestamps are dropped. There is no oncoming train. C6's receipts are adopted as written; the car width is the brief's 8.0 (walkable 2·ROOF_HW). | C6 owns references; evidence-level rules. | Brief §3.3 wording for M1–M3; brief S02 and S07 reference lines; plan C6 scope ("5-wide/8-wide"). |
| R-82 | **Place state after the 2026-10-23 unban.** This is not in the chapters; it comes from the session records. | Phase C step 0 also checks: (a) whether the staged `Pending323/animation` (323g) pass is installed, in which case `LocoPack322` is 66,149 B / FNV 1130960222 and `P.Clips.Run` must still exist; (b) that none of the ids this cut uses (the 17 `VFXTextures181` keys, strand 80963139231692, splat 108696183532523, vignette 73347925956974, the 35 `Sound135` ids, the 5 VO ids and the Monorail188 meshes) is among the 16 assets whose 188 references `apply_moderation` cleared. A cleared id is a stop-and-report, never a re-upload. | Live state differs from the recovery save the chapters read. | C7 §12's re-check list (extended). |
| R-83 | **Voice provenance wording** (C5 conflict 1). | Records describe the five lines as **owner-made ElevenLabs speech** (C2PA `trainedAlgorithmicMedia`), not microphone recordings. Phase C writes this into the `spider-323-ult` section of `04 Characters and Pop Culture/SMASH Roster/Spider-Man.md`. No game change. | C5 §5.1 measured the files. | Brief Appendix A "owner's own recordings". |
| R-84 | **Small technical defaults** (C7 OQ6, OQ10, §5.9). | The lurch is one rigid train frame pivoting about the Mid car's beam contact (pitch −1.5° peaking at 0.07 s, dy −0.3, 0.35 s). The composer warms up only on clients whose hero is Spider-Man; others compile in `new()` under the black opening. The pre-existing edge (a `Stop` during `AS310.await` is ignored) is recorded, not fixed. | C7 defaults; no conflict with any rule. | Brief §4.4 "all cars pitch" (one rigid frame). |
| R-85 | **The S04 and S09 anchor witnesses in frame.** | S04 blends 30 % (direction mode) toward web A over 4.20–4.70 and toward the landing roof over 4.65–5.30. S09 blends **45 %** toward web V over 14.55–15.10 (ramps 0.18 / 0.30). | C1 §7, which meets C8's witness at 4:3. | L03 Q4 default (25 %). |

## 3. Hand-off (`⟂`) replacements

The chapters carry 120 hand-off marks. They are replaced as groups, because every mark of a kind takes the same final value. Phase C reads the final value from the listed source, never from the marked nominal.

| Mark | Count (chapters) | Nominal in the text | Final value and source |
|---|---|---|---|
| ⟂G1 (ROOF_Y, ROOF_HW, CAR_HW, skirtY, stand point) | C1, C2, C3, C4 | ROOF_Y 57.4, ROOF_HW 3.5, CAR_HW 4.0, SP (0, −5.5, −1.8) | Nominal roofH 9.648 (ROOF_Y 57.648), ROOF_HW 3.5, CAR_HW 4.0, SP (0, −5.5, −1.8), skirtY −(roofH + 2.4); final = G1 measurement (R-09, R-13, R-33) |
| ⟂C2 (stand point, Spider-Man timing, poses, palms) | 1 C1, 10 C4, 4 C5, 1 C6, 1 C7, 1 C8 | Y_SP −2.9; wrists (±2.4, −2.1, −1.2); brief pose anchors | Y_SP = SP.y + 3.32; palms SP + (±2.56, 3.55, 0.93); poses and timing = C2 §10 data (R-13, R-19, R-21) |
| ⟂C3 (witnesses, target path, plants) | 2 C1, 10 C2, 6 C4, 6 C5, 1 C6, 1 C8 | brief §7.5 blocking | C3 §3.3 witness table, §3.2 plants, §4.1 root segments, §8 data; K = (0.40, 3.15, 36.55) at s = 1 (R-21, R-22, R-25) |
| ⟂C4 (anchors, effect times, lights, flash) | 1 C1, 2 C2, 11 C5, 4 C6, 3 C7, 1 C8 | brief anchors and FX lines | C4 §3.1 web table with W-A (18.0, 128, 300) (R-15), W-V (R-16), W-S9 y 66 (R-38); C4 §6 lights and §6.5 flash (R-54); stitch bites stick + 21 frames (R-55) |
| ⟂C5 (audio rows) | 2 C4, 3 C6 | brief audio lines | C5 §8.2 with R-56, R-61–R-64 edits |
| ⟂C1 (camera, DOF, framing) | 1 C2, 5 C4, 2 C6, 2 C7 | brief rigs | C1 §7 block with R-34–R-46 and R-85 |
| ⟂C7 (schema fields, director behaviour, accessors) | 8 C1, 2 C2, 4 C3, 5 C4, 3 C5, 7 C8 | proposals | All adopted (R-29, R-31, R-32, R-47, R-65, R-71–R-73) |
| ⟂C8 (measurement) | 3 C2, 2 C5 | — | R-28 (QA-ANI-09 on Torso yaw), the W-A catch exemption under QA-ANI-04 (R-29), C5's QA mapping as C8 §2.5 |

## 4. Chapter conflict lists and open questions, item by item

"Default" means the chapter's own default answer is adopted unchanged.

| Item | Resolution |
|---|---|
| C1 conflicts 1–16 | R-34 (#4 → R-34; #5 → R-37; #10 → R-35; #13 → R-36; #14 → R-38; #15 → R-46; #16 → R-34) |
| C1 conflict 17 | R-14 |
| C1 OQ1 | R-17 (swoop) + R-39 (no relative QA-CAM-03) |
| C1 OQ2 | R-71 (all five extensions and the rest) |
| C1 OQ3 | R-13 (fallback heights adopted) |
| C1 OQ4 | R-40 |
| C1 OQ5 | R-38 (first 12 studs; L5 lowered 4) |
| C1 OQ6–OQ9 | R-46; OQ8 default (C1's S14b and S15 redesigns, brief positions as documented alternates) |
| C2 conflicts 1–4 | R-17, R-17, R-18, R-16 |
| C2 conflicts 5–10 | R-20, R-27, R-28, R-21, R-19, R-19 |
| C2 OQ1–2 | R-17, R-23 |
| C2 OQ3–4 | R-21, R-20 |
| C2 OQ5 | R-15 (the anchor moves to (18.0, 128, 300), not C2's (23.9, 140, 290)) |
| C2 OQ6–8 | R-16, R-27, R-28 |
| C2 OQ9 | Default: hangs facing south, left side to the car |
| C2 OQ10 | R-19 |
| C3 conflicts 1–4 | R-24 |
| C3 conflict 5 | R-20 |
| C3 conflicts 6, 10, 14 | R-22, R-23 |
| C3 conflicts 7, 16 | R-21 |
| C3 conflicts 8, 9, 13, 15 | R-25 |
| C3 conflicts 11, 12 | R-29, R-26 |
| C3 conflicts 17, 18, 19 | R-16, R-24, R-14 |
| C3 OQ1–6 | R-29, R-22, R-23, R-24, R-20, R-26 |
| C3 OQ7 | Default: Spider-Man's required poses are binding on C2 (met in C2 §10) |
| C3 OQ8, OQ9 | R-25, R-33 |
| C3 OQ10 | Default: report costume overlaps in the scale test; never hide costume pieces |
| C4 conflicts 1–3 | R-48, R-47, R-49 |
| C4 conflict 4 | R-38 |
| C4 conflicts 5–9 | R-53, R-50, R-51, R-52, R-08 |
| C4 conflict 10 | R-80 |
| C4 conflicts 11, 12 | R-14, R-15/R-16 |
| C4 OQ1–4 | R-48, R-48, R-38, R-47 |
| C4 OQ5–10 | R-49, R-51, R-16, R-52, R-54, R-55 |
| C5 conflicts 1–3 | R-83, R-61 (O-1), R-61 |
| C5 conflicts 4–6 | R-08, R-65, R-65 (subtitles on real t; already in C7 §3.1) |
| C5 conflicts 7–11 | R-62, R-55, R-61, R-62/R-63/R-64, R-05 |
| C5 OQ1 | R-61 (owner: open) |
| C5 OQ2 | Default: 319/316 lines untouched; the owner already chose to keep all live clips |
| C5 OQ3–7 | R-62, R-65, R-65, R-64, R-67 |
| C5 OQ8 | Default: the listening pass under C5 §7.6 |
| C5 OQ9–10 | R-67 |
| C6 conflicts 1–6, 10 | R-81 |
| C6 conflict 7 | R-80 |
| C6 conflict 8 | Noted only (the locked profile) |
| C6 conflict 9 | R-36 |
| C6 OQ1–3, 5–10 | R-81 (OQ7 → C4 §2.3 splats 1.8 studs, existing texture) |
| C6 OQ4 | R-80 / D3 |
| C7 K1–K3 | R-12 |
| C7 K4, K5 | R-05, R-06 |
| C7 K6, K7 | R-10, R-09/R-11 |
| C7 K8 | R-32 |
| C7 K9, K10, K11 | R-68, R-69, R-70 |
| C7 OQ1–4 | R-05, R-12, R-12, R-12 |
| C7 OQ5–7 | R-79 / D4, R-84, R-10 |
| C7 OQ8–10 | R-69, R-62, R-84 |
| C8 conflicts 1–4 | R-35, R-36, R-01, R-69 |
| C8 conflicts 5, 6, 9, 10 | R-76 |
| C8 conflicts 7, 8 | R-14, R-62 |
| C8 checklist overrides | R-77, R-45 |
| C8 OQ1–3 | R-01, R-74, R-72 |
| C8 OQ4 | R-14 |
| C8 OQ5–9 | R-65, R-72, R-62, R-78, R-75 |

## 5. Ledger open questions

| Ledger question | Resolution |
|---|---|
| L01 Q1 (frame rate) | R-01 |
| L01 Q2 (Eclipse) | R-02 (tools adopted as authoring aids; D2) |
| L01 Q3 (target air time) | R-22 (C3's two arcs, not an apex hang) |
| L01 Q4 (skip) | R-04 |
| L01 Q5 (S06) | R-80 / D3 |
| L01 Q6, Q7 | R-74, R-75 |
| L01 Q8–Q10 | R-45 |
| L01 Q11 (final hold) | R-77 (rejected; the salute stays at 27.40) |
| L02 Q1 | R-35 |
| L02 Q2 | R-47, R-52 (train-space carriers; ribbons instead of Trails) |
| L02 Q3 | R-54 (rejected; the flash stays on 1020–1021) |
| L02 Q4 | R-44 |
| L02 Q5 | R-59 |
| L02 Q6 | S16 is the answering image; C1's east-front S15 keeps the beam end; adopted |
| L02 Q7 | Adopted: the salute is a hand-to-brow-then-out forearm path (C2 `SALUTE_UP`/`SALUTE_OUT`) |
| L02 Q8 | Adopted: hemisphere flips at decode (C7 §3.2) and known-failing controls (C8 §2.7) |
| L03 Q1 | R-02 |
| L03 Q2 | R-01 |
| L03 Q3 | R-47, R-52 |
| L03 Q4 | R-85 (45 %) |
| L03 Q5 | R-57 |
| L03 Q6 | R-54 (latched frame) |
| L03 Q7 | R-60 |
| L04 Q1 | R-01 (its 60 fps sweep default is rejected for C8's seconds rule) |
| L04 Q2 | R-02 |
| L05 Q1 | R-24 (moot) |
| L05 Q2 | R-02 (its KeyframeSequence import formula is adopted) |
| L05 Q3 | R-43 |
| L05 Q4 | R-58 |
| L06 Q1 | R-07 (rejected) |
| L06 Q2 | R-32 (adopted) |

## 6. Consistency check (plan 01 §2.3)

Each check was run here against the chapter texts and data blocks.

| Check | Result |
|---|---|
| Event times equal brief §8.1 | Pass. C1 shot boundaries (§7 `t0`/`t1`), C4 web fire, snap and refire times, C5 VO placements and the C2/C3 contact times equal §8.1. Off-grid brief times are rounded as R-08 lists, and those frames equal the brief's own frame column. |
| Shot ids and boundaries across C1/C4/C5/C6/C8 | Pass. 23 shots S00–S16, cuts on frames 18, 102, 156, 252, 321, 480, 555, 765, 804, 873, 957, 1008, 1053, 1095, 1146, 1194, 1239, 1335, 1383, 1446, 1515 and 1593 (C8 §2.4 = C1 §7 = brief §8.1). |
| Contact ids and times across C2/C3/C4/C5/C8 | Pass, after R-20 (hands), R-25 (C-15 at τ 13.20) and R-64 (four C5 rows follow C3's plants). C-25 at 17.00 has a 3-frame hold everywhere; C-10…C-14 at 9.40, 9.70, 10.40, 11.25 and 12.95. |
| Holds and the τ map | Pass. {10.40, 2}, {11.25, 2}, {12.95, 2}, {17.00, 3} in C1, C2, C3, C4, C5, C7 and C8. Catch-up per R-07. |
| Train profile | Pass. C7 §2.3 speed keys = brief §4.4. Z0 = 487.508 for vC 36 (C7 and C4 agree to 0.01), zNose(24.95) = −398.5. |
| Schema fields equal to C7 | Pass after R-71. Every field used by the C1, C2, C3 and C4 data blocks is in C7 §2 or in the R-71 list. |
| Web schedule | Pass. 18 rows (A, P, V, Y1, Y2, Z, N1, S1–S10, cocoon). Peak live lines 10; eight strands alive from 23.75 (C4 R12 self-check). R-15 and R-38 change positions only. |
| Budgets | Pass on paper. Heaviest moment about 105 particles (≤ 600), lights ≤ 3, brightness ≤ 2, web lines ≤ 10 (C4 §8). |
| Owner rules | Pass. Non-mesh VFX only; warm, never white; no comic treatment; letterbox and plain white subtitles; tucked crouches; kick standard (R-01); no uploads; no skip; backups `_pre323s`; never save or publish. |

## 7. Ledger proposals

The 163 ledger entries that carry a proposal were decided as follows. Every proposal not listed here is **accepted**, and its row in [04a](04a%20Ledger%20adoptions.md) names where it lands.

- **Rejected (13):** L01-0074 (no voice duck needed); L02-0100 (cocoon head-out); L02-0104 (flash on 1021); L02-0140 (swan/brace framing rhyme, rejected by C1); L03-0001 (ring cleared within the hold); L03-0030 (chest-plane ring); L03-0089 (three spark families); L03-0093 (0.2 s interrupt cover); L03-0096 (steam wisp at the stop); L04-0123 (log ring); L05-0058 (fractional masks); L05-0252 (single-write assert, rejected by C8); L06-0452 (trapezoid catch-up).
- **Accepted in part:** L01-0163 (lurch balance only); L05-0051 (one written ease rule, C7's direction); L05-0165 (ReducedMotion without the drift); L02-0006, L04-0006, L04-0025 and L04-0067 (all but the S05 start side and the S06 direction).
- **Accepted in intent:** L02-0026, L06-0027 (ribbons instead of Trails).
- **Accepted with a changed value:** L03-0136 (45 %, not 25 %); L06-0444 (an assert on the authored swoop, not a pendulum).
- **Notable accepted proposals:** L01-0061 and L06-0062 (validator and tangent rules, R-73); L02-0088 (camera restore, R-44); L03-0169 (G1 views, R-60); L05-0219 (sun check, R-58); L06-0075 (look rule, R-32); L03-0079 (this second-reader pass).

Totals (04a): **642 adopted** (any form), **809 rejected**. The rejected set is 794 NOT-APPLICABLE, 6 SUPERSEDED and the reconciliation rejections. No entry is unaccounted for.

## 8. Decisions that need the owner

Four decisions remain, each already defaulted, so Phase C can proceed on the defaults. Phase C asks the owner in plain words and logs the answer.

| # | Question for the owner | Default applied | If the owner chooses the other way |
|---|---|---|---|
| **D1** | Hit-stops: should the freeze on each big hit last **2–3 frames at 60 fps** (0.03–0.05 s, a sharp "tick"), or **2–3 frames at 30 fps** (0.07–0.10 s, a heavier, more visible stop)? | 60 fps: 0.0333 s at 10.40, 11.25 and 12.95; 0.0500 s at 17.00 (locked brief value) | The holds double (0.0667 s and 0.1000 s). The catch-up windows must lengthen to at least 0.75 s and 1.12 s to stay under 1.09× (rate = (c + d)/c). That is a brief §8.2 change Phase C logs; every event time stays. |
| **D2** | Your rule says Eclipse Animator and VFX Forge are the tools. Is it OK that they are used to **author and review** the poses and effect presets, while the cutscene itself plays through the game's own runtime code? Publishing Eclipse animations would need new uploads, and Forge's runtime does not clean up between scenes. | Yes: Eclipse and Forge author and review, the composer and SpiderFX323U play; nothing uploaded (R-02) | Playing Eclipse clips as Animation assets would need one upload per clip, against your no-upload decision. Shipping Forge's runtime would need a cleanup fix to a module outside this task. |
| **D3** | Keep the one **spider-sense slow motion** (S06, about 1 s, a dodge with the camera at full speed, like *The Amazing Spider-Man 2*)? Your notes ask for little slow motion and hit-stops on hits. | Keep (R-80) | The dodge plays in real time with a 2-frame hold at the fist pass (9.10). The locked 7.95–9.05 dip in the train profile becomes cruise, which is a brief change. C1 S06, C2 §6, C3's lunge, C4's TimeScale keys and C5's slowed beds are then re-authored before Phase C builds Act II. |
| **D4** | For the first look at the train model (gate G1), may Claude take **real Studio screenshots** with the preview left open between two calls? Your safety rule asks for previews to be cleaned up in the same call. | No: offline Blender renders plus `export`, then your own recorded Play sessions for the final look (R-79) | One approved two-call capture in Edit mode, with nothing else running, cleaned up in the second call. |

Not owner decisions, because they are settled by rules or physics: length 28.50 (R-03); no skip (R-04); voice ON (owner, O-1); no uploads (owner, O-2); the swing model (R-17); every camera, contact and effect change above.

## 9. Word counts

Counted with `wc -w` on 2026-10-23, after this file, 04a and 05 were written.

| Part | Files | Words |
|---|---|---|
| Brief | 00 Master brief | 16,923 |
| Plans and teardown | 01 Chapter plan, 02 Note ledger plan, 03 Current cutscene teardown | 12,842 |
| Chapters | C1–C8 | 118,322 |
| Reconciliation | 04 Reconciliation | 10,849 |
| Ledger adoptions (consolidated appendix) | 04a Ledger adoptions | 24,876 |
| Build sheet | 05 Build sheet | 8,590 |
| **Folder total (brief + plans + chapters + 04 + 04a + 05)** | 15 files | **192,402** |
| Ledgers (evidence, counted separately) | ledger_01…06 | 129,170 |
| **Everything including the ledgers** | 21 files | **321,572** |

`wc -w` counts tokens separated by spaces, so table pipes and code are included. The `ledger_batches/*.txt` path lists are not counted.
