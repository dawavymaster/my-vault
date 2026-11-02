---
title: "Battle Beast Ultimate 324 — C8 QA and acceptance"
tags: [battle-beast, thragg, ultimate, cutscene, phase-b, chapter, qa, acceptance, update-324]
date: 2026-10-24
status: phase-b-chapter
implementation: false
---

# C8 — QA and acceptance

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [C7 Technical implementation and data](C7%20Technical%20implementation%20and%20data.md) · precedent [323 C8](../../Spider-Man%20Ultimate%20323/chapters/C8%20QA%20and%20acceptance.md), [323 build sheet](../../Spider-Man%20Ultimate%20323/05%20Build%20sheet.md), [323 build log](../../Spider-Man%20Ultimate%20323/06%20Build%20log.md) · [Quality assurance studies](../../../../10%20Optimization%20and%20QA/Development%20Studies/Quality%20assurance/INDEX.md) · [VFX and animation compliance checklist](../../../../14%20Studio%20Production/Workflows/VFX%20and%20animation%20compliance%20checklist.md) · [Reference-first creation and visual acceptance](../../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)

This chapter makes brief §10 executable for "WORTHY ADVERSARY". Every acceptance id becomes either a probe that the lead runs in Studio **Edit** through `ServerStorage.BeastUltPreview324` (what it measures, how it samples, the pass rule, the scales and frame patterns it runs at, and a control that proves it can fail) or a manual step: a visual review against a receipt, or a Play procedure the owner performs while no agent touches Studio. The harness is the 323 harness (`SpiderUltPreview323`, `QA323`, `ActorsShim323`) with the smallest changes; section 4 lists every one. Nothing here changes a creative value or moves a locked event. Where a threshold here is stricter than a chapter's, this chapter wins (brief §11.4); it loosens nothing in §10.

What is new for QA in this cut, compared with 323, is short and decides most of the chapter:

1. **Two clocks that diverge for real.** In 323, τ and real time differed only inside short hit-stop catch-ups. Here τ runs at 0.1 for 1.90 s, ramps on both sides and loses 0.1167 s to two holds with no catch-up (brief §8.2). A probe that samples real frames sees a body moving ten times slower than it is authored and passes motion that would pop at full speed. The motion probes therefore sample the body clock (QA-ANI-19), and the camera and audio probes sample real time.
2. **Airborne contacts.** K-05 (fist to fist) and K-06 (fist to chest) happen in the sky with no feet on anything. The 323 scale solve moved planted bodies; here it must move flying ones without breaking their ballistic arcs.
3. **One composition is locked** (QA-CAM-10, the comic splash frame) and **one colour family is forbidden** (QA-VFX-07, nothing that reads as blood).
4. **A kill switch with no older cut behind it** (QA-LIF-07). Battle Beast had no cinematic ultimate; "old behaviour" means exactly what his T did before this change.

## 1. QA philosophy for this cut

Numbers gate, eyes approve, Play confirms. A probe can prove that a fist sat 0.08 studs from a chest; it cannot prove the haymaker reads as the decisive blow, and a strong still cannot prove the slow motion did not stutter between stills ([validation by shot intent](../../../../01%20Cutscenes/Development%20Studies/Cinematography/A%20cinematic%20validation%20pass%20organized%20by%20shot%20intent.md), [visual regression with matched conditions](../../../../10%20Optimization%20and%20QA/Development%20Studies/Quality%20assurance/Visual%20regression%20with%20matched%20conditions.md)). Every claim in a report names its evidence:

| Evidence | Proves | Does not prove | Report label |
|---|---|---|---|
| Static check (Source text, fingerprints, config values) | Wiring, contract, protected modules unchanged | That anything runs | static |
| Harness probe in Edit | Timing, poses, contacts, clearance, cuts, composition numbers and determinism of the composed scene | Look; runtime-only failures (Edit has plugin rights, no streaming, no network, no particle simulation we can count) | Edit-verified |
| Owner Play session, recorded | The integrated cut on a client: look, timing, damage authority, settings, interruption | Other devices and networks | Play-verified (date) |
| Reviewer judgement against a receipt | Each shot's "must read" line | Anything numeric | visually reviewed (mode) |

Rules, carried from 323 and the vault:

1. **Independent oracles.** Times come from brief §8.2–8.3 (recomputed here in section 2, not read back from the composer); the sand plane and column shafts come from the 281 manifest (`Blender/BattleBeast281/out/BB281_Ruins_manifest.json`, `_hero`); contacts come from the posed doubles, never the composer's own tables ([behavior oracles](../../../../10%20Optimization%20and%20QA/Development%20Studies/Quality%20assurance/Behavior%20oracles%20before%20automation.md)).
2. **Every probe must be able to fail.** Its known-bad control (section 6) runs before a green result is trusted. There is no legacy Battle Beast cut to use as a bad fixture (the 281 cut never shipped), so the controls are synthetic and spec mutations.
3. **Review order:** effects-off animatic, camera, final effects, interruption, under matched conditions.
4. **Gates do not average.** Contract, motion, contact, camera, effects, audio, timing and lifecycle are reported separately; a numeric pass never offsets a visual fail.
5. **Not run is not pass.** A failure stays open until the same scenario is re-run after the fix ([evidence labels](../../../../10%20Optimization%20and%20QA/Development%20Studies/Quality%20assurance/Evidence%20labels%20and%20test%20completion.md)).
6. **Risk order:** the clash (K-05/K-06 at every scale) and the slow-motion pops first, because the owner's standing complaint is twitches and missed contact; then the splash composition, cuts and screen direction; then lifecycle, effects, audio ([risk-based selection](../../../../10%20Optimization%20and%20QA/Development%20Studies/Quality%20assurance/Risk%20based%20test%20selection.md)).
7. **Completion levels:** authored candidate, Edit-verified, visually reviewed (say Studio recording or stills), integrated (Play).

### 1.1 What 323 taught, and the probe that carries each lesson

Every pass-1 to pass-3 lesson in the [323 build log](../../Spider-Man%20Ultimate%20323/06%20Build%20log.md) becomes a check here:

| 323 finding | Where it surfaced | 324 response |
|---|---|---|
| Pops appeared only at non-default target scales (pass 2 FOUND 3) | `steps` at 1.3–2.0 | QA-ANI-01/19 run at every scale, not only 1.0 |
| The strike constraint pulled limbs toward the receiver mid-swing (pass 3) | `diag_pops` base-vs-full split | the same diagnostic is ported (`diag_pops324`); a pop whose base pose is clean is a constraint defect |
| Plants drifted when the scale solve shifted bodies (pass 3) | `plants` | declared step-ins and hops are read from `C.Steps`; here the solve acts on airborne roots, so QA-ANI-14 runs at every scale too |
| The 2.0 target was clamped and missed (pass 2); 2.3–2.65 still miss three contacts (pass 3 FOUND 1) | `contacts` | gate at 0.8–2.0, report 2.3 and 2.65 |
| The director's own lease check caused a 3.39 ms frame (pass 2) | `run` worst frame | QA-PERF reports the top eight frames with their times; any frame over 1.5 ms is attributed before it is excused |
| `new()` 53–103 ms (budget 60) | setup timing | measured per scale, labelled proxy; the Play summary line is binding |
| The geometry oracle failed: city clones raycast as box hulls (pass 1) | oracle rays | eight oracle rays on the 281 set before any geometry probe, plus an analytic set model from the manifest |
| The legacy fixture hung Studio; `QAUlt188` reparents protected modules (pass 1) | self-test | no legacy fixture; no `QAUlt188`; controls are synthetic |
| Stream `Rate` written with hysteresis made effects frame-rate dependent (pass 1) | `fps` | QA-FPS-01 with five patterns, now also inside the slow window |
| A rewind could show the flash early (pass 1) | flash latch | QA-VFX-02 includes a rewind (sample 9.29 after 9.31) |
| C8's contact rows had the fists swapped (pass 1 deviation) | `contacts` | rows here name the witness by brief §7.3 side and are re-read from C3 before running (⟂C3) |

## 2. The clocks, the frames and how probes sample them

### 2.1 The τ table (oracle, recomputed)

τ is the integral of the rate map with the holds removed (brief §8.2). With smootherstep S(u) = 6u⁵ − 15u⁴ + 10u³, whose mean over [0, 1] is 0.5, each ramp contributes its length × 0.55. Recomputed independently (Python numeric integration, 40,000 steps):

| Real t | 60 Hz frame | τ | Note |
|---|---|---|---|
| 0.00–6.40 | 0–384 | = t | real speed |
| 6.60 | 396 | 6.5100 | end of ramp in |
| 8.10 / 8.40 | 486 / 504 | 6.6600 / 6.6900 | splash window |
| 8.50 | 510 | 6.7000 | end of full slow |
| 8.75 | 525 | 6.8375 | real speed again |
| 9.00–9.05 | 540–542 (3 frames) | 7.0875 | K-05 hold |
| 9.30–9.3667 | 558–561 (4 frames) | 7.3375 | K-06 hold, DamageAt |
| ≥ 9.3667 | ≥ 562 | t − 2.029167 | no catch-up |
| 18.00 | 1080 | 15.9708 | end |

Every §8.3 event in τ (the bodies show it at that τ): land1 1.43 · maceRelease 1.80 · headSnap 2.25 · diveCommit 3.40 · launch 6.20 · crash 8.1708 · land2 8.6708 · rise2 9.1708 · steps 9.9208, 10.4208, 10.9208 · inhale 11.0208 · roar 11.2708 · roarEnd 12.1708 · foeStir 13.4708 · returnCover 15.4708.

### 2.2 Three sampling grids

| Grid | Samples | Used by |
|---|---|---|
| **R60** (real) | t = (i + 10⁻⁴)/60, i = 0…1080; 240 Hz in ±0.1 s around K-05, K-06, every cut and every ramp edge | camera, framing, cuts, flashes, audio, FX checkpoints, hold freeze, stairs |
| **T60** (body clock) | τ = (j + 10⁻⁴)/60, j = 0…958, evaluated with `C.Spider/C.Target(τ)` directly | every angular and positional motion probe (QA-ANI-01…03, 16, 19), arcs (QA-ANI-14 at T240) |
| **K** (contact) | t = c + k/240 for k = −24…24 at c = 9.00 and 9.30 | QA-ANI-10, QA-VFX-08 |

The 10⁻⁴ offset lands frame i just after a boundary, so the first frame of a cut or a hold shows the new state. Outside the slow window and the holds, R60 and T60 are the same frames shifted by a constant, so running motion on T60 costs nothing at full speed and is strictly stronger inside the slow window: the largest real-frame step is the T60 step multiplied by the rate (≤ 1).

**Why T60 and not R60 for motion (QA-ANI-19).** At rate 0.1 a joint that turns 40° per τ-frame turns 4° per real frame; R60 passes it, and the moment the rate climbs back (8.50–8.75) the same authored curve becomes a 40° pop, but by then the authored motion has moved on. Brief §10 states the rule exactly: body angular speed in τ obeys QA-ANI-01 "when expressed per τ-frame". The slow window covers only 0.3275 of τ (6.51→6.8375, about 20 τ-frames), so the cost is small.

**Why real time still matters for bodies.** Three failures are invisible on T60:

1. **Motion during holds.** τ does not advance in [9.00, 9.05) and [9.30, 9.3667), so T60 never samples them. A layer driven by real time (a noise layer reading `t` or `os.clock`, a mane flutter, a cape sway, a prop track on the wrong clock) moves there. The hold-freeze probe compares the posed doubles on consecutive real frames inside each hold.
2. **Stair-stepping in slow motion.** At rate 0.1 the body advances 1/600 of a second per real frame. An evaluator that caches or snaps τ to the 60 Hz grid (323's compile step snaps key *times* to the grid, which is fine; snapping the evaluation time is not) shows nine frozen frames and one jump, over and over. The stairs probe counts runs of zero-motion real frames followed by motion inside 6.60–8.50.
3. **Real-clock leaks.** Anything that should follow τ but reads real time runs ten times too fast in the slow window: particle `TimeScale`, body-space FX tracks, prop motion (the torn rocks must hang), the grade-on-body. QA-VFX-09 and the stairs probe both catch it.

### 2.3 Cut frames (60 Hz first frames of each new shot)

S01 **18** · S02 **156** · S03 **264** · S04 **396** · S04b **504 ⟂C1** (only if C1 keeps the optional sub-shot) · S05 **525** · S06 **573** · S07 **633** · S08a **705** · S08b **783 ⟂C1** (the brief's inhale at 13.05; C1 chooses the sub-cut) · S09 **876**. End cover from 1050 (17.50), black by 1068 (17.80), restore at 1068, fade up to 1080 (18.00).

### 2.4 Precision near the origin

O324 sits at (−90000, 1600, 90000). CFrame positions are float32: at |x| = 90,000 the spacing is 0.0078 studs, the same as 323. Every position tolerance here (≥ 0.05) absorbs it; second differences at 60 Hz carry up to about 56 studs/s² of noise, so QA-ANI-14 fits parabolas on T240 rather than differentiating. Probes convert world positions to A with `ctx.arena:PointToObjectSpace(p)` before comparing with brief §4.3 points.

## 3. Test matrix

Columns: **What** (the measured quantity), **How** (probe name in `QA324`, or a manual step), **Pass**, **Scales** (target scale; "all" = 0.8, 1.0, 1.3, 1.6, 2.0 gating, plus 2.3 and 2.65 reported), **Patterns** (frame patterns; "60" = 60 Hz only, "fps" = 30, 60, 144, irregular {1/30, 1/144} and the hitch pattern of §5.13). Battle Beast's own scale is the G1-measured sB (nominal 1.5) in every row; see open question 5.

### 3.1 Contract (static, one Edit call)

| ID | What | How | Pass | Scales | Patterns |
|---|---|---|---|---|---|
| QA-CON-01 | Config profile | `require(UltimateConfig101:Clone()).ForHero("BattleBeast")` | `Duration = AuthoredDuration = 18.0`; `DamageAt = ImpactAt = 9.30`; `Name = "WORTHY ADVERSARY"`; `Timing`, `Staging` nil; `RealToAuthored(−1, 9.30, 30) = 0, 9.30, 18.0`; Range, aim, damage values equal C7's decision (⟂C7: the pre-324v entry if one exists, else the roster default) | — | — |
| QA-CON-02 | Spec contract and the τ map | require a clone of `OnDemand310.BeastData324`; compile with `C.Load("strict")` | `version = 324`, `duration = 18.0`, `contact = 7.3375`, `contactReal = 9.30`; `timeRate` and `events.holds` equal brief §8.2 element by element; `C.Tau` at each row of 2.1 within 10⁻⁴; `C.TauToReal(7.3375) = 9.30` and `C.TauToReal(7.0875) = 9.00` (the first real instant of a held τ); `events.cuts` equal 2.3 | — | — |
| QA-CON-03 | Client and badge wiring | `UltimateClient101.Source:gsub("%s",""):match("BattleBeast=(%b{})")`; require a clone of `Cutscenes324` | `{"BeastDirector324"}`; Cutscenes324 has a Battle Beast entry naming `BeastDirector324` in its own format (⟂C7, read in Phase C) | — | — |
| QA-CON-04 | Server unchanged | FNV-1a 32 and bytes of `ServerScriptService.UltimateService101.Source` | equal to the Phase C step-0 value (323 measured 19,415 B / `4ca129e9` on 2026-10-23; re-measure, since 324 kit work may have touched the place) | — | — |
| QA-CON-05 | Text audit and protected modules | Source scan of the four new modules, `BeastData324` and children, the `Q.Beast324` block; fingerprints of the protected list (section 4.6) | no `CollisionFidelity`/`RenderFidelity` writes outside the harness, no `RemoteEvent`/`RemoteFunction`, no `Animation`/`Animator`/`AnimationController`/`AnimationTrack` (also none inside either double at setup), no `rbxassetid` outside the allow-list (VFXTextures181 ids, the `CinemaCues264` bank, the 281 set textures), no mid-line `--` comment, every `BeastQA324*` feature behind `RunService:IsStudio()`, no write to the real characters (the mace detach touches only the double); protected bytes/FNV before = after; the 323 modules byte-identical | — | — |

### 3.2 Lifecycle

| ID | What | How | Pass | Scales | Patterns |
|---|---|---|---|---|---|
| QA-LIF-01 | Clean full run | `run` 0→18.0 with `LogService.MessageOut` connected and disconnected inside the call | 0 errors; 0 warnings beyond the spec's declared list | 1.0 and 2.0 | 60 |
| QA-LIF-02 | Teardown leaves nothing | `census` before setup vs after `Destroy` + 0.5 s of stepping | empty diff; Lighting (every `LIGHTP` value, `SunRays`, `Atmosphere`, `Sky`, post effects) equal to the snapshot; `OnDemand310` originals unchanged; the real caster's mace still on `MaceGrip135F` | 1.0 | 60 |
| QA-LIF-03 | Interrupts restore fully | `interrupt` at 0.10 (black hold), **1.0**, **6.5** (inside the ramp), 7.5 (full slow), **8.99**, 9.02 (inside the K-05 hold), **9.31** (inside the K-06 hold), **13.0**, 17.6 (under the cover), 17.85 (after the restore); `Destroy` twice; a fault injected at 8.0 (`C.Camera` errors) | empty diff each time; camera restored; `Cinematic101Active` false; no `CinemaAudio264` folder; no burst, sound or prop motion after `Destroy`; exactly one warning for the fault | 1.0; 9.31 also at 2.0 | 60 |
| QA-LIF-04 | Repeatability | two complete runs back to back; then a ten-run soak in five calls (five complete, five interrupted at seeded times) | identical census and identical `FX:Stats()` counts (bursts, live-particle estimate, lights) after each run | 1.0 | 60 |
| QA-LIF-05 | Foreign lease | `lease`: at 8.0 write `CameraLease324 = "qa-other"` and a sentinel camera (Custom, FOV 70, at (0, 500, 0)); step | sentinel kept; lease untouched; all our instances gone | 1.0 | 60 |
| QA-LIF-06 | Missing assets | `setup {missing = "assets"}` (no `Beast324Assets`) | stand-ins, one declared warning, black ≤ 1.00 s, LIF-01 passes | 1.0 | 60 |
| **QA-LIF-07** | **Kill switch** | `killswitch` (section 5.11): config clone with `BattleBeast324 = false`; director with that profile; optional Play session D | `ForHero("BattleBeast")` deep-equals the same call on the `UltimateConfig101_pre324v` backup clone; `BeastDirector324.new` returns an inert object that creates nothing (census empty, camera untouched) when the profile lacks Duration 18.0; Play: the T does what it did before 324 | — | — |

### 3.3 Motion

| ID | What | How | Pass | Scales | Patterns |
|---|---|---|---|---|---|
| QA-ANI-01 | Joint and root steps | `stepsTau` on T60; plus T240 in ±0.1 τ around every event, hold τ, segment boundary and snap edge, where 4 × step ≤ 30° | 0 frames over 30°/τ-frame outside declared hit snaps, both actors | all | T60 |
| QA-ANI-02 | Declared snaps | `stepsTau` | snaps ≤ 45°, at most 3 consecutive τ-frames over 30° | all | T60 |
| QA-ANI-03 | Root rotation | `stepsTau` | root ≤ 20°/τ-frame outside declared spins; a spin turns one way through its declared total ±15° | all | T60 |
| QA-ANI-04 (report) | Root acceleration | `stepsTau`, second difference in A | reported, not gated (brief §10 omits it); exempt: impulses at launch 6.20, K-05/K-06 (c−2…c+4 τ-frames), landings 1.43, 8.1708, 8.6708 | all | T60 |
| QA-ANI-05 | Plants hold | `plants` on R60 (real time is what the viewer sees; plants are outside the slow window) | far face ≤ 0.05/frame and ≤ 0.10 total (five far-face witnesses or the plant's declared witness, smallest move); covers K-01, K-02a, K-03 (every plant ≥ 3 frames), K-04, K-08, K-09…K-11, K-12; **the mace head** from 1.43 to the end (anchored after 1.80: drift 0 ± 0.01) | all | 60 |
| QA-ANI-06 | Declared skids | `plants` skid rows | each skid's travel within ±15 % of its declared distance (K-01 ≤ 0.6, K-08 ≤ 0.4, exact values ⟂C2), straight (perpendicular deviation ≤ 10 % of length), direction within 15° of the declared one | all | 60 |
| QA-ANI-07 | Feet on the ground | `feet`: rays down from 2 studs above each far-face corner when within 0.3 of a surface | ≤ 0.1 below, ≤ 0.06 above while planted; sand from the analytic plane y_A = 0 (r < 59.5) and from rays on prepared clones; **after 10.20 the crater rim mesh** (K-09…K-12 stand on or beside it; see conflict 3); the mace head may sit below the sand by its declared depth (⟂C2) | all | 60 |
| QA-ANI-08 | Hip roll in crouches | frames with a foot planted and the root more than 0.6·sB below standing | roll ≤ 20° per leg (BB_FERAL_LAND, BB_LOAD, the K-08 landing, the braced roar) | 1.0 | 60 |
| QA-ANI-09 | Owner standard | `punch` (section 5.8) and the crouch audit | crouches tuck the thigh (hip pitch ≥ 60° when the root is below 0.6·sB); both punches: anticipation ≥ 0.15 s τ of draw-back, strike 4–8 τ-frames, the witness held through the hold, recovery to a planned pose 0.2–0.4 s τ after; no airborne leg scissoring (leg down axes within 15° in the vault and the launch unless declared) | 1.0 | T60 |
| **QA-ANI-10** | **K-05, K-06 (and K-07)** | `contacts` (section 5.6) on K | K-05: each fist tip within ±0.2 of the other fist's box, arms anti-parallel within 35°; K-06: fist_R tip within ±0.2 of the foe's Torso front face, within 0.35·s of the chest point (0, 0.4, −0.5)·s; nothing deeper than tolerance + 0.05 in c ± 0.1; held witness drift ≤ 0.01 through the hold; K-07: the foe's back or side on the crater floor at X with ≤ 0.1 penetration | **all** | K |
| QA-ANI-12 | Inter-actor penetration | `overlap`: 8 corners, centre and far face of each R6 part against the other actor's six oriented part boxes, both ways | ≤ 0.2 outside contacts (exempt c−2…c+hold+2 real frames at K-05 and K-06) | all | 60 |
| QA-ANI-13 | No limb inside the set | `setGeo`: each part box inset 0.1, `GetPartsInPart` on prepared clones; analytic cylinders for the columns and stumps | 0 frames | all | 60 |
| QA-ANI-14 | Physical arcs | `ballistic` (section 5.9) on T240: least-squares parabola per axis in A | ballistic segments (vault P0→L1, launch L→K-05, knock-down K→X, recoil K→L2): lateral ≤ 0.05 studs/s², residual ≤ 0.02, vertical g = 60 ± 1 %; the powered dive Apex→K: perpendicular deviation ≤ 3 % of the path length unless C3 declares a curve, speed non-decreasing until 7.0875 | **all** | T240 |
| QA-ANI-16 | One-frame jitter | `stepsTau` | 0: steps into and out of a frame both over 4° while the skip is under half the smaller | all | T60 |
| QA-ANI-18 | Reactions at or after contact | `onset`: first τ-frame with torso step over max(3°, 2× baseline) or root speed over max(9 studs/s, 2× baseline), baseline c−10…c−4 | the foe's K-05 recoil and K-06 reaction start at τ ≥ 7.0875 / 7.3375 and within 2 τ-frames of it | all | T60 |
| **QA-ANI-19** | **Slow motion and holds** | `stepsTau` over 6.40–6.8375 τ and `holds`, `stairs` (sections 5.2–5.4) | (a) QA-ANI-01/02/03/16 pass on T60 inside the slow window; (b) inside each hold, every part of both doubles moves ≤ 0.001 studs and ≤ 0.05° between real frames; (c) inside 6.60–8.50, no run of ≥ 3 zero-motion real frames followed by a moving frame for any joint that moves in that window | all | R60, R240, T60 |

### 3.4 Camera

| ID | What | How | Pass | Scales | Patterns |
|---|---|---|---|---|---|
| QA-CAM-01 | Cuts | `camera` | shot changes on exactly the 2.3 frames, in order, nowhere else | 1.0 | 60, 144 |
| QA-CAM-02 | Aim step | `camera` on the path (shake excluded) | ≤ 6°/frame inside a shot; S05 ≤ 9° in [8.95, 9.45] | 1.0, 2.0 | 60 |
| QA-CAM-03 | Position step | `camera` | ≤ 2.5 studs/frame inside a shot | 1.0, 2.0 | 60 |
| QA-CAM-04 | Clearance | `clearance`: (a) the camera-safe volume of brief §4.2 every frame; (b) a 1.2-stud ball `GetPartsInPart` against the prepared set and box distance to every double part, lens positions ≤ 0.25 studs apart | (a) lens inside r < 58 at y < 7, or above y 40 within r < 120, or a C1-declared exception checked by (b); (b) 0.6 to the set, 0.5 to actors, 0 violations | 1.0, 2.0 | R240 |
| QA-CAM-05 | Witnesses on screen | `framing` at the key frames of section 7.2 | NDC \|x\| ≤ 0.90, \|y\| ≤ 0.70 (inside the 10 % bars with a margin; y ≥ −0.65 while a subtitle shows) at 16:9, 4:3, 21:9 and 19.5:9; the lens→witness ray not blocked by the set | all (K-05/K-06 frames) | key frames |
| **QA-CAM-06** | **Screen direction** | `direction` (section 5.10) | from 2.60 to 9.55: the lens stays on the +x side of the action axis (x_A ≥ −0.5); before 9.00, Battle Beast's world velocity projected on the camera's right vector is ≥ 0 and the foe's ≤ 0 whenever either is in frame and moving faster than 2 studs/τ-s (a dead band of \|v̂·R\| < 0.17 counts as neutral); after 9.30 the foe exits screen right (v·R > 0) | 1.0, 2.0 | 60 |
| QA-CAM-07 | Roll | `camera` | ±0.5° except C1-declared shots (⟂C1) | 1.0 | 60 |
| QA-CAM-08 | Shake off | `shake`: rendered vs path with `CameraShake = false`, with `GuiService.ReducedMotionEnabled` true, and with `ReducedFlashes` | 0 offset and 0 FOV punch in the first two; × 0.4 (±2 %, same seed) with ReducedFlashes; offsets only in [c, c + 0.4 s] of declared impacts | 1.0 | 60 |
| **QA-CAM-10** | **The splash frame** | `splash` (section 5.5) at every R60 frame of 8.10–8.40 (486–504) | at 16:9: Battle Beast's torso centre in the lower-left cell of the thirds grid of the letterboxed picture, the foe's torso in the upper-right cell (0.05 NDC tolerance into the neighbouring cells); the FX-SUN core horizontally between the two torsos, at or below the gap between the fists and inside the picture, not hidden by either body; lens pitch ≥ 25° up; other aspects reported | all | R60 |
| QA-CAM-11 (C8) | Clock ownership | `clock`: static spec check plus motion | every shot whose window meets [6.40, 8.75] has `clock = "real"`; in 6.60–8.10 the S04 lens orbits the pair's midpoint at ≥ 10°/s of azimuth (the arc never freezes with the bodies); a τ-clock shot holds its path through a hold while shake keeps running on real t | 1.0 | 60 |

### 3.5 Effects

| ID | What | How | Pass | Scales | Patterns |
|---|---|---|---|---|---|
| QA-VFX-01 | No mesh effects; allow-listed ids | `scan` of `ctx.roots()` at 20 checkpoints | no visible BasePart or MeshPart under the FX folder except C4's declared props (torn rocks, slabs, the cracked column, crater pieces, the mace); no part named after a 281 mesh effect (RoarCone, ShockRing, ImpactStar, DustWall, SandBlast, HeatShimmer, RageEyes, ShatterRing, Dust); every texture/image id in the allow-list; the only TextLabels are `Subtitle` and the Studio-only timecode | 1.0 | 60 |
| QA-VFX-02 | Flashes | `flash` | the flash frame shows only on the first two real frames at or after 9.00 and 9.30; BackgroundTransparency ≥ 0.75; colour warm (hue 20°–60°, saturation ≥ 0.25, never above (255, 232, 190) per channel); ColorCorrection Brightness ≤ 0.05; with `ReducedFlashes` or `HitFlash = false` it never shows; a rewind (9.31 then 9.29) does not show it early | 1.0 | fps |
| QA-VFX-03 | Frame-rate agreement | `fps` (= QA-FPS-01) | section 5.13 | 1.0 | fps |
| QA-VFX-04 | Budgets | `budget` (section 5.12) every R60 frame | live-particle estimate ≤ 600 under the worst-case slow-motion model; enabled lights ≤ 3, each Brightness ≤ 2; Bloom Threshold ≥ 1.25, Intensity ≤ 1; with Low or ReducedFlashes the estimate ≤ 0.5 × (±10 %) and no FX light | 1.0 | 60 |
| QA-VFX-05 | Nothing left | `census` after `Destroy` | no emitter, beam, light, prop, part or Gui of ours anywhere | 1.0 | 60 |
| QA-VFX-06 | Zebra | PIL on Play-recording frames | pixels with every channel ≥ 250 cover ≤ 0.5 % at 9.00 and 9.30 (±2 frames), the splash (8.25) and the final image (16.0) | — | Play |
| **QA-VFX-07** | **No red** | `hue` (section 5.7) over every effect colour, static and live | every ParticleEmitter, Beam and Light colour, the flash frame, the grade tint: no colour (ColorSequence keypoints and 9 interpolated points between each pair) with hue in [340°, 360°) ∪ [0°, 20°] unless saturation < 0.35; props reported, not gated; Play: red-pixel share effects-on minus effects-off ≤ 0.2 % at the hits | 1.0 | 60 + Play |
| QA-VFX-08 (C8) | Effects sit on their contact | `origins` | FX-CLASH origin within 0.3 of the K-05 contact point (the midpoint of the two fist tips) at its fire frame; FX-BOOM within 0.3 of the K-06 point; FX-CRASH within 0.5 of the foe's K-07 contact; at every scale | all | K |
| QA-VFX-09 (C8) | Particles on the body clock | `timescale` | every emitter C4 marks τ-clocked has `TimeScale` = rate(t) ± 0.01 outside holds and C7's hold value inside (one value, the same at every pattern); real-clocked emitters (C4's list, for example the sun haze) stay at 1 | 1.0 | fps |

### 3.6 Audio, timing, performance, settings

| ID | What | How | Pass | Patterns |
|---|---|---|---|---|
| QA-AUD-01 | Ids | require clones, parse `Q.Beast324` | every cue id in the `Sound135` bank; every VO attribute matches `^rbxassetid://%d+$`; every `B.<name>` is a declared bank key (nil keys are named gaps, listed) | — |
| QA-AUD-02 | Captions | 60 Hz over the director's subtitle label | a caption shows only inside [at, at + length] of a line that actually started, text equal to C5's table, never with `Subtitles = false`; if C5 places no line, no subtitle ever shows | 60 |
| QA-AUD-03 | The hush | 240 Hz over every `Bed*` Sound | Volume 0 in [9.18, 9.30) | R240 |
| QA-AUD-04 | One-shot timing | harness counts Sounds created per `Update` | each one-shot within one real frame of its real cue time, including cues inside the slow window | fps |
| QA-FPS-01 | Pattern agreement | `fps` | section 5.13 | fps |
| QA-FPS-02 | The rate map | `rate` (section 5.3) on R240 | dτ/dt = 0 inside the holds; = rate(t) ± 10⁻³ elsewhere (central difference, skipping one sample at each breakpoint); τ continuous and non-decreasing; τ = t − 2.029167 ± 10⁻⁴ from 9.3667; event-sync table: every §8.3 event's body frame, burst frame and sound frame within one real frame of each other | R240 |
| QA-FPS-03 | Statelessness | `random`: 600 random times in random order | poses and camera equal the forward pass within 10⁻⁴ | — |
| QA-PERF-01 | Budget (brief §9.8) | `run` timings | composer ≤ 0.25 ms average; director ≤ 0.6 ms average and ≤ 1.5 ms worst (top 8 frames listed with t); `new()` ≤ 60 ms; labelled "Edit proxy"; the Play summary line is binding | 60 |
| QA-ACC-01…08 | Settings | flags on the mock player | section 5.14 | 60 |
| QA-NET-01/02 | Bystander; late start | `setup {role = "bystander"}`; first `Update` at 0.6, 3.0, **6.5**, **9.2**, 12.0 | bystander creates nothing; late start enters at `C.Shot(t_first)` and `C.Tau(t_first)` with no replay of older bursts, cues or captions (> 0.25 s real late) and black only until the earlier of 1.00 s and readiness | 60 |
| QA-DMG-01 (C8) | Damage authority | static (QA-CON-01) plus the Play summary line | one damage event; the summary's `hp` time in [9.30, 9.45], never before 9.283 (participants' HUD is hidden, so the line is the evidence) | Play |
| QA-VIS-01…04 | Look | manual, section 7 | every shot's "must read" line lands at normal speed | Play recording |

## 4. The harness: `BeastUltPreview324`, `QA324`, `ActorsShim324`

### 4.1 Studio rules for Phase C QA

These bind every call in sections 4–6 (brief §1.3, the owner rules, the 323 build sheet Part A rule 4):

1. **Atomic sessions.** One `execute_luau` call = setup → commands → teardown, teardown even after a failure. Nothing is left open between calls: no session folder, no doubles, no stage, no Lighting change, no `_G` entry except a checkpoint table the same command clears.
2. **Edit only.** No Studio call while Studio is in Play; check the Studio state first. Agents never start or stop Play; the owner presses the keys.
3. **No game-wide `GetDescendants`.** Probes walk only the cut's own roots (`ctx.roots()`), the two doubles and the prepared stage clones. `ActorsShim324` replaces `CinematicActors104` inside the session because the real module runs a workspace-wide overlay scan.
4. **At most two Studio agents**, and the second never runs a harness session at the same time as the first.
5. **Script Analysis stays off** (about 15 GB on this place).
6. **Keep each call under about 20 s.** Split the cut into windows **W1** 0–4.40 (S00–S02), **W2** 4.40–9.55 (S03–S05, the clash; split again at 6.60 if a 240 Hz probe runs), **W3** 9.55–18.00. A call that reports "Target is not reachable" is split further, never retried as is (323 pass 3 FOUND 2).
7. **Plugin-only writes on clones only.** `CanQuery` and `CollisionFidelity` are written on the harness's prepared stage clones in Edit, never on `Beast324Assets` and never at runtime.
8. **Never save or publish.** The final report ends with the owner reminder.

### 4.2 Commands

```lua
return require(game.ServerStorage.BeastUltPreview324:Clone())({
	{ "setup", { targetScale = 1.0, config = "real" } },
	{ "validate" },
	{ "probe", { name = "stepsTau", t0 = 4.40, t1 = 7.5208 } }, -- tau span of W2
	{ "probe", { name = "holds" } },
	{ "probe", { name = "contacts" } },
})
```

| Command | Arguments | Returns | Source |
|---|---|---|---|
| `setup` | `targetScale` (0.8–2.65), `casterScale` (nil = as dressed), `targetHero` (nil = StarterCharacter; "Thragg" dresses the target as Thragg), `config` ("stub" or "real"), `killSwitch` (bool), `missing` ("assets" or "data"), `flags` (player attributes), `audio` (bool), `role` ("caster", "target", "bystander") | summary: `newMs`, `fallback`, measured sB and sT, the sun direction in A, warnings | 323 `setup`, changed (4.3) |
| `validate` | — | the shipped spec passes strict; four mutated specs must fail (4.3 H26) | 323 `validate`, mutations changed |
| `step` | `t`, `dt` | — | unchanged |
| `run` | `t0`, `t1`, `hz` or `pattern` | director and composer timing stats, top 8 frames, `FX:Stats()` maxima | 323 `run` minus the web step |
| `probe` | `name` + options | probe JSON | 323 dispatcher, new names (4.4) |
| `interrupt` | `at`, `twice`, `fault` | restore report | 323, leftovers pattern `324` |
| `lease` | `at` | lease report | 323, attribute `CameraLease324` |
| `checkpoints` | `pattern`, `t0`, `t1`, `key` | count; the table in `_G.QA324CP[key]` (cleared by the same call) | 323, renamed |
| `census` | — | census | 323, changed |
| `killswitch` | — | the QA-LIF-07 report | new (5.11) |
| `selftest` | `names` | each probe on its synthetic good and bad fixtures | new (section 6) |
| `export` | `times` | both doubles' part CFrames, camera and FOV at the given times, in A | 323 `tips`, widened |

### 4.3 `BeastUltPreview324`: every change from `SpiderUltPreview323`

The file is a copy. Line numbers refer to `RobloxGames/Pending323/spider323/src/SpiderUltPreview323.lua` (498 lines). Everything not listed stays byte-for-byte.

| # | 323 lines | Change | Why |
|---|---|---|---|
| H1 | 1–9 | header: 324 names, Battle Beast, this chapter | — |
| H2 | 15–16 | children `QA324`, `ActorsShim324` | renamed |
| H3 | 17–18 `MODS` | `BeastChoreography324`, `BeastStage324`, `BeastFX324`, `BeastDirector324`, `VFXTextures181`, `CinematicMath101`, `CinemaAudio264`, `CinemaCues264`, `LocoPack322`, `HitPack323`, `TacPack323`, `MovePack323`; drop `SpiderWebs316` and `SpiderClips316` | brief §9.1, §9.4 |
| H4 | 21 `BORROW` | `BeastData324`, `Beast324Assets` | no older cut to host |
| H5 | 22–23 `LIGHTP` | add `ShadowSoftness`, `GlobalShadows`; the census also fingerprints `SunRays`, `Atmosphere` and `Sky` | the sun plan changes them (brief §4.4) |
| H6 | 29–64 `teardown` | remove the web lines (34–39, 44–47); name patterns `^BeastStage324_QA`, `^BeastActors324_QA`, `^BeastFX324_QA`; Lighting children ending in `324` | no webs in this cut |
| H7 | 98 config stub | `Duration = 18.0, AuthoredDuration = 18.0, DamageAt = 9.30, ImpactAt = 9.30, Name = 'WORTHY ADVERSARY'` | brief §8.3 |
| H8 | 93–95 real config | after cloning, `if o.killSwitch then cfg:SetAttribute("BattleBeast324", false) end`, before any require | QA-LIF-07 |
| H9 | 103 | `missing == "assets"` drops `Beast324Assets`; `missing == "data"` drops `BeastData324` | QA-LIF-06 |
| H10 | 115–131 dressing | caster `QA324_Beast` with `Hero = "BattleBeast"` and the wardrobe `Apply(sp, "BattleBeast")` (the mace on `MaceGrip135F`, pose key `Weapon`), then `ScaleTo(o.casterScale)` if given; target `QA324_Target`, dressed as `o.targetHero` if given, then `ScaleTo(o.targetScale)`; the summary records measured sB and sT | caster key mapping; the Thragg case |
| H11 | 148–152 | delete the web clock (`W.manual`, `W.clock`, `S.W`) | — |
| H12 | 153–156 | `S.C = require(session.BeastChoreography324)`, `Director = require(session.BeastDirector324)`; payload `hero = "BattleBeast"`, `duration = 18.0`, `impactAt = 9.30`, `seed = 324` | — |
| H13 | 168–172 `step` | `S.dir:Update(t, dt)` only | no `W.Step` |
| H14 | 175 | `ctx.duration = 18.0`, `ctx.tauEnd = S.C.Tau(18.0)` | — |
| H15 | 176–184 `ctx.pose` | actor key map (4.5); new `ctx.poseTau(who, tau)` | QA-ANI-19 |
| H16 | 189 `ctx.train` | replaced by `ctx.arena = S.C.Arena` (the static A frame, `O324 * CFrame.Angles(0, rad(-33.69), 0)`) and `ctx.ruins = S.C.O` | no train |
| H17 | 190–200 `ctx.frame` | no `stage:Train`; calls `S.stage:Update(tau)` if C7 exposes it (prop tracks); returns `bb`, `sp` (alias, so 323 rows still parse), `tg`, `cam`, `fov`, `shot`, `arena`, `ruins`, `tau`, `rate = S.C.Rate(t)`, `hold = S.C.HoldAt(t)` | caster key mapping |
| H18 | 201–213 `ctx.run` | lands exactly on every k/6 checkpoint **and** on every entry of `MARKS = { 6.40, 6.50, 6.60, 7.50, 8.10, 8.25, 8.40, 8.50, 8.625, 8.75, 9.00, 9.025, 9.05, 9.30, 9.3333, 9.3667 }` (ramp and hold edges and midpoints), calling `cb` at both | every pattern sees the ramps and the inside of each hold |
| H19 | 216 `ctx.roots` | stage folder, actors folder, FX folder, director Gui, the director's Lighting effects, `SoundService.CinemaAudio264` | no `SpiderWebs316` |
| H20 | 221–268 `specPlants` | actors `beast` and `target`; `space` defaults to `"arena"`; slides and `C.Steps` cut out as before; adds `kind = "prop"` rows for the mace head from C2's mace plant (witness: the head's lowest face) | K-01 and the planted mace |
| H21 | 269–284 `exemptFn` | key map; snaps and spins compared in τ as before | — |
| H22 | 285–296 `accExemptFn` | marks in τ: hits 7.0875 and 7.3375 (c − 2/60 … c + 4/60); landings 1.43, 8.1708, 8.6708 (±4/60); launch 6.20 (−2/60 … +4/60); holds have zero τ length, so no catch-up mark | 324 events |
| H23 | 297–302 `supportFn` | always `"arena"` | static spaces |
| H24 | 310–324 `PROBES.camera` | cuts `18, 156, 264, 396, 525, 573, 633, 705, 876` plus C1's sub-cuts (⟂C1: 504 for S04b, 783 for S08b); `roll` exceptions from C1 (⟂C1); `aimExceptions = { S05 = 9 }` limited to [8.95, 9.45]; `lawFrom` removed (replaced by `direction`) | 2.3 |
| H25 | 338–340 | new `PROBES`: `stepsTau`, `holds`, `stairs`, `rate`, `splash`, `direction`, `clock`, `hue`, `timescale`, `origins`, `ballistic`, `budget`, `feet`, `overlap`, `setGeo`, `clearance`, `framing`, `shake`, `flash`, `scan`, `onset`, `punch`, `random` | section 5 |
| H26 | 343–367 `validate` | mutations that must fail: `contact = 7.34` (contact ≠ τ of DamageAt); `events.holds[1][2] = 2`; `timeRate[3][1] = 6.6167`; `camera.shots.S04.clock = "tau"` (rule numbers ⟂C7) | QA-CON-02, QA-CAM-11 |
| H27 | 368–416 `run` | no web step, no `maxLines`; the composer timing loop calls `C.Tau(tt)` then the actor and camera functions as before | — |
| H28 | 422–440 `interrupt` | leftovers match `324_` in workspace and `324` in Lighting; adds `twice` (Destroy twice) and `fault` (wraps `S.C.Camera` to error from `fault` on) | QA-LIF-03 |
| H29 | 441–452 `lease` | `CameraLease324` | QA-LIF-05 |
| H30 | 463 | `_G.QA324CP` | — |
| H31 | 470–479 `tips` → `export` | positions in A, every part, the camera | diagnostics, previs |
| H32 | new handlers | `killswitch` (5.11), `selftest` (section 6) | — |

`ActorsShim324` is `ActorsShim323` with its header changed. One behaviour matters: the shim treats parts it cannot reach through Motor6Ds and WeldConstraints as "loose" (pinned to the root). The mace rides a Motor6D (`MaceGrip135F`), so the shim poses it with the arm; C7's mace detach on the double must also work on the shim's edge list, or the harness double keeps the mace in his hand after 1.80. The harness reports `maceDetached = true` at τ 1.80 + 1/60 when the mace head stops following the right arm (⟂C7).

The three 323 diagnostics are ported with the same three edits each (module names, actor keys, the 1710-frame loop becoming τ-grid indices 0…958 with `C.Tau` removed): `diag_pops324` (every τ-frame over the limit, base layers vs full constraints, with the active layers and constraints on that joint), `diag_plants324` (per plant: worst sole error, reach shortfall, tuck), `diag_acc324` (root accelerations in τ). `diag_scales` is not ported as is: it pulls sources over `HttpService` from a local server (`127.0.0.1:8793`) and writes `Source` through `ScriptEditorService`; in 324 the lead installs sources by the C7 procedure and runs the per-scale loop of section 5.16 instead.

### 4.4 `QA324`: every change from `QA323`

| # | 323 function | Change |
|---|---|---|
| Q1 | header | 324 names; the K-05/K-06 sides from brief §7.3 (his fist_L meets the foe's fist_R; his fist_R to the foe's chest) |
| Q2 | `steps` | kept for R60 diagnostics; actors `beast`, `target`; support always static |
| Q3 | new `stepsTau` | `steps` on the τ grid (5.2) |
| Q4 | `camera` | `west` removed |
| Q5 | `CONTACTS` | replaced by the 324 rows (5.6); `contacts` gains the `pair` and `point` kinds |
| Q6 | `plants` | `base = F[p.space] or F.arena`; a `prop` row reads the anchored mace by name (⟂C7) |
| Q7 | `snapshot` | adds emitter `Color` keypoints, `Beam.Color`, `Light.Color`, `Frame.BackgroundColor3`, `ColorCorrectionEffect.TintColor`, `SunRaysEffect.Intensity`, `Atmosphere.Density` and the CFrames of props under the FX folder |
| Q8 | `fps` | unchanged comparator; the MARKS checkpoints arrive through `ctx.run` |
| Q9 | `census` | no `SpiderWebs316`; `CameraLease324`; `SunRays`, `Atmosphere`, `Sky` fingerprints; the real caster's `MaceGrip135F` Part0/Part1 and the mace parts' parents |
| Q10 | new | `holds`, `stairs`, `rate`, `splash`, `direction`, `clock`, `hue`, `timescale`, `origins`, `ballistic`, `budget` and the self-test fixtures |

### 4.5 Caster key mapping

Brief §9.2 and §9.3 point 7 allow the composer copy to keep its internal `spider` key while the data says `beast` (C7 decides). The harness never hard-codes either:

```lua
local function key(C, who) -- "beast" | "target" -> the composer's internal actor name
	if who == "target" then return "target" end
	return (C.ActorKey and C.ActorKey.beast) or (C.A and C.A.beast and "beast") or "spider"
end
ctx.poseTau = function(who, tau)
	local f = (who == "target") and S.C.Target or (S.C.Beast or S.C.Spider)
	local root, pose = f(tau)
	local copy = {}
	for k, v in pose do copy[k] = v end
	return root, copy
end
ctx.pose = function(who, t) return ctx.poseTau(who, S.C.Tau(t)) end
```

Spec lists read by probes (`snaps`, `spins`, `slides`, `actors[...]`) are indexed with `key(S.C, who)`, and the frame table carries `bb` plus the alias `sp`.

### 4.6 Protected fingerprints (QA-CON-04/05, QA-REG)

Phase C step 0 measures every row below with the FNV function and records the values in `06 Build log.md`; the same function runs after every slice and at the end. Expected values where the vault has them (323 log, final after pass 3, 2026-10-24): `SpiderChoreography323` 99,607 / `532361ae`, `SpiderStage323` 12,796 / `9f57b9ab`, `SpiderFX323U` 35,581 / `7470082d`, `SpiderDirector323` 22,861 / `b253fa42`, `SpiderData323` 7,626 / `4dd14882`, `SpiderUltPreview323` 20,976 / `57e0266a`, `QA323` 12,586 / `182cd4a9`, `ActorsShim323` 3,119 / `be9a9219`; `UltimateService101` 19,415 / `4ca129e9` (2026-10-23). A mismatch at step 0 becomes the logged baseline (another agent may have changed the module), never something to "fix"; a mismatch after a 324 slice is a QA-CON-05 failure.

- **Protected** (must not change): `UltimateService101`, `CinematicActors104`, `CinemaAudio264`, `CinemaPost132`, `GameClock150`, `Anim323`, `LocoPack322`, `LocomotionMotion178`, `CombatTiming324`, `HeroPower323`, every 323 module and data child, `SpiderWebs316`, every Batman file, `Wardrobe134B`, `Pack135F`.
- **Edited** (backed up first as `UltimateBackups/<Name>_pre324v`): `UltimateConfig101`, `UltimateClient101`, `Cutscenes324`, `CinemaCues264`, `AssetStreaming310`. Each backup must equal its step-0 fingerprint (QA-REG-03); each edited module may differ from it only in the intended lines (a line diff goes in the log).

```lua
local function fnv(s) local h = 2166136261 for i = 1, #s do h = bit32.bxor(h, string.byte(s, i)) h = (bit32.lshift(h, 24) + h * 403) % 4294967296 end return #s, string.format("%08x", h) end
return fnv(game.ServerScriptService.UltimateService101.Source)
```

### 4.7 The geometry oracle (before any set-geometry probe)

323's oracle failed because the city MeshParts raycast as box hulls (pass 1). The 281 set has the same trap in a worse form: `BB281_Columns_01_Stone` is one MeshPart holding several shafts, 36.0 × 23.7 × 95.8 studs, so a box hull would fill a third of the arena. The harness prepares its stage clones (`CanQuery = true`, `CollisionFidelity = PreciseConvexDecomposition`, Edit only, clones only) and casts eight rays down from y_A = 60 before trusting any query:

| Ray (A x, z) | Expected first hit y_A | From |
|---|---|---|
| (0, 0) arena centre | 0.00 ± 0.05 | `_hero.floor_y` |
| (0, 16) launch point L | 0.00 ± 0.05 | floor |
| (−5.1, 45.7) NW column axis | 23.70 ± 0.5 | `_hero.columns.NW.top_y` |
| (5.3, −47.7) SE column axis | 23.70 ± 0.5 | SE |
| (−45.1, −13.2) SW column axis | 21.70 ± 0.5 | SW |
| (5.0, 45.1) under the NW lintel | 25.5 ± 0.6 (top of the 1.8-thick lintel at centre 24.6) | brief §4.2 |
| (−29.7, 33.8) W stump | 10.0 ± 0.5 | W stump |
| (0, 30) open floor beside the free pillar spot | 0.00 ± 0.05 | floor; a hull reads about 23.7 here |

The last row is the hull detector. If any ray misses, every query-based probe (the crater part of QA-ANI-07, QA-ANI-13, QA-CAM-04b, the occlusion part of QA-CAM-05) reports **NOT RUN**, and the analytic model runs instead: the sand plane y_A = 0 inside r 59.5; each column and stump a vertical cylinder of radius 2.1 (2.6 within 1.5 of its top for the capital, unless C3 measures otherwise) from y 0 to its `top_y`; the lintel a box from (−5.1, 45.7) to (15.1, 44.5), 2.2 wide, y 23.7–25.5; the podium and tiers a solid from r 60 outward (y rising from 0 at r 60 to 21.4 at r 82). The analytic model is conservative except under cornices and rubble. It never replaces the crater, whose raised rim needs the mesh (conflict 3).

## 5. Probe specifications

Each probe returns `{pass, value, limit, worst, n, note}` (or a table of such rows) and is saved as `04 Characters and Pop Culture/SMASH Roster/Media/Battle Beast 324/09 QA reports/<date> <probe> s<scale> <window>.json`. Code below is a specification sketch in Luau, written to the 323 style; it has not run in Studio. Helpers `geo`, `sdBox`, `tip`, `soleSet`, `keep`, `r3`, `EPS` are the QA323 helpers, unchanged.

### 5.1 The independent rate oracle

The probes never read the rate map from the spec they are testing. `QA324` carries its own copy of brief §8.2:

```lua
local function S5(u) u = math.clamp(u, 0, 1) return u * u * u * (u * (6 * u - 15) + 10) end
function Q.rateOracle(t)
	if t < 6.40 then return 1
	elseif t < 6.60 then return 1 - 0.9 * S5((t - 6.40) / 0.20)
	elseif t < 8.50 then return 0.1
	elseif t < 8.75 then return 0.1 + 0.9 * S5((t - 8.50) / 0.25)
	end
	return 1
end
function Q.holdOracle(t) return (t >= 9.00 and t < 9.05) or (t >= 9.30 and t < 9.30 + 4 / 60) end
```

### 5.2 `stepsTau` (QA-ANI-01, -02, -03, -16, -19a)

The 323 `steps` loop, fed by the body clock. The harness passes an exemption function that takes τ directly (the 323 one converted real t to τ first).

```lua
function Q.stepsTau(ctx, o)
	local tctx = setmetatable({ pose = ctx.poseTau }, { __index = ctx })
	o.t0, o.t1 = o.t0 or 0, o.t1 or ctx.tauEnd
	o.exempt, o.accExempt = o.exemptTau, o.accExemptTau
	o.support = nil -- static arena: positions are world, compared in A by the caller
	return Q.steps(tctx, o) -- actor list { "beast", "target" } (Q2)
end
```

Runs: T60 over the whole τ span 0–15.9708 in three calls (τ windows 0–4.40, 4.40–7.5208, 7.5208–15.9708); T240 (`hz = 240`, limit 7.5° per sample) over ±0.1 τ around every §8.3 event τ, both hold τ values, each segment boundary and each snap edge. Output per actor: `f30, f45, f60, snap45, snapRun, root20, jitter, worst[5]`, plus `accVec`/`accSpeed` reported for QA-ANI-04.

**Why the acceleration count is taken in τ and not in real time.** A body moving at 60 studs/τ-s (Battle Beast just after the launch) through the ramp in shows an apparent real-time deceleration of v · dr/dt. The smootherstep's peak slope is 1.875, so dr/dt peaks at 0.9 × 1.875 / 0.20 = 8.4 /s and the apparent deceleration at about 506 studs/s², over the 323 limit of 400, although nothing in the authored motion changed. The slow-motion ramp is a presentation decision, so the τ count is the one reported.

### 5.3 `holds` (QA-ANI-19b) and `rate` (QA-FPS-02)

```lua
-- nothing of either body moves inside a hold (real time, posed doubles, 240 Hz)
function Q.holds(ctx, o)
	local out = {}
	for _, h in o.holds or { { 9.00, 3 }, { 9.30, 4 } } do
		local prev, move, turn = nil, 0, 0
		for i = 0, h[2] * 4 - 1 do
			local F = ctx.frame(h[1] + (i + EPS) / 240)
			local cur = {}
			for _, m in { F.bb, F.tg } do
				for _, p in m:GetDescendants() do -- the doubles only, never the game
					if p:IsA("BasePart") then cur[p] = p.CFrame end
				end
			end
			if prev then
				for p, cf in cur do
					local a = prev[p]
					if a then move, turn = math.max(move, (cf.Position - a.Position).Magnitude), math.max(turn, geo(a, cf)) end
				end
			end
			prev = cur
		end
		out[("%.4f"):format(h[1])] = { pass = move <= 0.001 and turn <= 0.05, move = r3(move), turn = r3(turn) }
	end
	return out
end

-- d tau / d t equals the oracle; tau continuous, monotone, no catch-up
function Q.rate(ctx, o)
	local C, h, bad, worst = ctx.C, 1 / 240, 0, {}
	local edges = { 6.40, 6.60, 8.50, 8.75, 9.00, 9.05, 9.30, 9.30 + 4 / 60 }
	local function nearEdge(t) for _, b in edges do if math.abs(t - b) < 1.5 * h then return true end end return false end
	local prev = C.Tau(0)
	for i = 1, 18 * 240 do
		local t = (i + EPS) / 240
		local tau = C.Tau(t)
		if tau < prev - 1e-9 or tau - prev > h + 1e-6 then bad += 1; keep(worst, { 1, r3(t), "jump" }, 8) end
		if not nearEdge(t) then
			local d = (C.Tau(t + h / 2) - C.Tau(t - h / 2)) / h
			local want = Q.holdOracle(t) and 0 or Q.rateOracle(t)
			if math.abs(d - want) > 1e-3 then bad += 1; keep(worst, { r3(math.abs(d - want)), r3(t), "rate" }, 8) end
		end
		if t > 9.30 + 4 / 60 + h and math.abs(tau - (t - 2.029167)) > 1e-4 then bad += 1; keep(worst, { 1, r3(t), "catch-up" }, 8) end
		prev = tau
	end
	return { pass = bad == 0, bad = bad, worst = worst }
end
```

The event-sync half of QA-FPS-02 is a table, not a single number: for every §8.3 event the harness lists its τ, the first real frame where the body or burst shows it (from `FX:Stats()` burst log, ⟂C7, and the posed witness), and the frame where its sound starts. Sound and picture must agree within one real frame everywhere; the picture must be within one frame of its listed real time. Because τ has no catch-up, there is no "late but shrinking" allowance as in 323.

### 5.4 `stairs` (QA-ANI-19c)

```lua
-- inside the full slow window every moving joint advances on every real frame; a stair is a still run
-- of 3 or more real frames followed by motion, and a joint fails when the pattern repeats
function Q.stairs(ctx, o)
	local out = {}
	for _, who in { "beast", "target" } do
		local prev, still, events = nil, {}, {}
		for i = math.ceil((o.t0 or 6.60) * 60), math.floor((o.t1 or 8.50) * 60) do
			local root, pose = ctx.pose(who, (i + EPS) / 60)
			pose.Root = root
			if prev then
				for k, v in pose do
					local d = geo(prev[k], v)
					if k == "Root" then d = math.max(d, (v.Position - prev[k].Position).Magnitude * 57.3) end
					if d < 1e-4 then still[k] = (still[k] or 0) + 1
					else
						if (still[k] or 0) >= 3 then events[k] = (events[k] or 0) + 1 end
						still[k] = 0
					end
				end
			end
			prev = pose
		end
		local bad = {}
		for k, n in events do if n >= 2 then bad[k] = n end end
		out[who] = { pass = next(bad) == nil, stairs = bad }
	end
	return out
end
```

At rate 0.1 the 60 Hz step of a joint moving 30°/τ-s is 0.05°, well above the 10⁻⁴ threshold, so authored motion never looks still; a joint that is truly at rest for a stretch and then starts produces one event, which is legal.

### 5.5 `splash` (QA-CAM-10)

The letterboxed picture spans NDC y ∈ [−0.8, 0.8] (10 % bars top and bottom). Its thirds lines sit at x = ±1/3 and y = ±0.2667. The probe uses the shot's own vertical FOV and a declared aspect, never the monitor (323 L06-0209).

```lua
local function ndc(cf, vfov, aspect, p)
	local q = cf:PointToObjectSpace(p)
	if q.Z >= -1e-3 then return nil end
	local th = math.tan(math.rad(vfov) / 2)
	return (q.X / -q.Z) / (th * aspect), (q.Y / -q.Z) / th
end
Q.ndc = ndc
local TX, TY, TOL = 1 / 3, 0.8 / 3, 0.05
local ASPECTS = { { "16:9", 16 / 9, true }, { "4:3", 4 / 3 }, { "21:9", 21 / 9 }, { "19.5:9", 19.5 / 9 } }
function Q.splash(ctx, o)
	local out, fails = { frames = 0, rows = {} }, 0
	for i = math.ceil((o.t0 or 8.10) * 60), math.floor((o.t1 or 8.40) * 60) do
		local t = (i + EPS) / 60
		local F = ctx.frame(t)
		local cf, fov = F.cam, F.fov
		local bb, tg = F.bb:FindFirstChild("Torso").Position, F.tg:FindFirstChild("Torso").Position
		local gap = (tip(F.bb:FindFirstChild("Left Arm")) + tip(F.tg:FindFirstChild("Right Arm"))) / 2
		local sun = ctx.sunCore and ctx.sunCore() or (cf.Position + ctx.sunDir() * 1000) -- FX-SUN core handle, else the direction
		local row = { t = r3(t), pitch = r3(math.deg(math.asin(cf.LookVector.Y))) }
		for _, a in ASPECTS do
			local bx, by = ndc(cf, fov, a[2], bb)
			local tx, ty = ndc(cf, fov, a[2], tg)
			local sx, sy = ndc(cf, fov, a[2], sun)
			local _, gy = ndc(cf, fov, a[2], gap)
			local ok = (bx and tx and sx and gy) ~= nil
				and bx <= -TX + TOL and by <= -TY + TOL -- Battle Beast lower-left cell
				and tx >= TX - TOL and ty >= TY - TOL -- the foe upper-right cell
				and sx > bx and sx < tx and sy <= gy and sy >= -0.75 -- sun between them, at or below the gap, inside the picture
			row[a[1]] = { ok = ok, bb = { bx, by }, tg = { tx, ty }, sun = { sx, sy } }
			if a[3] and not ok then fails += 1 end
		end
		row.occluded = ctx.blocked(cf.Position, sun, { F.bb, F.tg }, 0.3) -- segment vs the doubles' part boxes, 0.3 margin
		row.sunOffAxis = r3(math.deg(math.acos(math.clamp(cf.LookVector:Dot((sun - cf.Position).Unit), -1, 1))))
		if row.pitch < 25 or row.occluded then fails += 1 end
		out.frames += 1
		table.insert(out.rows, row)
	end
	out.pass = fails == 0
	return out
end
```

Binding aspect 16:9; the other three are reported, and QA-CAM-05 separately requires both torsos and the fists inside |x| ≤ 0.90 at all four. `sunOffAxis` is reported against C1's nominal 14° (brief §6 S04), not gated.

**Worked check on nominal values** (Python, the brief's locked ballistic for Battle Beast from L at τ 6.20 with v (0, 58, −18) and g 60; the foe on the Apex→K line at 40 studs/τ-s; torso centres 1.5 studs above Battle Beast's root and 3.5 studs behind the foe's fist; sun direction in A (−0.891, 0.454, −0.023); aim at the torso midpoint). At τ 6.66 the torsos are at about A (0, 21.8, 7.7) and (0, 41.0, −16.0), about 31 studs apart:

| Lens (A) | Vertical FOV | Pitch | Battle Beast (x, y) | Foe (x, y) | Sun (x, y) | Verdict at 16:9 |
|---|---|---|---|---|---|---|
| (30, 1.5, 2), the brief's nominal | 50° | 44.3° | (−0.41, −0.32) | (0.27, 0.22) | (−0.20, −0.66) | **fail**: the foe sits in the centre cell |
| (30, 1.5, 2) | 35° | 44.3° | (−0.60, −0.48) | (0.40, 0.32) | (−0.29, −0.97) | **fail**: the sun drops under the letterbox |
| (40, 1.5, 2) | 30° | 36.5° | (−0.57, −0.58) | (0.43, 0.43) | (−0.24, −0.61) | **pass** (sun 9.5° under the axis; at 21:9 the foe's x is 0.33, inside the tolerance) |

The window is narrow: from the brief's nominal lens the clash pair spans too much angle for a frame that also keeps the sun in the picture, so the lens must stand farther from the pair (lower pitch brings the sun up into the frame and narrows the pair). A(40, 1.5, 2) is at r 40 in R, inside the camera-safe volume (r < 58 at y < 7). These values seed the self-test (section 6). They are illustrative; C1 owns the lens and C2/C3 own the bodies (conflict 2).

### 5.6 `contacts` (QA-ANI-10): the airborne rows

```lua
Q.CONTACTS = {
	-- K-05: his fist_L meets the foe's fist_R, knuckles to knuckles, at K
	{ id = "K-05", t = 9.00, kind = "pair", a = { "bb", "Left Arm" }, b = { "tg", "Right Arm" }, tol = 0.2, hold = 3, minAngle = 145 },
	-- K-06: his fist_R into the foe's chest, Torso (0, 0.4, -0.5) at the foe's scale
	{ id = "K-06", t = 9.30, kind = "point", by = { "bb", "Right Arm" }, on = { "tg", "Torso" }, pt = Vector3.new(0, 0.4, -0.5), near = 0.35, tol = 0.2, hold = 4 },
}
local function down(part) return -part.CFrame.UpVector end -- shoulder toward fist on an R6 arm
local function measure(F, c)
	if c.kind == "pair" then
		local A, B = F[c.a[1]]:FindFirstChild(c.a[2]), F[c.b[1]]:FindFirstChild(c.b[2])
		local ga, gb = sdBox(tip(A), B.CFrame, B.Size / 2), sdBox(tip(B), A.CFrame, A.Size / 2)
		local ang = math.deg(math.acos(math.clamp(down(A):Dot(down(B)), -1, 1)))
		return { ga, gb }, ang, (tip(A) + tip(B)) / 2, tip(A)
	end
	local fist, torso = F[c.by[1]]:FindFirstChild(c.by[2]), F[c.on[1]]:FindFirstChild(c.on[2])
	local s, p = torso.Size.Y / 2, tip(fist)
	local g = sdBox(p, torso.CFrame, torso.Size / 2)
	local q, h = torso.CFrame:PointToObjectSpace(p), torso.Size / 2
	local cl = Vector3.new(math.clamp(q.X, -h.X, h.X), math.clamp(q.Y, -h.Y, h.Y), math.clamp(q.Z, -h.Z, h.Z))
	local onChest = (cl - c.pt * s).Magnitude <= c.near * s and cl.Z <= -h.Z + 0.05
	return { g }, onChest and 180 or 0, torso.CFrame:PointToWorldSpace(cl), p
end
function Q.contacts(ctx, o)
	local out = {}
	for _, c in o.rows or Q.CONTACTS do
		local lowest, tLow = 1e9, 0
		for k = -24, 24 do
			local t = c.t + (k + EPS) / 240
			local g = measure(ctx.frame(t), c)
			for _, x in g do if x < lowest then lowest, tLow = x, t end end
		end
		local g0, ang, point, w0 = measure(ctx.frame(c.t + EPS / 240), c)
		local drift = 0
		for k = 1, c.hold * 4 - 1 do -- 240 Hz across the hold, real time
			local _, _, _, w = measure(ctx.frame(c.t + (k + EPS) / 240), c)
			drift = math.max(drift, (w - w0).Magnitude)
		end
		local inside = true
		for _, x in g0 do inside = inside and math.abs(x) <= c.tol end
		local shapeOk = (c.kind == "pair" and ang >= c.minAngle) or (c.kind == "point" and ang == 180)
		out[c.id] = { pass = inside and shapeOk and lowest >= -c.tol - 0.05 and drift <= 0.01,
			gap = { r3(g0[1]), g0[2] and r3(g0[2]) or nil }, angle = r3(ang), lowest = r3(lowest), tLowest = r3(tLow),
			holdDrift = r3(drift), pointA = ctx.arena:PointToObjectSpace(point), px = ctx.pixels and ctx.pixels(c.t, point) }
	end
	return out
end
```

Notes for the airborne case:

- **No support to measure in.** 323 measured train-space gaps; here both bodies fly, and the gap is purely relative, so world space is correct. `pointA` reports where in A the clash happened: brief §7.3 puts K-05 at K (0, 28, 0); the probe reports the distance, gating only through QA-VFX-08 (the effect must sit on the contact, wherever the scale solve put it) and through QA-CAM-05/10 (it must still frame).
- **Hold drift is real-time** and must be about 0 (τ is stopped). Any value above 0.01 means something in the pose chain reads real time (section 2.2 point 1).
- **K-07** (the crash) is a ground row: the lowest point of the foe's Torso, Head and arms against the crater floor by a ray on the prepared crater clone at 10.20 ± 0.1, penetration ≤ 0.1, and the first contact frame within 2 frames of 10.20 (F±0.10 moves it; the probe reads the spec's crash time). K-08 and the plants K-01…K-04 and K-09…K-12 run through `plants`, `feet` and QA-ANI-06.
- **Pixels.** Each contact also reports its gap in 1080p pixels through the shot camera, gap ÷ (2 · d · tan(vfov/2)) × 1080 (323 L02-0123). A pass in studs with a visible pixel gap on the shot camera goes to visual review.
- **The scale solve must not break the arcs.** 323 corrected planted targets with shell shifts and step-ins. Here a correction applied as a ramp inside a ballistic segment adds a lateral acceleration and fails QA-ANI-14 at that scale. The probe set therefore runs `ballistic` at every scale; C3/C7 must solve at bind time as a constant offset of the segment, a change of v0, or a change of the launch point within its F±1.5 (brief §4.3).

### 5.7 `hue` (QA-VFX-07)

```lua
local function red(c)
	local h, s = c:ToHSV()
	h *= 360
	return (h >= 340 or h <= 20) and s >= 0.35, h, s
end
local function seqColours(seq)
	local list, kp = {}, seq.Keypoints
	for i = 1, #kp do
		table.insert(list, kp[i].Value)
		if kp[i + 1] then for k = 1, 9 do table.insert(list, kp[i].Value:Lerp(kp[i + 1].Value, k / 10)) end end
	end
	return list
end
function Q.hue(ctx, o)
	local out, bad = { flagged = {}, props = {} }, 0
	local function check(name, colours)
		for _, c in colours do
			local isRed, h, s = red(c)
			if isRed then
				bad += 1
				if #out.flagged < 16 then table.insert(out.flagged, { name, r3(h), r3(s), c:ToHex() }) end
				return
			end
		end
	end
	for name, preset in ctx.presets() do -- static: every colour C4 typed into BeastFX324.PRESETS
		for k, v in preset do
			if typeof(v) == "ColorSequence" then check(name .. "." .. k, seqColours(v))
			elseif typeof(v) == "Color3" then check(name .. "." .. k, { v }) end
		end
	end
	ctx.run({ 1 / 60 }, o.t0 or 0, o.t1 or 18, function()
		for _, root in ctx.roots() do
			for _, d in root:GetDescendants() do
				if d:IsA("ParticleEmitter") or d:IsA("Beam") or d:IsA("Trail") then check(d:GetFullName(), seqColours(d.Color))
				elseif d:IsA("Light") then check(d:GetFullName(), { d.Color })
				elseif d:IsA("ColorCorrectionEffect") then check(d:GetFullName(), { d.TintColor })
				elseif d:IsA("GuiObject") and d.Name:match("Flash") then check(d:GetFullName(), { d.BackgroundColor3 })
				elseif d:IsA("BasePart") and root == ctx.fxFolder() and red(d.Color) then table.insert(out.props, { d.Name, d.Color:ToHex() })
				end
			end
		end
	end)
	out.pass = bad == 0
	return out
end
```

Reference values, for calibration and the self-test: Battle Beast tawny (223, 201, 155) hue 40.6°; impact warm (255, 214, 160) 34.1°; pale tawny (255, 232, 190) 38.8°; a deep orange-red (230, 90, 40) 15.8° at saturation 0.83, **flagged**; a pale pink (255, 200, 200) 0° at saturation 0.22, passes. Two limits are honest gaps, not passes:

1. **Texture pixels.** An emitter's flipbook or texture can carry colour of its own; the probe sees only the tint. The Play-side check covers it: on effects-on and effects-off recordings of the same frames (sections 7 and 8) count pixels with hue in [340°, 20°], saturation ≥ 0.35 and value ≥ 0.30; the effects-on share minus the effects-off share must be ≤ 0.2 % of the picture at 9.00, 9.30, 10.20 and 13.30. The set's own red (the 281 `CrimsonCloth` banners, the sky) cancels out in the difference.
2. **Props are reported, not gated.** The brief rule names emitter colours. Two 281 props sit in the red band: `BB281_Debris2_01_Rock` (158, 87, 56), hue 18.2°, saturation 0.65, and the crack decal `BB281_Crater_03_Crack` (30, 20, 16), hue 17°, saturation 0.47 but value 0.12 (it reads near black). If C4 throws `Debris2` chunks around the clash, they are listed under `props` and go to visual review (conflict 6).

### 5.8 `punch` (QA-ANI-09) and `onset` (QA-ANI-18)

For each punch (K-05 left, K-06 right), on T60 for the striking shoulder: **anticipation** = the draw-back run (shoulder X decreasing, the arm going back) ending at the strike start, ≥ 0.15 τ-s; **strike** = the consecutive τ-frames ending at contact whose step is ≥ 4°, 4 to 8 frames (owner rule: snappy strikes 4–8 frames); **hold** = the witness drift of 5.6; **recovery** = the shoulder returns to within 10° of the next planned key 0.2–0.4 τ-s after the hold. The draw-back of the right arm lives mostly inside the slow window (brief §7.1, C2 §5): τ 6.51–6.84 is 0.33 τ-s, so the anticipation is long in τ and very long in real time, which is the point of the shot. `onset` is the 323 algorithm on T60 with c = 7.0875 and 7.3375.

### 5.9 `ballistic` (QA-ANI-14)

Least-squares parabola per A axis of the root, sampled on T240 over each ballistic segment, with τ centred on the segment midpoint for conditioning (Cramer's rule on the 3 × 3 normal equations). Report per segment: lateral acceleration (x_A), forward acceleration (z_A), vertical acceleration (y_A) against −gCine = −60 (± 1 %), the maximum residual, and the spacing per τ-frame (323 L06-0006).

| Segment | τ window | Kind |
|---|---|---|
| Vault P0 → L1 | 0.30 → 1.43 | ballistic |
| Launch L → K-05 | 6.20 → 7.0875 (root only; the strike constraint moves the arms, not the root) | ballistic |
| Knock-down K → X | 7.3375 + the impulse frame → 8.1708 | ballistic (the foe) |
| Recoil fall K → L2 | ⟂C2 start (brief: 9.37 real ≈ 7.3408 τ) → 8.6708 | ballistic |
| Dive Apex → K | 3.40 → 7.0875 | powered: straight within 3 % of length unless C3 declares a curve; speed non-decreasing; no lateral wobble over 0.05 studs/τ-s² beyond the declared curve |

A worked consistency check of the locked values: from L (0, 0, 16) at τ 6.20 with v (0, 58, −18) and g 60, the root reaches z = 0.03 and y = 27.85 at τ 7.0875, essentially K. Since K-05 needs his *fist*, not his root, at K, C2 must start the launch from a slightly different point or speed within the F tolerances; QA-ANI-14 checks whatever they choose stays a clean parabola, and QA-ANI-10 checks the fist arrives.

### 5.10 `direction` (QA-CAM-06) and `clock` (QA-CAM-11)

```lua
function Q.direction(ctx, o)
	local out, bad = { worst = {} }, 0
	for i = math.ceil(2.60 * 60), math.floor(9.55 * 60) - 1 do
		local t = (i + EPS) / 60
		local cf, fov = ctx.camera(t)
		local lens = ctx.arena:PointToObjectSpace(cf.Position)
		if lens.X < -0.5 then bad += 1; keep(out.worst, { r3(-lens.X), r3(t), "lens on the -x side" }, 8) end
		if not (t >= 9.00 and t < 9.30) then -- the exchange itself is exempt
			local tau = ctx.C.Tau(t)
			for _, who in { "beast", "target" } do
				local v = ctx.velocity(who, tau) -- world studs per tau-second
				local root = ctx.pose(who, t)
				local x, y = Q.ndc(cf, fov, 16 / 9, root.Position)
				if v.Magnitude > 2 and x and math.abs(x) <= 1 and math.abs(y) <= 0.8 then
					local s = v.Unit:Dot(cf.RightVector)
					local wantRight = who == "beast" or t >= 9.30 -- the foe reads right to left until the blow, then exits right
					if (wantRight and s < -0.17) or (not wantRight and s > 0.17) then
						bad += 1; keep(out.worst, { r3(math.abs(s)), r3(t), who }, 8)
					end
				end
			end
		end
	end
	out.pass = bad == 0
	return out
end
```

Why velocity and not screen motion: in S04 the bodies barely move in real time while the lens orbits, so screen motion is the camera's, not the actors'. Projecting each actor's own world velocity onto the lens's right vector measures which way the *travel* reads. The ±0.17 band (10° either side of the lens axis) is neutral: S03 opens behind Battle Beast's shoulder, where his run goes into the frame. Screen motion is still reported (the torso's NDC x over each shot) for the reviewer, and the cut rule of the vault checklist CAMERA-04 (the left-right order of the two actors does not flip at a cut) is evaluated at 156, 264, 396 and 525 when both are in frame.

`clock` is static plus one dynamic check: every shot with t0 < 8.75 and t1 > 6.40 must carry `clock = "real"` (at least S03's tail, S04, S04b if kept; brief §6 says the S03 camera "keeps moving at real speed" after 6.40); in 6.60–8.10 the S04 lens's azimuth about the midpoint of the two torsos advances at ≥ 10°/s averaged over 0.5 s windows (brief: about 40° over the arc), so the camera never freezes with the bodies.

### 5.11 `killswitch` (QA-LIF-07)

```lua
function handlers.killswitch()
	local SC = RS.SpiderCombat
	local backup = SS.UltimateBackups:FindFirstChild("UltimateConfig101_pre324v")
	assert(backup, "no _pre324v backup")
	local cfg = SC.UltimateConfig101:Clone()
	cfg:SetAttribute("BattleBeast324", false)
	local now, before = require(cfg).ForHero("BattleBeast"), require(backup:Clone()).ForHero("BattleBeast")
	local same, diffs = QA.deepEqual(now, before, { RealToAuthored = { -1, 9.30, 30 } }) -- functions compared by their outputs
	setup({ config = "real", killSwitch = true })
	for t = 0, 1, 1 / 60 do step(t, 1 / 60) end
	local inert = S.dir.inert == true or (#ctx.roots() == 0)
	local cam = workspace.CurrentCamera
	return { sameProfile = same, diffs = diffs, inert = inert, cameraType = cam.CameraType.Name, pass = same and inert }
end
```

Two requirements on C7 follow from this test (⟂C7): the `-- 324v` block must read the switch as `script:GetAttribute("BattleBeast324")`, so that the attribute on a clone toggles it; and `BeastDirector324.new` must return an inert no-op when the profile it reads lacks `Duration = 18.0`, because the client mapping `V132N.BattleBeast = {"BeastDirector324"}` stays in place when the switch is off. In Play, session D (section 8) is the confirming step.

### 5.12 `budget` (QA-VFX-04) and `timescale` (QA-VFX-09)

The slow window changes the particle arithmetic. A particle born under `TimeScale` r lives `Lifetime / r` real seconds. If the engine also slows emission, live particles stay at Rate × Lifetime; if it does not, they grow ten times at r = 0.1. The vault does not settle which (323 C4 open question 8; 323 reconciliation R-52: "FX multiplies `Rate` by TimeScale" if the engine does not; the vault's own budget formula "assumes TimeScale 1", `03 VFX/Production Guides/VFX deep dive.md`). The probe therefore gates on the worst case and reports both:

- `liveWorst(t)` = Σ over enabled emitters of `Rate · Lifetime.Max / max(TimeScale, 0.05)` + Σ over bursts fired at t_b of `n_b` while `t − t_b ≤ Lifetime.Max / TimeScale` (burst log from `FX:Stats()`, ⟂C7);
- `liveScaled(t)` = the same with `Rate · TimeScale` in the first term.

Pass: max `liveWorst` ≤ 600 (default), lights ≤ 3 with Brightness ≤ 2, Bloom Threshold ≥ 1.25 and Intensity ≤ 1, all checked on every R60 frame; with `EffectsQuality = "Low"` or `ReducedFlashes`, both estimates ≤ 0.5 × the default run (±10 %) and no FX light. If one owner Play capture (open question 1) shows the engine scales emission, the gate moves to `liveScaled` with a logged decision.

`timescale` reads, every R60 frame, the `TimeScale` of each emitter carrying attribute `Clock324 = "tau"` (C4 marks body-clock emitters; ⟂C4/C7) and compares it with `Q.rateOracle(t)` (± 0.01) outside holds and with C7's single hold value inside (323 used 0.05; whatever 324 chooses must be one constant, identical at every frame pattern). Emitters with `Clock324 = "real"` (haze, sun shimmer, C4's list) must stay at 1. A body-clock emitter at TimeScale 1 in the slow window is the classic leak: dust that blows at full speed past frozen fighters.

### 5.13 `fps` (QA-FPS-01, QA-VFX-03)

Fresh setup per pattern, per window: `30 = {1/30}`, `60 = {1/60}`, `144 = {1/144}`, `irregular = {1/30, 1/144}` alternating, `hitch` = 60 Hz with one 0.25 s step from 9.20 to 9.45 (it skips the whole K-06 hold), and `hitchSlow` = 60 Hz with one 0.25 s step from 7.00 to 7.25 (inside the full slow window). Checkpoints: every k/6 s plus the MARKS of H18, all common to every pattern because `ctx.run` lands on them. At each checkpoint the snapshot (Q7) of the cut's light, emitter, beam, Gui, grade, depth of field, bed volumes, prop CFrames and the rendered camera is compared with the 60 Hz run.

Pass: camera within 0.001 studs and FOV equal; numbers within 10 % (floor 0.02); text equal; the same one-shots fired. The hitch patterns may skip cues and bursts more than 0.25 s late (listed, not failed) and skip the 9.30 flash (the latch shows a flash only on the first two frames at or after its hit; a frame at 9.45 is outside, by design); after `hitch` the camera shows S05 with no replay and the damage frame's FX-BOOM fires once, late, or is listed as skipped by C7's late rule (⟂C7). Known and declared: the opening fade value at the first checkpoint after readiness (323 pass 1, 1.1667), because readiness depends on an asynchronous preload.

### 5.14 Settings (QA-ACC)

Player attributes from the lobby Settings page, set on the mock in Edit:

| ID | Setting | Pass |
|---|---|---|
| QA-ACC-01 | `ReducedFlashes = true` | no flash frame (the vignette pulses at 9.00 and 9.30 instead); shake × 0.4; particle estimates ≈ 0.5 × (± 10 %); no FX light (brief §9.8) |
| QA-ACC-02 | `HitFlash = false` | flash replaced by the vignette pulse; shake unchanged |
| QA-ACC-03 | `CameraShake = false` | zero shake and zero FOV punch (QA-CAM-08); the S04 arc and any authored drift stay, because they are path |
| QA-ACC-04 | `GuiService.ReducedMotionEnabled` (Play only; Edit stubs it through the flag table) | as ACC-03 |
| QA-ACC-05 | `Subtitles = false` | no subtitle ever; a voice line, if C5 places one, still plays |
| QA-ACC-06 | `EffectsQuality = "Low"`, and in Play Graphics Quality ≤ 3 | halved emissions, no FX light |
| QA-ACC-07 | viewport shape | QA-CAM-05 and QA-CAM-10 rows at 16:9, 4:3, 21:9, 19.5:9 |
| QA-ACC-08 | game volume muted | no error; captions keep their timing |

### 5.15 `census` additions

Beyond the 323 census (workspace, camera and Lighting child counts, the Lighting properties, post-effect `Enabled` states, lease and `Cinematic101Active`), the 324 census records: `SunRays` Intensity and Spread, the `Atmosphere` properties, the `Sky` instance's six face ids and `CelestialBodiesShown` (the cut swaps in the 281 sky), and on the real caster `MaceGrip135F.Part0`, `.Part1`, the mace parts' `Parent` and `Transparency`. The diff must be empty after every session and every interrupt.

### 5.16 The per-scale matrix (step 20 of the build)

For each target scale in 0.8, 1.0, 1.3, 1.6, 2.0 (gating) and 2.3, 2.65 (reported), three atomic calls:

1. **Clash call (W2):** `setup {targetScale = s, config = "real"}`, `validate`, `stepsTau` τ 4.40–7.5208, `holds`, `stairs`, `contacts`, `ballistic` (launch, dive, knock-down, recoil), `origins`, `splash`.
2. **Bookends call (W1 + W3):** `stepsTau` τ 0–4.40 and 7.5208–15.9708, `plants`, `feet`, `onset`, `overlap`.
3. **Camera call:** `camera`, `direction`, `framing` at the key frames, `clearance` 240 Hz in W2 only (W1 and W3 at 1.0 only).

Then once at 1.0: costume extremes (a caped target, bulky armour, a held weapon; Thragg himself with `targetHero = "Thragg"`): `overlap`, `contacts`, `splash`, reporting prop overlaps and never hiding props. The results table in the build log copies the 323 pass-3 layout: per scale, Battle Beast pops (snap > 45), foe pops, plants passed / total, K-05 and K-06 lowest gaps, stairs, hold drift, splash pass.

## 6. Known-good and known-bad controls

There is no legacy Battle Beast cut to replay as a bad fixture (281 never shipped, and 323 showed that hosting an older cut in a session can hang Studio). Every probe instead runs on a synthetic fixture through `{ "selftest", { names = {...} } }`: a fake `ctx` whose `poseTau`, `pose`, `camera` and `frame` return analytic CFrames and fake parts (tables with `CFrame`, `Size`, `Name` and a `FindFirstChild` method). Where a probe needs real Instances (emitters, colour sequences, Lighting effects), the fixture creates them inside the session folder and destroys them in the same call. The selftest runs once per Phase C slice, before that slice's green results are trusted.

| Probe | Known-bad control: must report FAIL with | Known-good control: must report PASS with |
|---|---|---|
| `stepsTau` | a Right Shoulder rotor of 40°/τ-frame over τ 6.55–6.65 (inside the slow window): `f30 = 6`; the same fixture through R60 `steps` over real 6.85–7.85 reports `f30 = 0`, which is the blindness QA-ANI-19 exists to remove | a 20°/τ-frame rotor: `f30 = 0`, `jitter = 0`; with one 40° out-and-back pop: `f30 = 2`, `jitter = 1` |
| `holds` | a noise layer driven by real t (2° amplitude, 3 Hz): about 0.16° per 240 Hz sample inside the hold, over 0.05° | the shipped spec: move 0, turn 0 |
| `stairs` | τ evaluated as floor(τ·60)/60: every moving joint shows nine still frames and a jump, about 11 events per joint over 6.60–8.50 (0.19 τ-s = 11.4 τ-frames) | continuous τ: no events |
| `rate` | linear ramps instead of smootherstep (rate 0.775 instead of 0.907 a quarter of the way in, error 0.13); separately, a 323-style 0.6 s catch-up after each hold | the shipped `C.Tau`: 0 bad samples |
| `splash` | fixed torsos A (0, 21.83, 7.72) and (0, 41.02, −15.97), lens (30, 1.5, 2), FOV 50: foe at (0.27, 0.22), outside the upper-right cell; the sun core moved behind Battle Beast's torso: `occluded = true` | same torsos, lens (40, 1.5, 2) aimed at their midpoint, FOV 30: Battle Beast (−0.57, −0.58), foe (0.43, 0.43), sun (−0.24, −0.61), pitch 36.5° |
| `direction` | a camera at A (−30, 5, 0) looking +x during S02: lens on the −x side and the foe reads left to right | the shipped camera |
| `clock` | `S04.clock = "tau"`: the validator rejects it, and the arc's azimuth rate falls to about 1°/s in the slow window | the shipped camera: ≥ 10°/s |
| `hue` | an emitter keypoint (200, 30, 30), hue 0°, saturation 0.85; another (230, 90, 40), hue 15.8°, saturation 0.83 | (255, 214, 160), hue 34.1°; (255, 200, 200), saturation 0.22 |
| `contacts` (pair) | fist tip against the side of the other forearm (angle 90°); fists 0.4 apart | two arm boxes tip to tip, 0.05 apart, anti-parallel |
| `contacts` (point) | fist on the belly (Torso local y −0.8·s); fist on the back face | fist at the front-face chest point |
| `ballistic` | parabola + 0.5 studs/τ-s² sideways; a 0.3-stud correction ramp over 0.2 τ-s mid-flight (a scale fix applied the wrong way): lateral acceleration in the tens of studs/τ-s², far over 0.05 | exact parabola, g 60: lateral 0, residual < 10⁻⁶ |
| `budget` | an emitter with Rate 40, Lifetime 2 at TimeScale 0.1: `liveWorst` 800 > 600 (`liveScaled` 80) | Rate 4: 80 |
| `timescale` | a body-clock emitter left at TimeScale 1 at real 7.5 | the shipped FX: rate ± 0.01 |
| `killswitch` | a config clone whose block ignores the attribute: `sameProfile = false` | the delivered block: `sameProfile = true`, `inert = true` |
| `census` | a Folder left in workspace: `workspace` +1; the real caster's mace reparented: `mace` differs | setup and teardown without a run: empty diff |
| `plants` / `feet` | a foot creeping 0.03/frame for 10 frames: drift 0.30; a sole 0.2 below the sand; a sole at y_A = 0 inside the crater rim footprint after 10.20 (rim up to 1.18 high) | a 10°/frame pivot about one corner: step 0 |
| `overlap` / `setGeo` / `clearance` | boxes overlapping 0.3; a part at A (−5.1, 10, 45.7) inside the NW column; a lens path through that column at height 10 | open floor; a lens at A (0, 60, z) moving 1 stud/frame |
| `framing` | a witness at x 0.70 at 16:9 fails at 4:3 (0.93) | the same witness at 16:9 |
| `fps` | an emitter Rate written with a 0.25 hysteresis (323 pass-1 defect): mismatches at 30 vs 144 Hz | the shipped FX: only the declared readiness fade |
| `flash` | a rewind from 9.31 to 9.29 that shows the flash early | the shipped latch |
| `onset` | a reaction 3 τ-frames before 7.3375 | the shipped target |
| CON | a reversed V132N line; one changed byte in a copy of the server source; an `Animation` inside a double; an invented `rbxassetid://1`; a mid-line comment | the delivered build |

## 7. Manual visual review (QA-VIS)

### 7.1 Passes and viewing conditions

1. **Effects-off animatic at normal speed** from the shot cameras (QA-VIS-01). The Studio-only attribute `BeastQA324FX = false` on `RS.SpiderCombat` turns off particles, beams, the flash, vignette pulses, shake, depth of field and the grade; bodies, camera, props, letterbox and subtitles stay (⟂C7). Watch once muted, once with sound.
2. **Diagnostic side camera** (Edit export or recording with a diagnostic flag, ⟂C7): fixed on +x, 14 studs from the contact, 40° FOV, at contact height (y_A 28 for K-05 and K-06, 1.5 for the plants), over every contact and plant. It exposes the gaps and slides a dramatic lens hides.
3. **Final**, effects and sound on.
4. **Narrow viewport**: 4:3, sound off.
5. **Interruption** recordings (session C).
6. **Slow-motion pass**: S04 watched three ways: at normal speed (does it read as deliberate suspension, with the mane, fists, rocks and sand all visibly still moving, rather than a stall?); as a τ-paced filmstrip (frames at equal τ steps of 1/60, so the authored motion can be judged as if it were full speed); and the release 8.50–8.75 frame by frame (does time snap back cleanly into S05, or lurch?). The vault rule that slow playback is diagnostic only (rules E-130) applies to the reviewer's own scrubbing; the authored slow motion is judged at normal speed like everything else.

Aids, not verdicts: the strips once flipped horizontally (screen direction becomes obvious); an actors-hidden pass (effects without a source show up); a greyscale pass (value hierarchy; the clash must still be the brightest thing in S05).

Every capture carries a slate, in the file name or a sidecar line: spec fingerprint, build step, frame rate, graphics level, target hero and scale, Battle Beast's sB, shot, frame, t, τ, rate, FOV, aspect, effects on or off. Example: `S04 f495 t8.250 tau6.675 r0.10 fov30 16x9 tgThragg s1.0 sB1.50 fx-on.png`. The Studio-only timecode (bottom bar, gated by `BeastQA324`) prints `t`, `τ`, rate, shot and frame so every recorded frame names itself.

### 7.2 Per-shot sign-off

One row per shot; the reviewer signs each with mode (Play recording, Edit export, stills), date and verdict. Frames are 60 Hz frame numbers (t × 60). Receipts are C6's (M1–M6, brief §3.6); the reviewer opens the media C6 lists, and states the review mode. M1, the comic splash, exists only as the lead's description, so S04 is compared with C6's written composition breakdown, without an overlay.

| Shot | Must read (brief §3.2, §6) | Key frames | QA-CAM-05 witnesses | Compare with |
|---|---|---|---|---|
| S00 | Black, letterbox, the sting: something is coming | 9 | — | — |
| S01 | His animal power and his motive; the wall, the floor, the sun on his left | 33 (vault crest silhouette), 86 (land1), 108 (mace release), 135 (head snap) | his Head, Torso; mace head (pt) | M5, M2 |
| S02 | The rival's authority: still, high, in the sun, choosing the moment | 168 (apex hold), 192 (tip-over), 204 (dive commit), 258 (passes the lens) | foe Head, Torso, lead fist | M3 `ZmXJnIGPNh8-s4-overview-sheet.jpg`; M2 frames |
| S03 | The collision course: both bodies, one line, one point in the sky | 270, 351 (load), 372 (launch, rocks tear), 390 (the ramp begins) | his Torso, foe Torso, K (pt) | M1, M6 |
| S04 | The splash: suspension, worm's-eye, the sun between them, debris hanging | 420 (arc under way), 486, 495, 504 (splash), 516 (release) | both Torsos, both lead fists, FX-SUN core (pt) | M1 (C6 breakdown), M6 |
| S04b ⟂C1 | The two fists closing (if kept; see conflict 1) | 504–524 every 4 | both fists | M6 |
| S05 | The boom and the bam; the second blow decides it | 539, 540 (K-05), 543, 558 (K-06), 562, 570 | contact witnesses, both Heads | M2, M4 |
| S06 | The scale of the boom; he wins | 585 (dome), 600 (column splits), 612 (crash), 627 | foe Torso, X (pt) | M4 |
| S07 | Consequence on him; weight | 642 (land2), 660, 690 (rise) | his Torso, palm_R, soles | C6 |
| S08a | He walks to the rim; respect | 717, 747, 777 (steps), 783 | his soles and Head; foe Torso in the crater | C6 |
| S08b | The roar, his signature | 783, 798 (roar), 830, 864 (settle) | his Head, both fists; nothing over his face | C6 |
| S09 | The held result: worthy | 930 (foe stir), 960 (final image), 1049 | his Head and Torso, foe in the crater, the sun | C6 |

A shot fails when its must-read line does not land at normal speed, whatever its numbers say. QA-VIS-04 is the lead's sign-off on the owner's Play recording of the whole cut.

### 7.3 Captures

- **Contacts (QA-VIS-02):** K-05 and K-06 at frames c − 1, c, the first frame after the hold (543, 562) and c + 6, from the shot camera and the side camera, each with a landmark checklist: both lead fists, the striking fist, the foe's chest, both heads, the sun. K-01 (84–90, the mace head entering the sand and the feet), K-07 (610–614), K-08 (640–646), the three rim steps.
- **The slow-motion strip (QA-VIS-03):** every 6 real frames from 384 to 525, plus the τ-paced strip of 7.1. The hanging rocks and sand must be in the same places in consecutive τ-equal frames (they follow τ), and must not jump at 8.50.
- **Filmstrips:** 10 fps over W1, W2 and W3.
- **Costume worst cases:** a caped target in `TG_DIVE` and `TG_DOWN`, bulky armour at K-05 and K-06, a held weapon in the dive; Battle Beast's mane in `BB_ROAR` (nothing of the roar effect over his face) and the mace standing in S03 and S09.
- **Reference comparisons:** side by side at the same aspect; a 50 % overlay only where a frame receipt exists (M2, M3, M4 frames).
- **Red check frames:** effects-on and effects-off recordings of the same run at 540, 558, 612 and 798 (QA-VFX-07, Play part).

Production routes, in order: (1) the owner's Play recording (Win+Alt+R), frames extracted with the ffmpeg bundled in `imageio-ffmpeg` (`python -I -c "import imageio_ffmpeg; print(imageio_ffmpeg.get_ffmpeg_exe())"`, then `-vf fps=10` or `-vf select` for exact frames), sheets, zebra and red counts with PIL; (2) Edit `export` of transforms rendered offline as previs, labelled previs; (3) Edit viewport capture after `step(t)`, only if the viewport renders.

**Recording cut audit (QA-CAM-01 in Play):** mean absolute difference between consecutive 160 × 90 frames; peaks above six times the running median are cuts; each must sit within one recorded frame of its 2.3 time.

### 7.4 Defect log

Every finding is one row in `06 Build log.md`; reviewers never move a locked item (brief §4.1, §4.3 L points, §8.2, §8.3 L events) to make a frame look better.

| # | First visible frame | Shot | Observation | Must-read line threatened | Layer (body, contact, camera, VFX, light, audio, stage, clock) | Hypothesis | One-variable retest, same camera | Evidence mode | Status |
|---|---|---|---|---|---|---|---|---|---|

Status: open, fixed-unverified, verified (re-run report path) or accepted-limitation (with the lead's reason). The "clock" layer is new for this cut: a defect that appears only in the slow window or the holds is first tested by re-running the same frames at rate 1 (a spec copy with `timeRate = {{0, 1}}`) to see whether the body or the clock is at fault.

## 8. The owner's Play checklist

Play is where Edit's plugin rights stop hiding runtime-only failures. **No agent starts or stops Play, and no agent calls Studio while it runs.** The owner presses the keys and says "done"; only then does the lead read anything.

**Before Play (lead, in Edit):** confirm the harness suite and selftests are green or logged; set the attribute `BeastQA324 = true` on `ReplicatedStorage.SpiderCombat`. In Studio only, it prints one summary line per scene and shows a timecode in the bottom bar:

`[BeastQA324] id=… role=caster target=Thragg sT=1.00 sB=1.50 first=0.000 ready=0.300 assets=full end=18.000 lease=ours fps=59.8/57.1 dtmax=21ms upd=0.31/0.92ms lights=2 liveMax=410 flash=9.000,9.300 hp=9.316 err=0`

**Owner, before Play:**
1. In Task Manager, check that at least **8 GB** of memory is free. Close the Roblox Player and any other Studio window.
2. Start each run's recording with **Win+Alt+R**, and stop it when control returns.

### Session A — the cold run, Thragg, a scaled target (about 10 minutes)

1. Press **Play** (F5). Pick **Battle Beast** and join the round.
2. **Cold run on a bot:** stand 10–30 studs from a bot (or press F8 → SPAWN COMBAT AI), aim at it and press **T**. Touch nothing until control returns.
3. **A Thragg target, if available:** if a bot spawns as Thragg, or the spawn menu lets you choose Thragg, press T on him. If not, skip this step (the lead marks it "not run"); a second client playing Thragg is optional session E.
4. **A scaled target:** press T on a bot that is clearly bigger or smaller than normal (for example Hulk, Godzilla, a Brute, or a giant ability). Say which hero it was.
5. Press **Stop** (Shift+F5) and say "done".

### Session B — settings (about 8 minutes)

The lead first sets `BeastQA324FX = false` (effects off) for run B3 only, and clears it after.

1. In the lobby, open **Settings**: VISUALS → EFFECT DETAIL **Low**, REDUCED FLASHES **on**. Play, pick Battle Beast, press T on a bot (run B1). Stop.
2. Settings: REDUCED FLASHES **off**, CAMERA SHAKE **off** (EFFECT DETAIL back to normal). Play, T on a bot (run B2). Stop.
3. The lead sets `BeastQA324FX = false`. Settings back to normal. Play, T on a bot (run B3, effects off). Stop and say "done". Switch any setting you changed back on a later lobby visit.

### Session C — interrupts (about 8 minutes)

1. Play, pick Battle Beast. Press T; at about **7–8 s** (the slow motion, both fighters hanging in the air) press **Esc**, wait 2 s, press Esc again. The scene keeps playing; no camera jump.
2. **Second T:** during a scene, press T again at about 9 s. Nothing changes.
3. **Reset in the slow motion:** press T; at about **8 s** press Esc → Reset Character → Reset. The scene ends. After respawn: the normal camera, HUD and arena lighting are back; no letterbox, orange sky, sun rays, slowed dust or floating rocks are left.
4. **Reset during the roar:** press T; at about **13 s** reset the same way. Same checks.
5. **After respawn:** press T once more (the third cycle), let it finish.
6. Stop and say "done".

### Optional sessions

- **D — kill switch** (lead in Edit first): the lead sets `BattleBeast324 = false` on `ReplicatedStorage.SpiderCombat.UltimateConfig101`. The owner presses Play, picks Battle Beast, presses T on a bot, watches, presses Stop. Battle Beast's T must do what it did before this update (no cutscene). The lead then removes the attribute and re-checks the config fingerprint.
- **E — two clients**, only with at least 12 GB free: Test → Clients and Servers → 2 players; client 2 picks Thragg; client 1 (Battle Beast) presses T on client 2. Both see the scene on their own screens, damage lands once.

### What to look for

| Real time | What should happen | What is a failure |
|---|---|---|
| 0.00–0.30 | Black with bars, a sting | a flash of the arena or the HUD; black longer than 1 s |
| 0.30–1.43 | Battle Beast clears the wall in silhouette and drops in | a jerk at the top of the arc; feet scissoring |
| 1.43–2.25 | Three-point landing on both feet and the mace head; sand bursts; he rises, leaves the mace standing, looks up | feet or the mace sliding; the mace following his hand after he lets go |
| 2.60–4.40 | The foe high in the sun, still for a beat, then the dive, moving right to left | twitches during the still beat; travelling left to right |
| 4.40–6.40 | Wide: he sprints under the arch, crouches, launches; rocks tear out | feet sliding during the sprint; a pop at the launch |
| 6.40–8.75 | Time slows: the camera keeps moving around them; rocks and sand hang; both cock their punches; around 8.1–8.4 the comic picture: him lower left, the foe upper right, the sun between them below their fists | stutter (the bodies freezing and jumping), dust blowing at normal speed past frozen fighters, a lurch when time snaps back |
| 9.00 | Fists meet: a warm flash and ring, a short freeze | a white flash; fists missing or passing through each other |
| 9.30 | The second fist into the chest: the bigger boom (the server applies the damage at this moment; the HUD is hidden, so the lead reads the time from the summary line) | the second fist missing the chest; any red or blood-like colour |
| 9.55–10.55 | The boom dome rolls over the arena, a column cracks, the foe hits the floor and the crater bursts | anything that covers the whole screen |
| 10.70–11.75 | His heavy landing, dust past the lens, he rises | sliding; legs splitting instead of tucking |
| 11.75–14.60 | Three steps to the rim, a look down, the roar pushing sand outward | feet sinking into the crater rim; the effect covering his face |
| 14.60–18.00 | The held final image, then black and control back | a hitch when control returns; leftover bars, sky or sun rays |

If a bigger or smaller target was used, the punches must still meet; note any pop with its time. In session B check: one warm flash at each hit in B2, none in B1 (a vignette pulse instead); no shake at all in B2.

### After each session (lead)

1. Only once Play has stopped and Studio is back in Edit, read the Output (`[BeastQA324]` lines and any errors from the 324 modules).
2. Move the recordings from `%USERPROFILE%\Videos\Captures` to `04 Characters and Pop Culture/SMASH Roster/Media/Battle Beast 324/08 Play/`.
3. Make the sheets, the cut audit, the zebra and red counts; fill the sign-off (7.2) and the defect log.
4. Mark every step passed, failed or not run.
5. **Clear `BeastQA324` and `BeastQA324FX` before the owner saves.**

**Full revert:** restore the five `UltimateBackups/*_pre324v` scripts; the new modules and assets are inert once reverted. **Kill switch:** `BattleBeast324 = false` on `UltimateConfig101`.

## 9. Evidence pack and build log

```
04 Characters and Pop Culture/SMASH Roster/Media/Battle Beast 324/
  00 G1 look-dev/          set at O324, sun measurement (GetSunDirection in A), sB, oracle rays
  01 Shots effects-off/    key frames per shot (7.2), slate in the name
  02 Shots final/          the same frames, effects on
  03 Contacts/             K-01…K-12; K-05/K-06 at c-1, c, after-hold, c+6; shot and side cameras
  04 Slow motion/          the 6-frame strip 384-525, the tau-paced strip, the release frames, the S04 overhead arc plot
  05 Scales/               K-05/K-06 and the splash at 0.8, 1.0, 1.3, 1.6, 2.0 (and 2.3, 2.65), plus Thragg
  06 Filmstrips/           10 fps W1, W2, W3
  07 Aspect and reference/ 16:9, 4:3, 21:9, 19.5:9 at the key moments; side-by-side and overlays with receipt ids
  08 Play/                 recordings, extracted sheets, cut audit, zebra and red counts, QA summary lines
  09 QA reports/           harness JSON, selftest JSON, census diffs, fingerprints
```

`04 Characters and Pop Culture/SMASH Roster/Battle Beast Ultimate 324/06 Build log.md` holds dated sections with: the slice table (when, slice, item, measured or before → after, reason or rule, evidence path, by); the gate table (G1, each slice's harness run: probe, fixture, scale, pass, failed ids, report path); the defect log (7.4); the measured constants (sun direction, ClockTime and GeographicLatitude chosen, sB, the oracle ray hits, the crater rim height); the per-scale table (5.16); the fingerprints of every 324 module and every protected module at each run; and the Play sessions (date, steps run, summary lines, recordings). A deviation from a chapter or the build sheet is logged with date, step, id, before, after and reason (brief §12).

## 10. Final report template and honesty rules

```
FIXED — <defect>: <what changed> (evidence: <path>, <label>)
IMPROVED — <quality change>, before → after under matched conditions
TESTED — Edit-verified: <probe ids passed> / failed: <ids> / not run: <ids>
         at scales: <list>; frame patterns: <list>
         Play-verified (<date>, owner sessions <A/B/C/D/E>): <steps> / not run: <steps>
         Visually reviewed (<mode>): <shots signed off> / not reviewed: <shots>
FOUND — <issue outside scope or unresolved>, severity (blocks play / corrupts state / degrades feedback / noise), mitigation
NEXT — <smallest next step>
Press Ctrl+S, then Publish.
```

Rules for whoever writes it:

1. Label every claim with its evidence (section 1); a probe pass is never "looks right", a still is never "smooth", and a slow-motion pass at the harness is never "the slow motion reads well".
2. List failed and not-run checks beside the passes; a subagent's pass is reported-but-unreviewed until its report file has been opened.
3. No "perfect", "AAA", "zero bugs" or "fully optimized" (checklist PROCESS-06).
4. State the completion level: authored, Edit-verified, visually reviewed (recording or stills), integrated (Play).
5. Known limitations stay visible with severity and mitigation ([release acceptance](../../../../10%20Optimization%20and%20QA/Development%20Studies/Quality%20assurance/Release%20acceptance%20with%20unresolved%20defects.md)); publishing is the owner's decision.
6. Say plainly what was verified statically, in Edit and in Play, and what was not verified at all (brief §12).
7. End with the owner reminder: **Press Ctrl+S, then Publish.**

## Conflicts and open questions for the lead

Each item carries the default this chapter's probes use until reconciliation decides.

1. **S04b versus the locked arcs (conflict).** Brief §6 S04 offers "a close profile of the two fists 0.5 studs apart at 8.40–8.75". With the locked launch (L at τ 6.20, v (0, 58, −18), g 60) and a foe diving at about 40 studs/τ-s, real 8.40 is τ 6.69, 0.3975 τ-s before K-05: Battle Beast's root is about 10 studs from K and the foe's fist about 16, so the fists are roughly 20–25 studs apart, not 0.5. Closing that gap would need the bodies nearly stopped in τ, which QA-ANI-14 fails (and which would kill the speed of the boom). **Default:** S04b, if kept, frames the closing fists at their real distance, or C1 drops it; QA-ANI-14 is not waived.
2. **QA-CAM-10 versus the nominal S04 lens (conflict).** Worked in 5.5: from A (30, 1.5, 2) the pair spans too much angle; at FOV 50 the foe's torso falls in the centre cell, and at FOV 35 the sun drops under the letterbox. A lens farther out, for example A (40, 1.5, 2) at FOV about 30, passes every condition, with the sun 9.5° under the axis instead of the brief's nominal 14°. **Default:** QA-CAM-10 stands as written; C1 chooses the lens; the 14° figure is reported, not gated.
3. **The rim stance versus the crater mesh (conflict).** `BB281_Crater_01_Sand` (the rim) is 11.6 × 1.18 × 11.1 studs, a lip about 5.6–5.8 from its centre and up to 1.18 high. The brief's Rim (0.6, 0, −18.5) is 5.53 from X (0, 0, −24), so planted soles at y 0 would sit inside the lip. **Default:** QA-ANI-07/13 use the prepared crater mesh; C2/C4 either place the crater (X is F ± 2) so the stance is just outside the lip, or raise the stance onto it. Either is a measured value for the build log.
4. **Particle emission under `TimeScale` is unknown.** The vault leaves open whether a slowed emitter also slows its emission (323 C4 open question 8; R-52). **Default:** QA-VFX-04 gates on the worst case (`liveWorst`); C7's FX layer multiplies `Rate` by the emitter's TimeScale, as 323 R-52 prescribes when the engine does not, which makes both models agree. If a later recorded check shows the engine already slows emission, the gate moves to `liveScaled` with a logged decision.
5. **Definitions inside QA-CAM-10.** "Lower-left third" and "upper-right third" are read as cells of the thirds grid of the letterboxed picture (y in ±0.8), with 0.05 NDC tolerance; "the sun core between them" as horizontally between the torsos, at or below the fists' gap, inside the picture and unoccluded. **Default:** as written, binding at 16:9, reported at 4:3, 21:9 and 19.5:9.
6. **Red-band props.** `BB281_Debris2_01_Rock` (158, 87, 56; hue 18.2°, saturation 0.65) and the crack decal (30, 20, 16; hue 17°, value 0.12) fall inside the QA-VFX-07 band, but the brief rule names effect colours. **Default:** props reported, not gated; C4 keeps `Debris2` out of the hanging debris around the clash, or the reviewer signs it off as rock in QA-VIS.
7. **Kill-switch mechanics (⟂C7).** QA-LIF-07 is testable in Edit only if the `-- 324v` block reads `script:GetAttribute("BattleBeast324")` and `BeastDirector324.new` returns an inert no-op when the profile lacks Duration 18.0. **Default:** both, as C7 requirements.
8. **Battle Beast's own scale.** The brief assumes sB ≈ 1.5 (G1 measures it). **Default:** every gate runs at the measured sB; if skins or abilities can change his scale, one extra run at that scale is reported, not gated.
9. **The hold value of `TimeScale`.** Brief §8.1 says particle TimeScale runs on τ, which stops in holds; 323 used 0.05 so effects did not freeze dead. **Default:** C7's single documented constant; QA-VFX-09 requires it to be the same at every frame and pattern.
10. **A Thragg target in Play.** **Default:** a Thragg bot if one spawns or can be chosen; else optional session E (two clients, 12 GB free); else "not run". The Edit harness covers Thragg through `targetHero = "Thragg"` regardless.

**Vault-checklist rules the brief overrides on purpose** (reported, not failed; [compliance checklist](../../../../14%20Studio%20Production/Workflows/VFX%20and%20animation%20compliance%20checklist.md), `14 Studio Production/Workflows/Compliance/auto_checks.md`):

| Rule | Vault value | This cut | Why it is reported, not failed |
|---|---|---|---|
| TIMING-04 | slow motion ≤ 1 s per cutscene | 2.35 s window, 1.90 s at full slow | the owner asked for it (brief §1.1, §8.2 locked) |
| TIMING-03 | no time-scale change in [c − 0.5, c + 0.1] of the climax hit | K-05 (9.00): the ramp out ends at 8.75, inside; K-06 (9.30, the damage blow): only the K-05 hold falls inside | the release into the boom is the owner's beat; the decisive blow itself runs at full speed |
| O-10 | the final punch is never slowed | satisfied: K-06 at rate 1 | — |
| CAMERA-02 | aim ≤ 4° per 30 fps frame | ≤ 6° per 60 Hz frame (S05 9°) | the brief's number gates; the 30 fps-equivalent count is reported |
| ANIM-01 | ≤ 30° per 30 fps frame | ≤ 30° per 60 Hz τ-frame | ours is twice as strict |
| ANIM-15 | contact −0.02…+0.10 | ±0.2 (brief §7.3) | the band is reported per contact |
| CAMERA-01, LIGHT-05, LIGHT-01 | lens 0.3; light Brightness ≤ 3; bloom Threshold ≥ 0.9 | 0.6/0.5; ≤ 2; ≥ 1.25 | ours are stricter |
| A-050 / VFX-44 | the owner-liked layered red/black effects | no red at all (QA-VFX-07) | the brief rule is newer and specific (no blood reading) |

## Reference receipts

No film, game footage or reference image was viewed for this chapter; it borrows no visual idea. QA-VIS compares against C6's receipts, which the reviewer opens. Its evidence is data, code and text:

| Source | Excerpt | Review mode | Taken | Limitation |
|---|---|---|---|---|
| `04 Characters and Pop Culture/SMASH Roster/Spider-Man Ultimate 323/chapters/C8 QA and acceptance.md` | whole chapter | note read | structure, probe catalogue, controls, Play checklist, report template | written before the 323 build; the build log corrects it |
| `…/323/05 Build sheet.md` | Part A, B10, steps 16–23 | note read | thresholds, Studio rules, step 20–22 sequence | 323 values |
| `…/323/06 Build log.md` | passes 1–3 in full, the step table, the Play checklist | note read | every lesson in 1.1, fingerprints in 4.6, the per-scale table layout | measurements are 323's |
| `RobloxGames/Pending323/spider323/src/SpiderUltPreview323.lua`, `QA323.lua`, `ActorsShim323.lua`, `blk_C8_qa.lua`, `diag_pops.lua`, `diag_plants.lua`, `diag_scales.lua`, `diag_acc.lua`, `tools/diag_pops.lua` | whole files | code read | the H1–H32 and Q1–Q10 diffs; `blk_C8_qa.lua` is the C8 listing as written (C-10/C-11 swapped, no declared-witness pivot), `QA323.lua` the installed version | staged sources, not the live place |
| `…/src/SpiderChoreography323.lua` | `C.Tau`, `C.TauToReal`, `C.HoldAt`, actor and camera API, `C.Steps` | code read | the catch-up model this cut removes; the τ-clock camera (`ts = clamp(tau, …)`) that `clock = "real"` replaces | — |
| `Blender/BattleBeast281/out/BB281_Ruins_manifest.json`, `BB281_FX_manifest.json` | `_hero`, `_collision`, `_lighting`, column and crater entries, prop colours | data read (Python) | oracle rays, analytic set model, the crater rim size, red-band props | manifest values, not Studio measurements |
| Python, `%LOCALAPPDATA%\Temp\claude\bb324\c8\tau.py`, `splash.py`, `s2.py`, `s3.py` | τ integration; splash NDC sweeps | computation | the 2.1 table; the 5.5 worked check and the CAM-10 controls | nominal bodies and torso offsets assumed |
| `10 Optimization and QA/Development Studies/Quality assurance/` (18 studies and INDEX) | each note's body (long paragraphs read to about 600 characters) | note read | oracles, cancellation matrix, respawn cycles, matched visual conditions, evidence labels, release acceptance | guidance, not executed tests |
| `14 Studio Production/Workflows/Reference-first creation and visual acceptance.md`; `14 Studio Production/Workflows/Compliance/INDEX.md`; `auto_checks.md` (check table) | full / full / sections 3–5 | note read | the completion gate, effects-off review, the [AUTO] check definitions | — |
| `14 Studio Production/Workflows/Compliance/rules_A…F`, the compliance checklist, `90 Research Archive/Campaigns/Roblox Development Encyclopedia 2026-10-17/` testing, profiling and TimeScale notes, `01 Cutscenes/Development Studies/Cinematography/` and `Performance/` titles | rule ids and thresholds quoted in this chapter | search excerpts gathered by a read-only helper, spot-checked against the brief | TIMING-03/04, O-10, CAMERA-01/02/04, ANIM-01/15, LIGHT-01/05, A-050, E-130, the TimeScale doc line, the MicroProfiler budgets | not read in full by the author; the override table cites ids, not paraphrased reasoning |

## Ledger adoptions

(Filled in reconciliation.)
