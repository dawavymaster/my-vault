---
title: "Darth Vader Ultimate 324 — C8 QA and acceptance"
tags: [darth-vader, ultimate, cutscene, phase-b, chapter, qa, acceptance, update-324]
date: 2026-10-24
status: phase-b-chapter
implementation: false
---

# C8 — QA and acceptance

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [C7 Technical implementation and data](C7%20Technical%20implementation%20and%20data.md) · precedents [323 C8](../../Spider-Man%20Ultimate%20323/chapters/C8%20QA%20and%20acceptance.md), [323 build sheet](../../Spider-Man%20Ultimate%20323/05%20Build%20sheet.md), [323 build log](../../Spider-Man%20Ultimate%20323/06%20Build%20log.md), [Battle Beast 324 C8](../../Battle%20Beast%20Ultimate%20324/chapters/C8%20QA%20and%20acceptance.md) · [Quality assurance studies](../../../../10%20Optimization%20and%20QA/Development%20Studies/Quality%20assurance/INDEX.md) · [Reference-first creation and visual acceptance](../../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md) · [VFX and animation compliance checklist](../../../../14%20Studio%20Production/Workflows/VFX%20and%20animation%20compliance%20checklist.md)

This chapter makes brief §10 executable for "THE HALLWAY" (324). Every acceptance id becomes either a probe that the lead runs in Studio **Edit** through `ServerStorage.VaderUltPreview324` (measure, sampling, pass rule, scales, frame patterns and a control that proves it can fail) or a manual step: a visual review against a receipt, or a Play procedure the owner performs while no agent touches Studio. The harness is the 323 harness (`SpiderUltPreview323`, `QA323`, `ActorsShim323`) with the smallest changes, reusing Battle Beast 324's generalisations (the τ grid, the hold and stair probes, the independent rate oracle); section 5 lists every change. Nothing here moves a locked event or changes a creative value. Where this chapter is stricter than another, it wins (brief §11.4); it loosens nothing in §10.

What is new for QA in this cut:

1. **Seven actors on one clock** (Vader, the opponent, T1–T5): every motion probe runs on seven bodies, and the Edit calls are split finer.
2. **A slow window at rate 0.2 and two holds with no catch-up.** A joint turning 30° per τ-frame turns 6° per real frame, so motion is measured on the body clock (QA-ANI-19); camera, audio and light on real time.
3. **The blade is a line of light.** It never enters Vader's body or cape, touches the opponent only at K-05, no deeper than 0.25, and never leaves the far side: a segment-against-box probe 323 did not have.
4. **Bolts.** D1–D5 meet the blade within 0.15 at their frames; the outgoing bolt starts where the incoming one ended; the others pass him.
5. **Two locked compositions and one presence rule:** the clash frame (QA-CAM-10), the ignition frame (QA-CAM-11), and the aura in every shot he is in from S02 until 22.95 (QA-VFX-08).
6. **A kill switch that must reach v264.** The staged `UltimateClient101` does not fall through when `new()` returns nothing (Conflict 1), so the test checks a delegation.

## 1. QA philosophy

Numbers gate, eyes approve, Play confirms. A probe can prove that a sole stayed within 0.05 studs; it cannot prove the walk reads as unstoppable, and a strong still of the clash cannot prove the slow motion did not stutter between stills ([validation by shot intent](../../../../01%20Cutscenes/Development%20Studies/Cinematography/A%20cinematic%20validation%20pass%20organized%20by%20shot%20intent.md), [visual regression with matched conditions](../../../../10%20Optimization%20and%20QA/Development%20Studies/Quality%20assurance/Visual%20regression%20with%20matched%20conditions.md)). Every claim in a report names its evidence:

| Evidence | Proves | Does not prove | Report label |
|---|---|---|---|
| Static check (Source text, fingerprints, config values) | Wiring, contract, protected modules unchanged | That anything runs | static |
| Harness probe in Edit | Timing, poses, contacts, blade and bolt geometry, clearance, cuts, composition numbers, determinism | Look; runtime-only failures (Edit has plugin rights, no streaming, no network, no rendered pixels) | Edit-verified |
| Owner Play session, recorded | The integrated cut on a client: look, timing, damage authority, settings, interruption, the kill switch | Other devices and networks | Play-verified (date) |
| Reviewer judgement against a receipt | Each shot's "must read" line | Anything numeric | visually reviewed (mode) |

Rules, carried from 323, Battle Beast 324 and the vault:

1. **Independent oracles.** Times come from brief §8.2–8.3, recomputed in section 2; hall geometry from the brief's dimensions, confirmed by oracle rays (5.7); contacts from the posed doubles and the evaluated blade, never the composer's tables ([behavior oracles](../../../../10%20Optimization%20and%20QA/Development%20Studies/Quality%20assurance/Behavior%20oracles%20before%20automation.md)).
2. **Every probe must be able to fail.** Its known-bad control (section 7) runs before a green result is trusted. v264 is never hosted in a session (older directors hung Studio in 323 pass 1), so controls are synthetic.
3. **Review order:** effects-off animatic, camera, final effects, interruption, under matched conditions.
4. **Gates do not average;** a numeric pass never offsets a visual fail.
5. **Not run is not pass** ([evidence labels](../../../../10%20Optimization%20and%20QA/Development%20Studies/Quality%20assurance/Evidence%20labels%20and%20test%20completion.md)).
6. **Risk order** ([risk-based selection](../../../../10%20Optimization%20and%20QA/Development%20Studies/Quality%20assurance/Risk%20based%20test%20selection.md)): pops and plants on all seven bodies (the owner's standing complaint); contacts at every scale and the blade rows (also the no-gore guarantee); the clash and ignition frames, cuts and screen direction; then lifecycle, kill switch, effects, audio.
7. **Completion levels:** authored, Edit-verified, visually reviewed (recording or stills), integrated (Play).

### 1.1 What 323 and Battle Beast taught, and the probe that carries each lesson

Every lesson from passes 1–3 of the [323 build log](../../Spider-Man%20Ultimate%20323/06%20Build%20log.md) becomes a check here:

| Finding | Where it surfaced | 324 Vader response |
|---|---|---|
| Pops appeared only at non-default target scales (pass 2 FOUND 3) | `steps` at 1.3–2.0 | QA-ANI-01/19 run at every scale on all seven actors, not only at 1.0 |
| The strike constraint pulled the limb toward the receiver mid-swing (pass 3) | `diag_pops` base-vs-full split | `diag_pops324V` is ported; a pop whose base pose is clean is a constraint defect. The stroke (K-05) and the catch palm (K-01) are the rows most likely to show it |
| Hard plant releases and shell shifts drifted plants (passes 2–3) | `plants` | the plant probe cuts the composer's declared step-ins and hops (`C.Steps`) and declared skids out of the windows, as in 323 pass 3, and accepts the plant's own declared witness as a pivot |
| The 2.0 target was clamped and missed; 2.3–2.65 still miss three contacts (pass 3) | `contacts` | gate at 0.8–2.0, report 2.3 and 2.65 |
| The director's own lease check caused a 3.39 ms frame (pass 2) | `run` worst frame | QA-PERF lists the top eight frames with their times; any frame over 1.5 ms is attributed before it is excused |
| `new()` 53–103 ms (budget 60) | setup timing | measured per scale against this cut's 80 ms budget (brief §9.8); labelled proxy; the Play summary line is binding |
| Two long Edit calls failed with "Target is not reachable" (pass 3 FOUND 2) | harness | four act windows instead of three; a failing call is split further, never retried as it was |
| Stream `Rate` written with hysteresis made effects frame-rate dependent (pass 1) | `fps` | QA-FPS-01 with five patterns plus two hitches inside the slow window and the K-01 hold |
| A rewind could show the flash early (pass 1) | flash latch | QA-VFX-02 samples 19.31 then 19.29 and 14.06 then 14.04 |
| The C8 listing had C-10 and C-11 swapped (pass 1 deviation) | `contacts` | rows name the witness by brief §7.3 side and are re-read from C3 before running (⟂C3) |
| `QAUlt188` reparents protected modules (pass 1) | regression | not used; regression of v264 is a Play check (session D) plus a stubbed delegate in Edit |
| Battle Beast: real-time sampling is blind inside slow motion | BB C8 §2.2 | `stepsTau`, `holds`, `stairs` and the independent rate oracle, ported with Vader's rate map |

## 2. The clocks, the frames and how probes sample them

### 2.1 The τ table (oracle, recomputed)

τ is the integral of the rate map with the holds removed (brief §8.2). With smootherstep S(u) = 6u⁵ − 15u⁴ + 10u³, whose mean over [0, 1] is 0.5, a ramp from 1 to 0.2 over 0.15 s contributes 0.15 × 0.6 = 0.09 of τ, and the ramp back over 0.20 s contributes 0.12. Recomputed independently by numeric integration (Python, 250,000 steps; `%LOCALAPPDATA%\Temp\claude\vader324\c8\tau.py`), every row equals the brief:

| Real t | 60 Hz frame | τ | Note |
|---|---|---|---|
| 0.00–12.85 | 0–771 | = t | real speed |
| 13.00 | 780 | 12.9400 | end of ramp in |
| 13.70 | 822 | 13.0800 | end of full slow (rate 0.2) |
| 13.90 | 834 | 13.2000 | real speed again |
| 14.05–14.10 | 843–845 (3 frames) | 13.3500 | K-01 hold |
| 14.10 → 19.30 | 846 → 1158 | t − 0.75 | |
| 19.30–19.3667 | 1158–1161 (4 frames) | 18.5500 | K-05 hold, DamageAt |
| ≥ 19.3667 | ≥ 1162 | t − 0.816667 | no catch-up |
| 25.00 | 1500 | 24.1833 | end |

The slow window covers 21 τ-frames (τ 12.85 → 13.20) spread over 63 real frames. Event τ values used by the probes: oppLeap 12.75 · catch 13.35 · throw 13.90 · oppLand 14.25 · oppRest 14.60 · oppKneel 15.45 · windUp 17.70 · strokeStart 18.4333 · contact 18.55 · oppCollapse 18.55–19.2833 · deactivate 21.9833 · end of retraction 22.1333 · lastStrobe 22.7833 · returnCover 23.4833.

**Two event times are off the 60 fps grid:** `strokeStart 19.18` (frame 1150.8) and `oppCollapse 19.37` (1162.2). The brief's seven-frame stroke only works as 19.1833 → 19.30 (frames 1151 → 1158); the probes use 19.1833 and 19.3667, as the 323 compile's grid snap would (Conflict 2).

### 2.2 Three sampling grids

| Grid | Samples | Used by |
|---|---|---|
| **R60** (real) | t = (i + 10⁻⁴)/60, i = 0…1500; R240 (240 Hz) in ±0.1 s around K-01, K-05, every cut, every ramp edge and both hold edges | camera, framing, cuts, flashes, audio, lights, aura, FX checkpoints, hold freeze, stairs, plants |
| **T60** (body clock) | τ = (j + 10⁻⁴)/60, j = 0…1451, evaluated with `C.Actor(name, τ)` directly | every angular motion probe (QA-ANI-01/02/03/16/19a) on all seven actors; T240 for arcs (QA-ANI-14) |
| **K** (contact) | t = c + k/240 for k = −24…24 at c = 14.05 and 19.30, plus each D1–D5 τ | QA-ANI-10, the blade rows, QA-VFX-07 spark origins |

The 10⁻⁴ offset lands frame i just after a boundary, so the first frame of a cut or hold shows the new state. Outside the slow window and holds, R60 and T60 differ by a constant shift; inside the slow window T60 is strictly stronger (the real-frame step is the τ step times the rate). Three body failures are invisible on T60, so R60 probes catch them:

1. **Motion during holds.** τ stops in [14.05, 14.10) and [19.30, 19.3667); a layer read from real time (noise, cape, breath) moves there. `holds` compares the posed doubles on consecutive real frames.
2. **Stair-stepping.** At rate 0.2 the body advances 1/300 s per real frame; an evaluator that snaps τ to the 60 Hz grid shows four frozen frames and a jump. `stairs` counts these in 13.00–13.70.
3. **Real-clock leaks.** Particle `TimeScale`, body-space FX, bolts or the blade read on real time run five times too fast in the slow window. QA-VFX-09 and `stairs` catch them.

### 2.3 Cut frames (60 Hz first frames of each new shot)

S01 **18** · S02 **198** · S03 **294** · S04 **384** · S05 **510** · S06 **612** · S07 **684** · S08 **756** · S09 **846** · S10 **936** (S10a; the S10b frame is C1's split, ⟂C1) · S11 **1104** · S12 **1212**. End cover from 1458 (24.30), black by 1476 (24.60), restore at 1476, fade up to 1500 (25.00).

### 2.4 Precision near the origin

At O (−90000, 1600, −90000) float32 positions step 0.0078 studs, as in 323. Every tolerance ≥ 0.05 absorbs that; the hold freeze's 0.001 compares a value with itself (a statelessness test). 60 Hz second differences carry about 56 studs/s² of noise, so QA-ANI-14 fits parabolas on T240. Probes compare in hall space (`ctx.hall:PointToObjectSpace`).

## 3. Test matrix

Columns:
- **What**: the measured quantity.
- **How**: the probe name in `QA324V` (section 6), or a manual step.
- **Pass**: the threshold.
- **Scales**: the opponent's scale. "all" means 0.8, 1.0, 1.3, 1.6 and 2.0 gate, and 2.3 and 2.65 are reported. Vader runs at his G1-measured sV in every row (brief §9.6; nominal 1.0, expected 1.0–1.25); the troopers run at 1.0.
- **Patterns**: the frame patterns. "60" means 60 Hz only. "fps" means 30, 60 and 144 Hz, irregular {1/30, 1/144} alternating, and the three hitch patterns of 6.15.

### 3.1 Contract (static, one Edit call)

| ID | What | How | Pass |
|---|---|---|---|
| QA-CON-01 | Config profile | `require(UltimateConfig101:Clone()).ForHero("DarthVader")` | `Name = "THE HALLWAY"`; `Duration = AuthoredDuration = 25.0`; `DamageAt = ImpactAt = 19.30`; `Timing`, `Staging` nil; `RealToAuthored(−1, 19.30, 30) = 0, 19.30, 25.0`. Range, aim and damage values equal the pre-324 entry read at install time: the staged 323 copy has Range 60, AimDegrees 10, MaxAimOffset 5, Damage 100, SplashDamage 35, SplashRadius 14, DestructionRadius 12, DestructionDamage 110; re-read live (⟂C7) |
| QA-CON-02 | Spec contract and the τ map | require a clone of `OnDemand310.VaderData324`; `C.Load("strict")` | `version = 324`, `duration = 25.0`, `contact = 18.55`, `contactReal = 19.30`; `timeRate` and `events.holds` equal brief §8.2 element by element; `C.Tau` at every 2.1 row within 10⁻⁴; `C.TauToReal(18.55) = 19.30` and `C.TauToReal(13.35) = 14.05` (the first real instant of a held τ); `events.cuts` equal 2.3; every L event of brief §8.3 within 10⁻⁴ of its real time after grid snapping |
| QA-CON-03 | Client and badge wiring | `UltimateClient101.Source:gsub("%s",""):match("DarthVader=(%b{})")`; require a clone of `Cutscenes324` | `{"VaderDirector324","VaderDirector264","VaderDirector120"}`; Cutscenes324 lists Darth Vader with `VaderDirector324` in its own format (⟂C7, read in Phase C) |
| QA-CON-04 | Server unchanged | FNV-1a 32 and bytes of `ServerScriptService.UltimateService101.Source` | equal to the Phase C step-0 value (323 measured 19,415 B / `4ca129e9` on 2026-10-23; re-measure, because the 324 kit work may have touched the place) |
| QA-CON-05 | Text audit and protected modules | Source scan of the four new modules, `VaderData324` and its children, the `Q.Vader324` block and the three harness files; fingerprints of the protected list (5.6); scan of all seven doubles at setup | no `CollisionFidelity`/`RenderFidelity` writes outside the harness; no `RemoteEvent`/`RemoteFunction`; no `Animation`, `Animator`, `AnimationController` or `AnimationTrack` (none in any double either); no `Trail` instance created and no `"Trail"` in any `Instance.new`; no `rbxassetid` outside the allow-list (VFXTextures181, the `CinemaCues264` bank, existing `HeroVO_DarthVader_*` attributes, `Vader264Assets`/`DarthVader189Assets` prop textures, `rbxasset://`); no mid-line `--` comment; every `VaderQA324*` feature behind `RunService:IsStudio()`; protected modules byte-identical before and after, the 323 modules and the Battle Beast 324 modules included; each shared script equals its `_pre324y` backup once our exact insertions are removed (5.6), which proves the Battle Beast rows in those scripts are untouched |

### 3.2 Lifecycle

| ID | What | How | Pass | Scales | Patterns |
|---|---|---|---|---|---|
| QA-LIF-01 | Clean full run | `run` 0→25.0 with `LogService.MessageOut` connected and disconnected inside the call | 0 errors; 0 warnings beyond the spec's declared list | 1.0, 2.0 | 60 |
| QA-LIF-02 | Teardown leaves nothing | `census` before setup against after `Destroy` + 0.5 s of stepping | empty diff. Lighting equals the snapshot: the 13 `LIGHTP` values, `Technology` if C7 changes it, `Atmosphere`, `Sky`, post effects. `OnDemand310` originals unchanged; the real caster's costume saber and cape unchanged | 1.0 | 60 |
| QA-LIF-03 | Interrupts restore fully | `interrupt` at **0.10** (black hold), **2.0**, **4.31** (just after ignition), **13.2** (inside the slow), **14.07** (inside the K-01 hold), **19.31** (inside the K-05 hold), **23.0**, 24.45 (under the cover), 24.80 (after the restore); `Destroy` twice; a fault injected at 9.0 (`C.Camera` errors) | empty diff each time; camera restored; `Cinematic101Active` false; no `CinemaAudio264` folder; no burst, sound, bolt or blade after `Destroy`; exactly one warning for the fault | 1.0; 14.07 and 19.31 also at 2.0 | 60 |
| QA-LIF-04 | Repeatability | two complete runs back to back; then a ten-run soak in five calls (five complete, five interrupted at seeded times) | identical census and identical `FX:Stats()` counts (bursts, bolts fired, live-particle estimate, lights) after each run | 1.0 | 60 |
| QA-LIF-05 | Foreign lease | `lease` at 12.0: write `CameraLease324 = "qa-other"` and a sentinel camera (Custom, FOV 70, at (0, 500, 0)), then step | sentinel kept; lease untouched; all our instances gone. The attribute name is shared with Battle Beast by design (brief §9.7); only the value is ours | 1.0 | 60 |
| QA-LIF-06 | Missing assets | `setup {missing = "assets"}` (no `Vader324Assets`); then `{missing = "data"}` (no `VaderData324`) | assets: the hall still builds from Parts, the hilt and dressing fall back to stand-ins, one declared warning, black ≤ 1.00 s, LIF-01 passes. Data: the brief §9.7 minimal safe version plays (letterbox, dark hall, fixed lens, the stroke at 19.30) and restores | 1.0 | 60 |
| **QA-LIF-07** | **Kill switch** | `killswitch` (6.12); Play session D | `ForHero("DarthVader")` with `Vader324 = false` deep-equals the same call on the `UltimateConfig101_pre324y` backup clone (expected "DARK LORD", 40 / 32.0 in the staged copy; re-read live); `VaderDirector324.new` with that profile returns the object built by `VaderDirector264.new(payload)` (a stub in Edit) and creates nothing of its own; Play: the T plays v264 exactly as before | — | — |

### 3.3 Motion

All seven actors (vader, target, t1…t5) unless a row says otherwise.

| ID | What | How | Pass | Scales | Patterns |
|---|---|---|---|---|---|
| QA-ANI-01 | Joint and root steps | `stepsTau` on T60; T240 in ±0.1 τ around every event, hold τ, segment boundary and snap edge, where 4 × step ≤ 30° | **0 τ-frames over 30° outside declared hit snaps** | all | T60 |
| QA-ANI-02 | Declared snaps | `stepsTau` | inside snaps ≤ 45°, at most 3 consecutive τ-frames over 30° | all | T60 |
| QA-ANI-03 | Root rotation | `stepsTau` | root ≤ 20°/τ-frame outside declared spins (Vader's turn to the charge, if C2 declares it; the opponent's throw, if C3 declares a tumble); a spin turns one way through its declared total ±15° | all | T60 |
| QA-ANI-04 (report) | Root acceleration | `stepsTau`, second difference in H | reported, not gated (brief §10 omits it). Exempt: K-01's stop at τ 13.35 (c − 2 … c + 4 τ-frames); the throw 13.90; K-06 landing 14.25 (±4); K-05 18.55; T3's lift 10.30–10.55 and drop 12.20; T4/T5 push 11.80, walls 12.05/12.10 and floor landings ⟂C3 | all | T60 |
| QA-ANI-05 | **Plants hold** | `plants` on R60 (real time is what the viewer sees) | far face ≤ 0.05/frame and ≤ 0.10 total, in H, with declared skids, step-ins and hops cut out; covers K-07 (all of Vader's steps), K-08, K-09, K-10, K-11 (all trooper plants), and K-12 as a body-rest row | all | 60 |
| QA-ANI-06 | Declared skids | `plants` skid rows | travel within ±15 % of the declared distance, straight (perpendicular deviation ≤ 10 % of length), direction within 15° of the declared one: K-06 1.0 along +z; T4/T5 after the walls (⟂C3) | all | 60 |
| QA-ANI-07 | Feet on the floor | `feet`: rays down from 2 studs above each far-face corner when within 0.3 of a surface | ≤ 0.1 below, ≤ 0.06 above while planted; floor y = 0 from the oracle (5.7) | all | 60 |
| QA-ANI-08 | Hip roll in crouches and kneels | frames with a foot planted and the root more than 0.6·s below standing | roll ≤ 20° per leg: T1/T2 kneeling (`TR_AIM_KNEEL`), the opponent's kneel-rise 16.20–16.90, Vader's `V_STROKE_END` | all | 60 |
| QA-ANI-09 | Owner standard | `strike` (6.10) and the crouch audit | crouches tuck the thigh (hip pitch ≥ 60° when the root is below 0.6·s). The stroke: anticipation (wind-up 18.45–19.1833, 44 frames) ≥ 0.15 s; strike 4–8 τ-frames (authored 7); the witness held through the hold; recovery to the planned pose 0.2–0.5 s after. The push and the flick have anticipation ≥ 4 frames (pushWind 11.55 → 11.80 is 15) | 1.0 | T60 |
| **QA-ANI-10** | **K-01 and K-05** (and the other contacts) | `contacts` (6.4) on K | K-01: the opponent's root at KC (per-scale point, ⟂C3) and within 0.05 + the declared tremor of its 14.05 position on every R60 frame 14.05–14.65; their striking fist ≥ 1.0 from the blade segment and ≥ 2.0 from his palm on every frame. K-05: the blade's middle third within 0.2 of the chest witness Torso (0, 0.4, −0.5)·s at 19.30, held (drift ≤ 0.01) through the hold, depth ≤ 0.25, no pierce. K-02, K-03, K-04, K-06 as in 6.4 | **all** (K-01, K-05, K-06); 1.0 (troopers) | K |
| QA-ANI-12 | Interpenetration | `overlap` (part boxes, both ways, all pairs of actors) and `blade` (6.5) | bodies: ≤ 0.2 outside contacts. Blade: never inside Vader's own parts or cape (depth ≤ 0), never touching the opponent outside [19.30 − 2 f, 19.3667 + 2 f], never touching a trooper | all | 60, K |
| QA-ANI-13 | No limb inside the hall | `setGeo`: each part box inset 0.1, `GetPartsInPart` on the prepared stage | 0 frames (ribs, crossbeams, crates, the bulkhead, the ceiling; T3 against the ceiling uses K-03's 0.05 instead) | all | 60 |
| QA-ANI-14 | Physical arcs | `ballistic` (6.11) on T240 | the leap (τ 12.75 → 13.35), the throw (13.90 → 14.25), T4/T5 flights (11.80 → 12.05/12.10): lateral ≤ 0.05 studs/τ-s², residual ≤ 0.02, vertical g = 60 ± 1 % (gCine), declared drag removed first; T3's eased lift reported (⟂C3); bolts straight within 0.01 | **all** | T240 |
| QA-ANI-16 | One-frame jitter | `stepsTau` | 0: steps into and out of a frame both over 4° while the skip is under half the smaller | all | T60 |
| QA-ANI-17 (report) | Tremor outside declared noise | 323's reversal count | reported; declared noise: the opponent's fear noise (≤ 2°, 0.30–12.25), the K-01 strain tremor (≤ 2°, 14.10–14.65), the breath layers (≤ 2°) | 1.0 | T60 |
| QA-ANI-18 | Reactions at or after cause | `onset` | T3's lift onset ≥ the left palm's peak + 2 frames (the peak is the frame of greatest Left Shoulder angular speed in [10.30, 10.55]); T4/T5 onset ≥ 11.80 + 2 frames; T2's drop ≥ the D3 rebound arrival and ≤ it + 4 frames; the opponent's recoil at the ignition ≥ 4.30; K-05 reaction ≥ τ 18.55 and within 2 τ-frames | all | T60 |
| **QA-ANI-19** | **Slow motion and holds** | `stepsTau` over τ 12.80–13.40, `holds`, `stairs` (6.2–6.3) | (a) QA-ANI-01/02/03/16 pass on T60 inside the slow window; (b) inside each hold every part of all seven doubles moves ≤ 0.001 studs and ≤ 0.05° between real frames; the declared tremor starts at 14.10, after the hold; (c) in 13.00–13.70 no joint shows the stair pattern twice | all | R60, R240, T60 |

### 3.4 Camera

| ID | What | How | Pass | Scales | Patterns |
|---|---|---|---|---|---|
| QA-CAM-01 | Cuts | `camera` | shot changes on exactly the 2.3 frames, in order, nowhere else | 1.0 | 60, 144 |
| QA-CAM-02 | Aim step | `camera` on the path (shake excluded) | ≤ 6°/frame inside a shot; S09 ≤ 9° in [14.60, 15.10]; S11 ≤ 9° in [19.1833, 19.50] | all | 60 |
| QA-CAM-03 | Position step | `camera` | ≤ 2.5 studs/frame inside a shot | all | 60 |
| QA-CAM-04 | Clearance | `clearance`: (a) the camera-safe volume of brief §4.2 every frame; (b) a 1.2-stud ball `GetPartsInPart` against the prepared stage and box distance to every part of all seven doubles, lens positions ≤ 0.25 studs apart | (a) x within ±7.4, y 0.4–13.4, z −35…42.6; (b) 0.6 to the set, 0.5 to actors, 0 violations | 1.0, 2.0 | R240 |
| QA-CAM-05 | Witnesses on screen | `framing` at the key frames of 8.2 | NDC \|x\| ≤ 0.90, \|y\| ≤ 0.70 (y ≥ −0.65 while a subtitle shows) at 16:9, 4:3, 21:9 and 19.5:9; the lens→witness ray not blocked by the set | all (key frames) | key frames |
| **QA-CAM-06** | **Screen direction** | `direction` (6.9) | lateral frames (horizontal look more than 30° off the z axis): lens x ≤ 0.5, so no lateral lens on the +x half. On lateral frames, Vader's travel and the throw read left → right (velocity · camera right ≥ −0.17); the fire, the bolts before deflection and the charge read right → left (≤ +0.17). Axis frames are neutral; outside S01, S02, S10a and S12 they are listed for C1 | all | 60 |
| QA-CAM-07 | Roll | `camera` | ±0.5° except C1-declared shots (⟂C1) | 1.0 | 60 |
| QA-CAM-08 | Shake off | `shake`: rendered against path with `CameraShake = false`, with `GuiService.ReducedMotionEnabled`, and with `ReducedFlashes` | first two: 0 shake offset, 0 FOV punch, 0 CAM-PRESSURE drift; the pressure push-ins, the breath dolly and the FOV narrowing stay because they are path (Conflict 6). ReducedFlashes: × 0.4 (±2 %, same seed). Offsets only in [c, c + 0.4 s] of declared impacts | 1.0 | 60 |
| **QA-CAM-10** | **The clash frame** | `clash` (6.7) at R60 frames 842, 843, 844, 845 | at 16:9: the opponent's torso centre in the upper-right cell of the thirds grid of the letterboxed picture (0.05 NDC tolerance); Vader's left palm and helmet in the left half (x ≤ 0.05); the blade's lit midpoint between helmet and opponent on screen, ≥ 70 % of its sampled length inside the picture and unoccluded; the lens→palm segment blocked by nothing (both doubles' part boxes except his left arm, and the set); every witness inside \|y\| ≤ 0.70 | **all** | R60 |
| **QA-CAM-11** | **The ignition frame** | `ignition` (6.8) over R60 frames 258–270 (4.30–4.50) | the lit blade's screen midpoint in the centre cell (\|x\| ≤ 1/3, \|y\| ≤ 0.2667). Edit proxy: the blade light is the brightest light whose position projects into the picture, and no visible Neon part outshines its core. Play: the brightest pixel cluster of each recorded frame lies inside the blade's projected box | 1.0 | R60 + Play |
| QA-CAM-12 (C8) | Clock ownership | `clock`: static spec check plus motion | S08 has `clock = "real"`; in 12.85–13.90 its lens azimuth about the pair's midpoint advances at ≥ 10°/s averaged over 0.25 s windows (brief: about 50° over the shot), so the camera never freezes with the bodies; τ-clock shots hold their path through a hold while shake keeps running on real t | 1.0 | 60 |

### 3.5 Effects

| ID | What | How | Pass | Scales | Patterns |
|---|---|---|---|---|---|
| QA-VFX-01 | No mesh effects, no Trail, allow-listed ids | `scan` of `ctx.roots()` at 25 checkpoints | 0 `Trail` instances anywhere in the roots; no visible BasePart or MeshPart under the FX folder except C4/C7's declared props (hilt, crates, dressing, `WallDent`/`Scorch`); no part named after a 264/189 mesh effect (`Blade`, `BladeTrail`, `ForcePushWave`, `ChokeGlow`, `SparkBurst`, `SteamBurst`, `ImpactFlash`, `CapeHang`, `CapeBillow`, `BoltCore`, `BoltGlow`, `DeflectBurst`, `ForceRing`, `SaberCore`, `SaberGlow`, `ScorchGlow`); every texture or image id in the allow-list; the only TextLabels are `Subtitle` and the Studio-only timecode; the caster double's costume saber (`VaderSaber` and its `Blade`) invisible for the whole cut | 1.0 | 60 |
| QA-VFX-02 | Flashes | `flash` | a flash shows only on the first two real frames at or after 14.05 and 19.30. At 14.05 it is a **dark** pulse: frame value ≤ 0.35 or ColorCorrection Brightness ≤ 0, never brighter than the frame before. At 19.30 it is warm red: hue 0°–35°, saturation ≥ 0.30, blue channel ≤ 200. BackgroundTransparency ≥ 0.75; never white; with `ReducedFlashes` or `HitFlash = false` it never shows; a rewind (19.31 then 19.29, 14.06 then 14.04) does not show it early | 1.0 | fps |
| QA-VFX-03 | Frame-rate agreement | `fps` (= QA-FPS-01) | 6.15 | 1.0 | fps |
| QA-VFX-04 | Budgets | `budget` (6.14) every R60 frame | live-particle estimate ≤ 600 under the worst-case slow-motion model; ≤ 8 enabled lights in the cut's roots, ≤ 3 of them under the FX folder; FX light Brightness ≤ 2; at most one light with `Shadows = true` (the door spill); Bloom Threshold ≥ 1.25, Intensity ≤ 1. With Low or ReducedFlashes: the estimate ≤ 0.5 × (±10 %), no FX impact light, strobe amplitude ≤ 0.5 × default | 1.0 | 60 |
| QA-VFX-05 | Nothing left | `census` after `Destroy` | no emitter, beam, light, prop, part, bolt or Gui of ours anywhere | 1.0 | 60 |
| QA-VFX-06 | Zebra | PIL on Play-recording frames | pixels with every channel ≥ 250 cover ≤ 0.5 % at 843–846 and 1158–1162, at the ignition 258–270 and at the deflection frames | — | Play |
| **QA-VFX-07** | **No gore reading** | `gore` (6.6) static and live, plus the `blade` rows | (a) no particle emitter whose origin is within 1.0 stud of any body part while it emits carries a red-band colour (hue ∈ [340°, 360°) ∪ [0°, 20°), saturation ≥ 0.35, value ≥ 0.15); (b) no emitter near a body has downward acceleration with any red-band keypoint (no drips); (c) FX-STROKE spark keypoints with value ≥ 0.30 have hue in [20°, 50°]; (d) no Decal, Texture or SurfaceAppearance added to any double after setup; (e) the blade never pierces a body (6.5). Play: on effects-on against effects-off frames, the red-pixel share inside the opponent's projected box rises ≤ 0.5 % in 1158–1210 | all | 60 + Play |
| **QA-VFX-08** | **Aura presence** | `aura` (6.13) every R60 frame from 3.30 | on every frame where Vader is in frame and t < 22.95: at least one FX-AURA-HAZE emitter enabled with emission > 0 and its origin in view; while the blade is lit (on ≥ 0.99, 4.48–22.80) its light enabled with Brightness > 0. From 22.95: the blade light off; no aura emitter emitting except those C4 tags `residual`. The blade-light flicker stays within ±15 % of its running mean and its peak rate lies in 6.5–11.5 per second (brief: ±12 %, 7–11 Hz) | 1.0, 2.0 | 60, R240 |
| QA-VFX-09 (C8) | Particles on the body clock | `timescale` | every emitter tagged `Clock324V = "tau"` has `TimeScale = clamp(rate(t), 0.05, 1)` ± 0.01 outside holds and 0.05 inside (Battle Beast R-18); real-clock emitters stay at 1 | 1.0 | fps |
| QA-VFX-10 (C8) | Effects sit on their cause | `origins` | FX-DEFLECT within 0.15 of each D point at its frame; FX-STROKE within 0.3 of the K-05 point; the FX-CATCH ring centred within 0.3 of the left palm at 14.05; the K-02 spark within 0.1 of the C2 surface; wall impacts within 0.1 of the surface they mark | all | K |

### 3.6 Audio, timing, performance, settings, network

| ID | What | How | Pass | Patterns |
|---|---|---|---|---|
| QA-AUD-01 | Ids | require clones, parse `Q.Vader324` | every cue id in the `Sound135` bank; every VO attribute used matches `^rbxassetid://%d+$` and is an existing `HeroVO_DarthVader_*`; every `B.<name>` is a declared bank key (the named gaps `B.saber` and `B.vaderBreath` must not be referenced) | — |
| QA-AUD-02 | Captions | 60 Hz over the director's subtitle label | a caption shows only inside [at, at + length] of a line that actually started, text exactly C5's (the owner's voice-line text), never with `Subtitles = false`; if C5 places no line, no subtitle ever shows | 60 |
| QA-AUD-03 | The hush | R240 over every `Bed*` Sound | Volume 0 in [19.1833, 19.30) | R240 |
| QA-AUD-04 | One-shot timing | harness counts Sounds created per `Update` | each one-shot within one real frame of its real cue time, including inside the slow window | fps |
| **QA-AUD-05** | **Breath against voice** | `breathVO` (6.16): static parse of `Q.Vader324` plus a runtime check in an audio session | no breath cue interval [at, at + len] intersects a VO line interval widened by 0.10 s either side; at runtime, no frame has a breath Sound and a VO Sound both playing | — / 60 |
| QA-FPS-01 | Pattern agreement | `fps` | 6.15 | fps |
| QA-FPS-02 | The rate map | `rate` on R240 | dτ/dt = 0 inside the holds; = rate(t) ± 10⁻³ elsewhere (central difference, one sample skipped at each breakpoint); τ continuous and non-decreasing; τ = t − 0.75 ± 10⁻⁴ in [14.10, 19.30) and t − 0.816667 ± 10⁻⁴ from 19.3667. Event-sync table: every §8.3 event's body frame, burst frame and sound frame within one real frame of each other | R240 |
| QA-FPS-03 | Statelessness | `random`: 600 random times in random order | poses of all seven actors, the blade and the camera equal the forward pass within 10⁻⁴ | — |
| QA-PERF-01 | Budget (brief §9.8) | `run` timings | composer ≤ 0.30 ms average (seven actors); director ≤ 0.6 ms average and ≤ 1.5 ms worst (top eight frames listed with t); `new()` ≤ 80 ms, with the hall build reported separately; labelled "Edit proxy"; the Play summary line is binding | 60 |
| QA-ACC-01…08 | Settings | flags on the mock player | 6.17 | 60 |
| QA-NET-01 | Bystander | `setup {role = "bystander"}` | creates nothing; camera untouched; `Update` 0→25 without error | 60 |
| QA-NET-02 | Late start | first `Update` at 0.6, **4.31**, **13.2**, **19.4**, 23.0 | enters at `C.Shot(t_first)` and `C.Tau(t_first)`; the blade already lit at 4.31 with no ignition replay; no burst, cue or caption older than 0.25 s; no K-05 flash replay at 19.4; black only until the earlier of 1.00 s and readiness | 60 |
| QA-DMG-01 | Damage authority | static (QA-CON-01) plus the Play summary line | one damage event; the summary's `hp` time in [19.30, 19.45], never before 19.283; K-01 deals nothing | Play |
| QA-VIS-01…04 | Look | manual, section 8 | every shot's must-read line lands at normal speed | Play recording |

## 4. The pass report: the four headline numbers

The lead's report opens with one block that answers the owner's standing questions. The `headline` command (6.18) computes it from the JSON of the per-scale matrix (6.19) and nothing else, so it cannot be written by hand:

```
VADER 324 PASS REPORT  <date>  spec <VaderData324 FNV>  composer <VaderChoreography324 FNV>  sV <measured>
0 pops outside marked hits  pops <P> / <F> tau-frames (7 actors x 5 scales); snap45 <n>; jitter <n>; hold motion <n>; stairs <n>; worst <deg> <actor> <joint> tau <t> s<scale>
plants holding              <p>/<q> (worst scale); worst step <x> drift <y> (<plant id> s<scale>)
contacts landing            <c>/12 at 0.8, 1.0, 1.3, 1.6, 2.0; K-01 drift <x>; D worst miss <x>; K-05 gap <x> depth <x> pierce 0
camera steps                <a> aim, <b> position (s 0.8-2.0); cuts <k>/12 exact; direction frames <d>; clash <m>/5 scales; ignition <i>
2.3 / 2.65 (reported)       pops <n> / <n>; plants <p>/<q>; contacts <c>/12
```

Each number is defined exactly, so two people running the same JSON get the same line:

| Headline | Computed as | Passes when |
|---|---|---|
| **Pops** (QA-ANI-01) | For each actor (vader, target, t1…t5) and gating scale (0.8, 1.0, 1.3, 1.6, 2.0), walk T60 j = 1…1451; at each j take the geodesic angle of prev⁻¹ · cur for the root and six joints; ignore a joint inside a declared hit snap (`snaps`, ± one τ-frame, as 323) and the root inside a declared spin. A τ-frame whose largest remaining angle exceeds 30° counts **once** for that actor. Each T240 event-window sample with 4 × step > 30° adds one. P = the sum; F = 7 × 5 × 1451 = 50,785 | P = 0, and beside it `snap45` (inside snaps over 45°), `jitter`, `hold motion` (real frames in a hold where any part of any double moved > 0.001 studs or 0.05°) and `stairs` all 0 |
| **Plants holding** (QA-ANI-05) | q = the spec's plant windows for all seven actors: the fully weighted part of each `plant` constraint, cut by declared skids, slides, step-ins and hops, in real time, ≥ 2 frames. A window holds when the smallest move among its witnesses (five far-face points plus its declared witness) is ≤ 0.05 per frame and ≤ 0.10 from its first frame, in H. K-12 is one body-rest window (the opponent's Torso and legs after 20.10: ≥ −0.1 below the floor, drift ≤ 0.10, the weak breath allowed). q varies by scale (step-ins split windows), so p/q prints at the worst scale | p = q at every gating scale |
| **Contacts landing** | Twelve rows by their own rules (6.4–6.5): K-01, D1–D5, K-02, K-03, K-04 (T4), K-04 (T5), K-05 (gap, hold drift, depth and pierce together), K-06. c = rows passing at the worst scale | c = 12 at every gating scale |
| **Camera steps** (QA-CAM-01/02/03) | On R60 0…1500, summed over scales: `a` = non-cut frames with path aim step > 6° (9° in the two declared windows); `b` = those with position step > 2.5; `k` = exact cuts; `d` = QA-CAM-06 lateral violations | a = b = d = 0; k = 12 (13 if C1 splits S10); clash passes at five scales, ignition at 1.0 |

The full TESTED list (section 11) follows. A nonzero count is printed in full, never rounded away ("pops 2 / 50,785", not "almost 0").

## 5. The harness: `VaderUltPreview324`, `QA324V`, `ActorsShim324V`

### 5.1 Studio safety rules for every harness call

These bind every call in sections 5–7 (brief §1.3, owner rules, 323 build sheet Part A rule 4):

1. **Atomic sessions.** One `execute_luau` call = setup → commands → teardown, teardown even after a failure (323's `pcall` wrapper). Nothing stays open between calls except `_G.QA324VCP`, which the reading command clears.
2. **Edit only.** `get_studio_state` must report Edit before every call. During Play the only allowed call is `get_studio_state`, at most every two minutes (calls during Play have crashed Studio). No agent starts or stops Play.
3. **No game-wide `GetDescendants`.** Probes walk only `ctx.roots()`, the seven doubles and the prepared stage; `ActorsShim324V` replaces `CinematicActors104`'s workspace scan.
4. **Previews clean up in the same call.** Every loop is synchronous and ends inside the call; no `RunService` connection, `task.spawn` or `task.delay` survives; every preview instance (onion skins, debug lines, a diagnostic camera part) is destroyed before the JSON returns.
5. **At most two Studio agents**, never two harness sessions at once; Battle Beast's agent may share Studio, and our teardown never matches its names (H6).
6. **Script Analysis stays off** (about 15 GB on this place).
7. **Calls under about 20 s,** in four windows: **W1** 0–6.40 (S00–S03); **W2** 6.40–12.60 (S04–S07); **W3** 12.60–15.60 (S08–S09, τ 12.60–14.85; split at 14.10 for 240 Hz probes); **W4** 15.60–25.00 (S10–S12, τ 14.85–24.1833). "Target is not reachable" means split further, never retry unchanged.
8. **Plugin-only writes on harness clones only** (`CanQuery`, `CollisionFidelity`), never on `Vader324Assets` or at runtime.
9. **No uploads; never save or publish.**

### 5.2 Commands

```lua
return require(game.ServerStorage.VaderUltPreview324:Clone())({
	{ "setup", { targetScale = 1.0, config = "real" } },
	{ "validate" },
	{ "probe", { name = "stepsTau", t0 = 12.60, t1 = 14.85 } }, -- tau span of W3
	{ "probe", { name = "holds" } },
	{ "probe", { name = "contacts", rows = { "K-01" } } },
	{ "probe", { name = "clash" } },
})
```

| Command | Arguments | Returns | Source |
|---|---|---|---|
| `setup` | `targetScale` (0.8–2.65), `casterScale` (nil = as dressed), `targetHero` (nil = StarterCharacter; a roster hero dresses the target in that costume), `config` ("stub" or "real"), `killSwitch` (bool), `missing` ("assets" or "data"), `flags` (player attributes), `audio` (bool), `role` ("caster", "target", "bystander"), `stub264` (bool) | summary: `newMs`, `hallMs`, `fallback`, measured sV and sT, warnings, the number of stage parts | 323 `setup`, changed (5.3) |
| `validate` | — | the shipped spec passes strict; five mutated specs must fail (H26) | 323 `validate`, mutations changed |
| `step` | `t`, `dt` | — | unchanged |
| `run` | `t0`, `t1`, `hz` or `pattern` | director and composer timing, top eight frames, `FX:Stats()` maxima, lights alive maximum | 323 `run` minus the web step |
| `probe` | `name` + options | probe JSON | 323 dispatcher, new names (5.4) |
| `interrupt` | `at`, `twice`, `fault` | restore report | 323, with the leftovers pattern changed |
| `lease` | `at` | lease report | 323, attribute `CameraLease324` |
| `checkpoints` | `pattern`, `t0`, `t1`, `key` | count; the table in `_G.QA324VCP[key]` | 323, renamed |
| `census` | — | census | 323, changed |
| `killswitch` | — | the QA-LIF-07 report | new (6.12) |
| `selftest` | `names` | each probe on its synthetic good and bad fixtures | new (section 7) |
| `export` | `times` | every part CFrame of the seven doubles, the blade segment, the camera and FOV at the given times, in H | 323 `tips`, widened |
| `headline` | `reports` (decoded JSON of 6.19) | the section 4 block | new |

### 5.3 `VaderUltPreview324`: every change from `SpiderUltPreview323`

The file is a copy. Line numbers refer to `RobloxGames/Pending323/spider323/src/SpiderUltPreview323.lua` (498 lines, as installed after 323 pass 3). Everything not listed stays byte for byte. Where Battle Beast's `BeastUltPreview324` made the same change (its C8 §4.3, H1–H32), the row says so and the code is copied from it, so that the two 324 harnesses stay alike.

| # | 323 lines | Change | Why |
|---|---|---|---|
| H1 | 1–9 | header: 324 names, Darth Vader, this chapter | — |
| H2 | 15–16 | children `QA324V`, `ActorsShim324V` | the `V` suffix avoids Battle Beast's `QA324`/`ActorsShim324` (brief §1.3) |
| H3 | 17–18 `MODS` | `VaderChoreography324`, `VaderStage324`, `VaderFX324`, `VaderDirector324`, `VFXTextures181`, `CinematicMath101`, `CinemaAudio264`, `CinemaCues264`, `LocoPack322`, `HitPack323`, `TacPack323`, `MovePack323`; drop `SpiderWebs316` and `SpiderClips316` | brief §9.1, §9.4 |
| H4 | 21 `BORROW` | `VaderData324`, `Vader324Assets`, plus whatever C7's stage reads from `Vader264Assets`, `DarthVader189Assets` (`WallDent`, `Scorch`), `BlenderAssetLibrary086.Vader_SaberHilt` and `WardrobeTemplates089.Stormtrooper` (⟂C7) | the stage dresses from them |
| H5 | 22–23 `LIGHTP` | as 323, plus `Technology` if C7 writes it; the census also fingerprints `Atmosphere`, `Sky` and post effects (as BB H5) | brief §4.4 |
| H6 | 29–64 `teardown` | remove the web lines (34–39, 44–47). Name patterns: `^VaderStage324_QA`, `^VaderActors324_QA`, `^VaderFX324_QA`, `^VaderTroopers324_QA`. Lighting children matched by `^Vader.-324` **only**, never by a bare `324$`, which would also match Battle Beast's effects | the shared-Studio collision rule; ⟂C7: every Lighting effect, folder and attribute of ours carries `Vader` and `324` |
| H7 | 98 config stub | `Duration = 25.0, AuthoredDuration = 25.0, DamageAt = 19.30, ImpactAt = 19.30, Name = 'THE HALLWAY'` | brief §8.3 |
| H8 | 93–95 real config | after cloning: `if o.killSwitch then cfg:SetAttribute("Vader324", false) end`, before any require | QA-LIF-07 (BB H8) |
| H9 | 103 | `missing == "assets"` drops `Vader324Assets`; `missing == "data"` drops `VaderData324` | QA-LIF-06 |
| H10 | 115–131 dressing | caster `QA324V_Vader` with `Hero = "DarthVader"` and `Apply(sp, "DarthVader")` (costume saber and cape), then `ScaleTo(o.casterScale)` if given; target `QA324V_Target`, dressed as `o.targetHero` if given, then `ScaleTo(o.targetScale)`; the summary records measured sV and sT | the caped and armed target case |
| H11 | 148–152 | delete the web clock (`W.manual`, `W.clock`, `S.W`) | no webs |
| H12 | 153–156 | `S.C = require(session.VaderChoreography324)`, `Director = require(session.VaderDirector324)`; payload `hero = "DarthVader"`, `duration = 25.0`, `impactAt = 19.30`, `seed = 324` | — |
| H13 | 168–172 `step` | `S.dir:Update(t, dt)` only | no `W.Step` |
| H14 | 175 | `ctx.duration = 25.0`, `ctx.tauEnd = S.C.Tau(25.0)` (24.1833), `ctx.actors = { "vader", "target", "t1", "t2", "t3", "t4", "t5" }` | seven actors |
| H15 | 176–184 `ctx.pose` | `ctx.poseTau(who, tau)` returns `S.C.Actor(who, tau)` (brief §9.2; root CFrame and a copied pose table); `ctx.pose(who, t) = ctx.poseTau(who, S.C.Tau(t))` | QA-ANI-19 |
| H16 | 189 `ctx.train` | replaced by `ctx.hall = S.C.Hall` (H = O, unrotated) | static space |
| H17 | 190–200 `ctx.frame` | no `stage:Train`. Calls `S.stage:Update(t, tau)` (strobes, panels) when C7 exposes it, poses all seven doubles, evaluates the camera with shake. Returns `vd`, `tg`, `t1`…`t5` (models), `cam`, `fov`, `shot`, `hall`, `tau`, `rate = S.C.Rate(t)`, `hold = S.C.HoldAt(t)`, `blade = S.C.Blade(tau)` (grip CFrame, unit axis, lit length; ⟂C7) and `bolts = S.C.Bolts(tau)` (live heads) | every probe reads one frame table |
| H18 | — | new `ctx.frameTau(tau)`: the same table, posed at a body-clock instant (contacts, bolts) | D1–D5 sit at τ instants |
| H19 | 201–213 `ctx.run` | lands exactly on every k/6 checkpoint **and** on every entry of `MARKS = { 4.30, 4.48, 12.85, 12.925, 13.00, 13.35, 13.70, 13.80, 13.90, 14.05, 14.0667, 14.0833, 14.10, 19.1833, 19.30, 19.3333, 19.3667, 22.80, 22.95, 24.30, 24.60 }`, calling `cb` at both | every pattern sees the ramps and the inside of each hold (BB H18) |
| H20 | 214–218 `ctx.roots` | stage folder, actors folder (all seven doubles), FX folder, director Gui, the director's Lighting effects, `SoundService.CinemaAudio264` | no `SpiderWebs316` |
| H21 | 221–268 `specPlants` | loops `ctx.actors`; `space` defaults to `"hall"`; declared skids (`spec.slides`, K-06 and the trooper skids) and `C.Steps` cut out as in 323 pass 3; the frame-key map `{vader = "vd", target = "tg", t1 = "t1", …}` | seven actors |
| H22 | 269–284 `exemptFn` | snaps and spins of every actor, compared in τ | — |
| H23 | 285–296 `accExemptFn` | τ marks: 13.35 (c − 2/60 … c + 4/60), 13.90, 14.25 (±4/60), 18.55 (c − 2/60 … c + 4/60), 10.30–10.55, 11.80 (−2/60 … +4/60), 12.05, 12.10, 12.20 and the trooper floor landings (⟂C3). Holds have zero τ length, so there is no catch-up mark | 324 events |
| H24 | 297–302 `supportFn` | always `"hall"` | static space |
| H25 | 310–324 `PROBES.camera` | cuts `18, 198, 294, 384, 510, 612, 684, 756, 846, 936, 1104, 1212` plus C1's S10b frame (⟂C1); `roll` exceptions from C1 (⟂C1); `aimExceptions = { S09 = {9, 14.60, 15.10}, S11 = {9, 19.1833, 19.50} }`, each limited to its window; `lawFrom` removed (replaced by `direction`) | 2.3 |
| H26 | 343–367 `validate` | mutations that must fail: `contact = 18.56` (contact ≠ τ of DamageAt); `events.holds[1][2] = 2`; `timeRate[3][1] = 13.0167`; `camera.shots.S08.clock = "tau"`; a 1-frame gap in `actors.t3.root`. Rule numbers ⟂C7 | QA-CON-02, QA-CAM-12 |
| H27 | 368–416 `run` | no web step and no `maxLines`. The composer timing loop calls `C.Tau(tt)` and then `C.Actor` for all seven actors, `C.Blade` and `C.Camera`. Lights alive are counted per frame (all `Light` instances enabled in the roots, and separately those under the FX folder) | QA-PERF, QA-VFX-04 |
| H28 | 422–440 `interrupt` | leftovers match `^Vader.-324` in workspace and Lighting, plus PlayerGui children; adds `twice` and `fault` (wraps `S.C.Camera` to error from `fault` on) | QA-LIF-03 (BB H28) |
| H29 | 441–452 `lease` | `CameraLease324` | QA-LIF-05 |
| H30 | 463 | `_G.QA324VCP` | — |
| H31 | 470–479 `tips` → `export` | positions in H, every part of the seven doubles, the blade segment, the camera | diagnostics |
| H32 | new handlers | `killswitch` (6.12), `selftest` (section 7), `headline` (6.18) | — |
| H33 | `setup`, new | when `o.stub264`, a `VaderDirector264` ModuleScript stub is added to the session: `return { new = function(p) _G.QA324V_264 = p.id return { stub = true, Update = function() end, Destroy = function() end } end }` | the kill switch's delegate, without hosting the real v264 |

**`ActorsShim324V`** is `ActorsShim323` plus one behaviour: `A.SetCutscene310(caster, hero)` records the pair, and `A.new` then hides the costume weapon on the caster's double exactly as `CinematicActors104`'s 310 filter does (`VaderSaber` and its `Blade`, or that module's list, copied in Phase C, ⟂C7). The 323 shim's version is a no-op; without the change the harness double keeps a second, mesh blade and every blade, gore and VFX-01 row judges the wrong picture. Troopers are posed by whatever path C7 builds them with (⟂C7).

**Diagnostics.** `diag_pops`, `diag_plants` and `diag_acc` are ported as `…324V` with three edits each: module names, the seven-actor loop, and τ-grid indices 0…1451 in place of the 1710 real frames. `diag_scales` is not ported (it pulls sources over `HttpService` and writes through `ScriptEditorService`); 6.19 replaces it.

### 5.4 `QA324V`: every change from `QA323`

| # | 323 function | Change |
|---|---|---|
| Q1 | header | 324 names; the contact sides of brief §7.3 |
| Q2 | `steps` | the actor list comes from `o.actors or ctx.actors`, not the literal `{ "spider", "target" }`; support always static |
| Q3 | new `stepsTau` | `steps` on the τ grid (6.2) |
| Q4 | `camera` | `west` removed (replaced by `direction`); per-window aim exceptions |
| Q5 | `CONTACTS` | replaced by the 324 rows (6.4); `contacts` gains `kind = "catch"`, `"surface"` and `"blade"` |
| Q6 | `plants` | `base = F.hall`; frame keys from the H21 map |
| Q7 | `snapshot` | adds emitter `Color` keypoints, `Beam.Color`, `Beam.Width0`/`Width1`, `Light.Color`, `Frame.BackgroundColor3`, `ColorCorrectionEffect.TintColor`, `Atmosphere.Density`, the blade's two attachment positions and the bolt heads (BB Q7 plus the blade and bolts) |
| Q8 | `fps` | unchanged comparator; the MARKS checkpoints arrive through `ctx.run` |
| Q9 | `census` | no `SpiderWebs316`; `CameraLease324`; `Atmosphere`, `Sky` and post fingerprints; the real caster's `VaderSaber` parts' `Transparency` and the cape's `Parent` |
| Q10 | new | `holds`, `stairs`, `rate`, `blade`, `bolts`, `clash`, `ignition`, `gore`, `aura`, `direction`, `clock`, `timescale`, `origins`, `ballistic`, `budget`, `breathVO`, `headline` and the self-test fixtures |

### 5.5 Actor keys

The composer owns the names (brief §9.3 point 7: `actors = { vader, target, t1…t5 }`). The harness never hard-codes a composer-internal key. It reads `C.ActorKeys` if C7 exposes one, otherwise it uses the brief's names directly (⟂C7). Frame tables use the short keys `vd`, `tg` and `t1`…`t5`, and spec lists (`snaps`, `spins`, `slides`, `actors[...]`) are indexed by the brief's names.

### 5.6 Protected fingerprints and the shared scripts

Phase C step 0 measures every row below with the FNV-1a function of 323 (`h·2²⁴ + h·403`, exact in Luau doubles) and records the values in `06 Build log.md`. The same function runs after every slice and at the end.

Expected values where the vault has them, from the 323 log (final after pass 3, 2026-10-24):

| Module | Bytes | FNV-1a |
|---|---|---|
| SpiderChoreography323 | 99,607 | `532361ae` |
| SpiderStage323 | 12,796 | `9f57b9ab` |
| SpiderFX323U | 35,581 | `7470082d` |
| SpiderDirector323 | 22,861 | `b253fa42` |
| SpiderData323 | 7,626 | `4dd14882` |
| SpiderUltPreview323 | 20,976 | `57e0266a` |
| QA323 | 12,586 | `182cd4a9` |
| ActorsShim323 | 3,119 | `be9a9219` |
| UltimateService101 (2026-10-23) | 19,415 | `4ca129e9` |

A step-0 mismatch becomes the logged baseline (another agent, or Battle Beast's install, may have run first); a mismatch after a 324 slice is a QA-CON-05 failure.

- **Protected** (must not change): `UltimateService101`, `CinematicActors104`, `CinemaAudio264`, `CinemaPost132`, `GameClock150`, `Anim323`, `LocoPack322`, `LocomotionMotion178`, `CombatTiming324`, `HeroPower323`, `ServerScriptService.DarthVader` and Vader's Motion/Duel/kit modules, `VaderDirector120`, `VaderStage120`, `VaderChoreography120`, `VaderFX120`, `VaderDirector264`, `VaderStage264`, `VaderChoreography264`, `VaderFX264`, every 323 module and data child, and every Battle Beast 324 module (`Beast*324`, `QA324`, `ActorsShim324`, `BeastData324` and its children).
- **Edited** (backed up first as `UltimateBackups/<Name>_pre324y`): `UltimateConfig101`, `UltimateClient101`, `Cutscenes324`, `CinemaCues264`, `AssetStreaming310`. Each backup must equal its step-0 fingerprint (QA-REG-03).

**The shared-script check.** Battle Beast edits the same five scripts. For each, the probe removes our insertions by exact string (C7's `manifest.json`, ⟂C7); the remainder must equal the `_pre324y` backup byte for byte. That proves we changed only our lines and that every Battle Beast row present at backup time is intact. If Battle Beast edits after our backup, the remainder differs only by its declared block, which the lead checks against Battle Beast's manifest.

```lua
local function fnv(s) local h = 2166136261 for i = 1, #s do h = bit32.bxor(h, string.byte(s, i)) h = (bit32.lshift(h, 24) + h * 403) % 4294967296 end return #s, string.format("%08x", h) end
local function strip(src, inserts) -- inserts: exact strings from manifest.json, applied in reverse install order
	for i = #inserts, 1, -1 do
		local a, b = string.find(src, inserts[i], 1, true)
		if not a then return nil, "insertion " .. i .. " not found" end
		src = string.sub(src, 1, a - 1) .. string.sub(src, b + 1)
	end
	return src
end
```

### 5.7 The geometry oracle

323's oracle failed on box-hull MeshParts. Vader's hall is built from **Parts** (v120 builder), so raycasts see true geometry once the harness sets `CanQuery = true` on its stage parts. The rays still run first, because a builder offset error (the +3 y of H, a missed rib) would otherwise pass every geometry probe silently. Expected hits, in H:

| Ray | Expected first hit | From |
|---|---|---|
| down from (0, 13, 0) | y = 0.00 ± 0.05 (floor top) | brief §4.1 |
| up from (0, 1, 0) | y = 14.00 ± 0.05 at a point between ribs and light panels (⟂C7 gives a clear z), lower where a crossbeam sits (y 13.25) | brief §4.1, C1's crossbeams |
| +x from (0, 3, 9.0) | x = 8.00 ± 0.05 (inner wall, between ribs) | brief §4.1 |
| −x from (0, 3, 9.0) | x = −8.00 ± 0.05 | brief §4.1 |
| down from (−5.3, 6, 31.0) | y = 2.60 ± 0.05 (C1 top) | brief §4.2 |
| down from (5.3, 6, 26.0) | y = 2.40 ± 0.05 (C2 top) | brief §4.2 |
| +z from (0, 3, 35.0) | z = 43.0 ± 0.3 (door face) | brief §4.1 |
| down from (0, 13, 17.2) | the bulkhead sill, or y 0 if it has none (⟂C7 records which) | brief §4.2 |

If any ray misses, every query-based probe (QA-ANI-07/13, QA-CAM-04b, the occlusion parts of QA-CAM-05/10) reports **NOT RUN** and an analytic model runs instead: a box corridor (x ±8, y 0–14, z −36…43), the crates, ribs every 4 studs at G1's measured depth, the bulkhead slab at z 17.2.

## 6. Probe specifications

Each probe returns `{pass, value, limit, worst, n, note}` (or a table of such rows). The lead saves each result as `04 Characters and Pop Culture/SMASH Roster/Media/Darth Vader 324/11 QA reports/<date> <probe> s<scale> <window> <pattern>.json`. The code below is a specification sketch in Luau, written to the 323 style. It has been parsed by eye only and **has not run in Studio**. Helpers `geo`, `sdBox`, `tip`, `soleSet`, `keep`, `r3` and `EPS` are the QA323 helpers, unchanged; `Q.ndc` is Battle Beast's (its C8 §5.5).

### 6.1 The independent rate oracle

The probes never read the rate map from the spec they are testing:

```lua
local function S5(u) u = math.clamp(u, 0, 1) return u * u * u * (u * (6 * u - 15) + 10) end
function Q.rateOracle(t)
	if t < 12.85 then return 1
	elseif t < 13.00 then return 1 - 0.8 * S5((t - 12.85) / 0.15)
	elseif t < 13.70 then return 0.2
	elseif t < 13.90 then return 0.2 + 0.8 * S5((t - 13.70) / 0.20)
	end
	return 1
end
function Q.holdOracle(t) return (t >= 14.05 and t < 14.10) or (t >= 19.30 and t < 19.30 + 4 / 60) end
Q.HOLDS = { { 14.05, 3 }, { 19.30, 4 } }
Q.EDGES = { 12.85, 13.00, 13.70, 13.90, 14.05, 14.10, 19.30, 19.30 + 4 / 60 }
```

`rate` (QA-FPS-02) is Battle Beast's `Q.rate` with these oracles, the end 25.0 and the two offsets: τ = t − 0.75 on [14.10, 19.30) and τ = t − 0.816667 from 19.3667.

### 6.2 `stepsTau` (QA-ANI-01, -02, -03, -16, -19a)

The 323 `steps` loop, fed by the body clock and the seven-actor list (Q2):

```lua
function Q.stepsTau(ctx, o)
	local tctx = setmetatable({ pose = ctx.poseTau }, { __index = ctx })
	o.t0, o.t1 = o.t0 or 0, o.t1 or ctx.tauEnd
	o.actors = o.actors or ctx.actors
	o.exempt, o.accExempt = o.exemptTau, o.accExemptTau -- snaps and spins compared in tau (H22, H23)
	o.support = nil -- static hall
	return Q.steps(tctx, o)
end
```

It runs T60 over the whole τ span in the four windows, and T240 (7.5° per sample) over ±0.1 τ around every §8.3 event, both hold τ (13.35, 18.55), segment boundaries and snap edges. Output per actor: `f30, f45, f60, snap45, snapRun, root20, jitter, worst[5]`, plus `accVec`/`accSpeed` for QA-ANI-04.

**Why acceleration is counted in τ.** The leap travels 24.8 studs/τ-s along −z; the ramp in's peak slope (0.8 × 1.875 / 0.15 = 10 /s) makes it appear to decelerate at about 248 studs/s² in real time, a presentation effect, not body motion.

**The locked leap is consistent** (worked offline): from τ 12.75 to KC at 13.35, a ballistic root with gCine 60 rising 3.2 needs v₀ = (3.2 + 30 × 0.36) / 0.6 = 23.33 studs/τ-s, apex v₀² / 120 = 4.54, matching the brief's "apex ≈ 4.5", provided KC's y is height above the standing root (Conflict 5). The dead stop at K-01 is C3's declared snap and sits in the spec's `snaps` and QA-ANI-04's exemptions, never in a probe's literal list.

### 6.3 `holds` (QA-ANI-19b) and `stairs` (QA-ANI-19c)

```lua
-- nothing of any of the seven bodies moves inside a hold (real time, posed doubles, 240 Hz)
function Q.holds(ctx, o)
	local out = {}
	for _, h in o.holds or Q.HOLDS do
		local prev, move, turn, who = nil, 0, 0, nil
		for i = 0, h[2] * 4 - 1 do
			local F = ctx.frame(h[1] + (i + EPS) / 240)
			local cur = {}
			for _, k in { "vd", "tg", "t1", "t2", "t3", "t4", "t5" } do
				for _, p in F[k]:GetDescendants() do -- one double at a time, never the game
					if p:IsA("BasePart") then cur[p] = { p.CFrame, k } end
				end
			end
			if prev then
				for p, c in cur do
					local a = prev[p]
					if a then
						local m, g = (c[1].Position - a[1].Position).Magnitude, geo(a[1], c[1])
						if m > move or g > turn then who = c[2] .. "." .. p.Name end
						move, turn = math.max(move, m), math.max(turn, g)
					end
				end
			end
			prev = cur
		end
		out[("%.4f"):format(h[1])] = { pass = move <= 0.001 and turn <= 0.05, move = r3(move), turn = r3(turn), worst = who }
	end
	return out
end
```

`F.blade.grip` must not move inside a hold either; the blade **light's** flicker is excluded, since it runs on real t by design (FX-AURA-RIM).

`stairs` is Battle Beast's `Q.stairs` over 13.00–13.70 and seven actors. At rate 0.2 a joint moving 30°/τ-s still steps 0.1° per real frame, far above the 10⁻⁴ threshold; a τ-snapping evaluator shows four still frames and a jump, flagged on the second event per joint.

### 6.4 `contacts` (QA-ANI-10): the twelve rows

```lua
Q.CONTACTS = {
	-- K-01: the Force catch. No physical contact; the root frozen at KC, the fist clear of the blade and the palm.
	{ id = "K-01", kind = "catch", t0 = 14.05, t1 = 14.65, who = "tg", fist = "Right Arm", palm = { "vd", "Left Arm" },
		drift = 0.05, tremor = 0.03, bladeMin = 1.0, palmMin = 2.0, kc = "KC" }, -- tremor and the striking side: C3 (reread)
	-- D1..D5: built from spec.bolts by Q.bolts (6.5), counted here
	-- K-02: D3's rebound end on C2's top edge; the spark origin on the crate surface
	{ id = "K-02", kind = "surface", t = 8.05, point = "bolt:D3:end", surface = "C2", tol = 0.1 },
	-- K-03: T3's back on the ceiling, every frame 10.55-12.20
	{ id = "K-03", kind = "surface", t0 = 10.55, t1 = 12.20, who = "t3", part = "Torso", face = "back", plane = { "y", 14 }, gap = 0.1, pen = 0.05 },
	-- K-04: T4 into the +x wall, T5 into the -x wall
	{ id = "K-04a", kind = "surface", t = 12.05, t1 = 13.0, who = "t4", plane = { "x", 8 }, gap = 0.1, pen = 0.1 },
	{ id = "K-04b", kind = "surface", t = 12.10, t1 = 13.0, who = "t5", plane = { "x", -8 }, gap = 0.1, pen = 0.1 },
	-- K-05: the stroke; the blade's middle third on the chest witness, with the blade rows of 6.5
	{ id = "K-05", kind = "blade", t = 19.30, hold = 4, on = { "tg", "Torso" }, pt = Vector3.new(0, 0.4, -0.5), tol = 0.2, depth = 0.25 },
	-- K-06: the landing at TL, back and hip, then the declared skid (QA-ANI-06)
	{ id = "K-06", kind = "surface", t = 15.00, t1 = 15.35, who = "tg", parts = { "Torso", "Left Leg", "Right Leg" }, plane = { "y", 0 }, gap = 0.1, pen = 0.1, near = "TL", nearTol = 1.0 },
}
```

| Kind | Measured on every frame of its window | Passes when |
|---|---|---|
| `catch` | `drift` = \|root(t) − root(14.05)\| in H; `bladeGap` = striking fist tip to the nearest blade point; `palmGap` = fist tip to `tip(Left Arm)`; `kcErr` = \|root(14.05) − KC(s)\|, KC(s) being C3's per-scale point (⟂C3) | drift ≤ 0.05 + C3's tremor; bladeGap ≥ 1.0; palmGap ≥ 2.0; kcErr ≤ 0.6 (brief F ± 0.6), on every frame |
| `surface` | witness corners (a named face, or the lowest corners of named parts) against the plane: `gap` at the contact frame, `pen` = deepest corner beyond the plane in the window; `point` rows check a bolt end and its FX burst origin (`FX:Handles()`, ⟂C7) against the oracle's crate face | gap and pen within the row's limits |
| `blade` | `Q.blade` (6.5): gap, holdDrift, depth, pierce | all four |

Each contact also reports its gap in 1080p pixels through the shot camera (gap ÷ (2 · d · tan(vfov/2)) × 1080, 323 L02-0123); a pass in studs with a visible pixel gap goes to visual review.

### 6.5 `blade` (QA-ANI-12 blade rows, K-05) and `bolts` (D1–D5)

The blade is evaluated from the hilt every frame (brief §9.3 point 8). `C.Blade(τ)` (⟂C7) returns the grip CFrame, the unit blade axis and the lit length L·on. The probe uses the brief's segment: from 0.6 studs along the axis past the grip origin, to the tip.

```lua
local function bladeSeg(F)
	local b = F.blade
	if not b or b.len <= 0.6 then return nil end
	local o = b.grip.Position
	return o + b.axis * 0.6, o + b.axis * b.len
end
local function segDist(p, a, c) -- point to segment
	local ab = c - a
	local u = math.clamp((p - a):Dot(ab) / ab:Dot(ab), 0, 1)
	return (p - (a + ab * u)).Magnitude, u
end
local function deepest(a, c, part) -- largest depth of any blade point inside the part box (> 0 is inside)
	local n, d = math.max(2, math.ceil((c - a).Magnitude / 0.05)), -1e9
	for i = 0, n do d = math.max(d, -sdBox(a:Lerp(c, i / n), part.CFrame, part.Size / 2)) end
	return d
end
local function pierces(a, c, part, toward) -- the segment leaves the box through a face that looks away from Vader
	local p, q, h = part.CFrame:PointToObjectSpace(a), part.CFrame:PointToObjectSpace(c), part.Size / 2
	local d, t0, t1, exitN = q - p, 0, 1, nil
	for _, ax in { "X", "Y", "Z" } do
		local s = d[ax]
		if math.abs(s) < 1e-9 then
			if math.abs(p[ax]) > h[ax] then return false end
		else
			local ta, tb, sa, sb = (-h[ax] - p[ax]) / s, (h[ax] - p[ax]) / s, -1, 1
			if ta > tb then ta, tb, sa, sb = tb, ta, sb, sa end
			if ta > t0 then t0 = ta end
			if tb < t1 then t1, exitN = tb, Vector3.FromAxis(Enum.Axis[ax]) * sb end
			if t0 > t1 then return false end
		end
	end
	if not exitN or t1 >= 1 or t0 <= 0 then return false end -- starts or ends inside: that is depth, not a pierce
	return part.CFrame:VectorToWorldSpace(exitN):Dot(toward) < -0.5
end

-- QA-ANI-12 blade rows on R60 over the lit window, plus K on K-05
function Q.blade(ctx, o)
	local out = { own = 0, ownWorst = {}, foe = 0, foeWorst = {}, troopers = 0 }
	local own = ctx.ownParts() -- Vader's six R6 parts plus his cape parts (C7 names them), never the hilt
	for i = math.ceil(4.30 * 60), math.floor(22.95 * 60) do
		local t = (i + EPS) / 60
		local F = ctx.frame(t)
		local a, c = bladeSeg(F)
		if a then
			for _, part in own(F.vd) do
				local d = part:GetAttribute("QA324VCape") and ctx.capeHit(a, c, part) or deepest(a, c, part)
				if d > 0 then out.own += 1; keep(out.ownWorst, { r3(d), r3(t), part.Name }, 5) end
			end
			local strike = t >= 19.30 - 2 / 60 and t < 19.3667 + 2 / 60
			for _, part in F.tg:GetChildren() do
				if part:IsA("BasePart") and not strike then
					local d = deepest(a, c, part)
					if d > 0 then out.foe += 1; keep(out.foeWorst, { r3(d), r3(t), part.Name }, 5) end
				end
			end
			for _, k in { "t1", "t2", "t3", "t4", "t5" } do
				for _, part in F[k]:GetChildren() do
					if part:IsA("BasePart") and deepest(a, c, part) > 0 then out.troopers += 1 end
				end
			end
		end
	end
	-- K-05: gap, hold drift, depth and pierce over c - 0.1 ... c + 0.5 (240 Hz)
	local k, F0 = { depth = -1e9, pierce = 0 }, ctx.frame(19.30 + EPS / 240)
	local a0, c0 = bladeSeg(F0)
	local torso = F0.tg:FindFirstChild("Torso")
	local w = torso.CFrame:PointToWorldSpace(Vector3.new(0, 0.4, -0.5) * (torso.Size.Y / 2))
	local ab = c0 - a0
	k.gap = r3(segDist(w, a0 + ab / 3, a0 + ab * 2 / 3)) -- the middle third
	k.holdDrift = 0
	for j = 1, 15 do
		local Fj = ctx.frame(19.30 + (j + EPS) / 240)
		k.holdDrift = math.max(k.holdDrift, (Fj.blade.grip.Position - F0.blade.grip.Position).Magnitude)
	end
	for j = -24, 120 do
		local Fj = ctx.frame(19.30 + (j + EPS) / 240)
		local a, c = bladeSeg(Fj)
		if a then
			local toward = (Fj.vd.Torso.Position - Fj.tg.Torso.Position).Unit
			for _, part in Fj.tg:GetChildren() do
				if part:IsA("BasePart") then
					k.depth = math.max(k.depth, deepest(a, c, part))
					if pierces(a, c, part, toward) then k.pierce += 1 end
				end
			end
		end
	end
	k.depth = r3(k.depth)
	k.pass = k.gap <= 0.2 and k.holdDrift <= 0.01 and k.depth <= 0.25 and k.pierce == 0
	out.K05 = k
	out.pass = out.own == 0 and out.foe == 0 and out.troopers == 0 and k.pass
	return out
end
```

Notes:
- The torso witness scales with the torso's half height (323 convention).
- **Depth and pierce are different failures.** Across the chest 0.2 under the front face: depth 0.2, no pierce. Straight through a 1-stud torso: depth 0.5, pierce. Clipping a guarding forearm and leaving its far face: small depth, pierce, which is exactly the "exits the far side" reading the brief forbids.
- **The cape** is a mesh, so `ctx.capeHit` raycasts along the segment against the **double's** cape clone with `CanQuery` and `PreciseConvexDecomposition` set (Edit, harness only); a hit counts as depth 0.01. The hidden costume saber is not in `own`.
- The 0.6 start offset keeps the grip out of the test; a wind-up blade drawn back through his own arm or head is what the own-body row exists to catch.

**`bolts`.** The probe reads `spec.bolts` (brief §9.3 point 9, ⟂C3) and builds each head as P(τ) = from + dir · speed · (τ − fireτ), independent of the FX:

| Check | Rule |
|---|---|
| Muzzle | at fireτ the bolt's `from` is within 0.15 of the muzzle witness of the firing trooper's posed blaster (C3 names the witness) |
| Intercept (D1–D5) | at deflectτ the head is within **0.15** of the blade segment (`segDist`, the brief's hilt + 0.6 … tip), and the row's `deflect point` is within 0.15 of the head |
| Hand-over | the outgoing bolt starts at the deflect point (≤ 0.01) at the same τ, along `outDir` |
| Clean approach | before deflectτ the head never comes within 0.3 of any part of Vader, the opponent or a trooper |
| Passing bolts | an undeflected bolt keeps ≥ 0.5 from every part of Vader's body for its whole flight, and its end point lies on a set surface within 0.1 (oracle ray along its path) |
| Rebound (K-02) | D3's outgoing end lies within 0.1 of C2's top face, and the K-02 spark origin is within 0.1 of that end |
| FX follows the table | where `FX:Handles()` exposes bolt beams (⟂C7), the rendered head is within 0.1 of P(τ) at three checkpoints per bolt |
| Timing | deflectτ equals D1–D5's §8.3 times (6.95, 7.30, 7.90, 9.15, 9.55; τ = t here) within one frame |

A D row passes when its intercept, hand-over and clean approach pass; with K-02 they are 6 of the 12 headline contacts.

### 6.6 `gore` (QA-VFX-07)

The blade, strobes and bolts are red by design, so Battle Beast's global "no red" would fail the whole film. The rule is keyed to **bodies**, as the brief words it:

```lua
local function band(c)
	local h, s, v = c:ToHSV()
	h *= 360
	return (h >= 340 or h < 20) and s >= 0.35 and v >= 0.15, h, s, v
end
function Q.gore(ctx, o)
	local out, bad = { flagged = {}, sparks = {}, skins = {} }, 0
	local bodies = function(F) return { F.vd, F.tg, F.t1, F.t2, F.t3, F.t4, F.t5 } end
	local skins0 = ctx.skinCount() -- Decal, Texture and SurfaceAppearance counts per double at setup
	ctx.run({ 1 / 60 }, o.t0 or 4.0, o.t1 or 25.0, function(t)
		local F = ctx.frameNoPose and ctx.frameNoPose(t) or ctx.frame(t)
		for _, e in ctx.fxEmitters() do -- ParticleEmitters under the FX folder and on the doubles
			if e.Enabled and e.Rate > 0 or ctx.burstAt(e, t) then
				local org = ctx.origin(e)
				local near = ctx.nearBody(org, bodies(F), 1.0)
				if near then
					for _, c in seqColours(e.Color) do
						if band(c) then bad += 1; keep(out.flagged, { 1, r3(t), e:GetFullName() }, 16) break end
					end
				end
				if near and e.Acceleration.Y < -1 then
					for _, c in seqColours(e.Color) do if band(c) then bad += 1 break end end
				end
			end
		end
		for _, e in ctx.fxByRole("FX-STROKE.sparks") do -- C4's role tags (FX:Handles, C7)
			for _, c in seqColours(e.Color) do
				local h, s, v = c:ToHSV()
				if v >= 0.30 and s >= 0.35 and (h * 360 < 20 or h * 360 > 50) then
					bad += 1; keep(out.sparks, { r3(h * 360), r3(t), e.Name }, 8)
				end
			end
		end
	end)
	local skins1 = ctx.skinCount()
	for k, n in skins1 do if n ~= skins0[k] then bad += 1; table.insert(out.skins, k) end end
	out.pass = bad == 0
	return out
end
```

`seqColours` is Battle Beast's: the keypoints plus nine interpolated points between each pair. Calibration values:

| Colour | Hue | Saturation / value | Verdict |
|---|---|---|---|
| blade (255, 40, 34) | 1.6° | 0.87 / 1.00 | flagged near a body, so the blade must never be a particle at a body; it is a Beam, which the row ignores |
| orange-yellow spark (255, 170, 60) | 33.8° | 0.76 / 1.00 | passes (c) |
| hot ember (255, 110, 40) | 19.5° | 0.84 / 1.00 | **fails (c)** by 0.5°; C4 keeps embers at hue ≥ 20° |
| near-black haze (24, 18, 20) | 340° | 0.25 / 0.09 | passes: saturation and value are under the band |
| dark-red haze (40, 10, 10) | 0° | 0.75 / 0.16 | flagged near a body, because the haze must take its red from LightInfluence, not from its own colour |

The Play half covers flipbook pixels and LightInfluence tint: on effects-on and effects-off (`VaderQA324FX = false`) recordings of the same run, red pixels (hue [340°, 20°), saturation ≥ 0.35, value ≥ 0.30) inside the opponent's projected box (from `export`) may rise by ≤ 0.5 % of the picture in 1158–1210. The blade lies over the body at contact, so QA-VIS still signs it off by eye: sparks, light, a body knocked down, never a wound.

### 6.7 `clash` (QA-CAM-10)

The letterboxed picture spans NDC y ∈ [−0.8, 0.8]. The thirds lines are at x = ±1/3 and y = ±0.2667. The probe uses the shot's own vertical FOV and a declared aspect, never the monitor.

```lua
local TX, TY, TOL = 1 / 3, 0.8 / 3, 0.05
local ASPECTS = { { "16:9", 16 / 9, true }, { "4:3", 4 / 3 }, { "21:9", 21 / 9 }, { "19.5:9", 19.5 / 9 } }
function Q.clash(ctx, o)
	local out, fails = { rows = {} }, 0
	for _, i in o.frames or { 842, 843, 844, 845 } do
		local t = (i + EPS) / 60
		local F = ctx.frame(t)
		local cf, fov = F.cam, F.fov
		local helm, palm = F.vd:FindFirstChild("Head").Position, tip(F.vd:FindFirstChild("Left Arm"))
		local foe = F.tg:FindFirstChild("Torso").Position
		local a, c = bladeSeg(F)
		local row = { f = i }
		for _, asp in ASPECTS do
			local hx, hy = Q.ndc(cf, fov, asp[2], helm)
			local px, py = Q.ndc(cf, fov, asp[2], palm)
			local fx, fy = Q.ndc(cf, fov, asp[2], foe)
			local inPic, n = 0, 12
			for k = 0, n do
				local x, y = Q.ndc(cf, fov, asp[2], a:Lerp(c, k / n))
				if x and math.abs(x) <= 1 and math.abs(y) <= 0.8 and not ctx.blocked(cf.Position, a:Lerp(c, k / n), { F.vd, F.tg }, 0.05) then inPic += 1 end
			end
			local mx = Q.ndc(cf, fov, asp[2], (a + c) / 2)
			local ok = hx and px and fx and mx
				and fx >= TX - TOL and fy >= TY - TOL and fy <= 0.70 -- the foe's torso: upper-right cell, inside the picture
				and hx <= TOL and px <= TOL and hy >= -0.70 and py >= -0.70 -- helmet and palm: left half, inside
				and mx > hx and mx < fx and inPic / (n + 1) >= 0.7 -- the blade between them, mostly visible
			row[asp[1]] = { ok = ok, helm = { hx, hy }, palm = { px, py }, foe = { fx, fy }, blade = r3(inPic / (n + 1)) }
			if asp[3] and not ok then fails += 1 end
		end
		row.palmOccluded = ctx.blocked(cf.Position, palm, { F.vd, F.tg }, 0.1, { [F.vd:FindFirstChild("Left Arm")] = true })
			or ctx.setBlocked(cf.Position, palm)
		if row.palmOccluded then fails += 1 end
		table.insert(out.rows, row)
	end
	out.pass = fails == 0
	return out
end
```

16:9 binds; other aspects are reported. Frames 843–845 are the hold: S08's real-clock lens keeps orbiting while the bodies are frozen, so the composition must survive all three.

**Worked check on nominal values** (`clash.py`: helmet 4.5 above the floor at VB, palm about (1.0, 4.2, 15.6), the foe's torso 3·s above KC, a nominal V_CATCH blade). A fixed lens (−6.0, 2.0, 15.0) at vertical FOV 45 aimed at a fixed point passes the cell test at 1.0–2.0, but at 2.0 the foe's torso reaches y ≈ 1.0, out of the picture, and at 0.8 it sits at y 0.16, under the cell line (0.217). Aiming at the helmet–torso midpoint keeps the 2.0 torso in the picture but drops the palm below it (y −0.88), still fails 0.8 and 1.0 on height, and pulling back far enough crosses the camera-safe x = −7.4. **No single fixed lens passes all five scales**; aim and FOV must be solved per scale at bind (Conflict 3). Illustrative only: C1 owns the lens, C2/C3 the bodies.

### 6.8 `ignition` (QA-CAM-11)

On R60 frames 258–270, while the blade is lit:

1. **Position (gate).** The lit midpoint's NDC is inside the centre cell (|x| ≤ 1/3, |y| ≤ 0.2667) at 16:9; from frame 269 (fully grown) the whole lit segment is, with 0.05 tolerance.
2. **Brightness, Edit proxy (reported).** Among enabled Lights projecting into the picture unblocked, the blade light has the largest `Brightness × (1 − distance/Range)` at the lens, and no visible Neon part in the picture has a higher luminance than the blade core (≤ (255, 200, 195), C4). The strobe heads are the expected competitors.
3. **Brightness, Play (gate).** The 0.1 % brightest pixels of each recorded frame form a cluster whose centroid lies inside the blade's projected box (from `export`, widened by 2 % of the width). The Edit viewport does not render reliably, so this needs the owner's recording.

### 6.9 `direction` (QA-CAM-06)

Battle Beast's probe, re-based on the corridor:

```lua
function Q.direction(ctx, o)
	local out, bad = { worst = {}, axisFrames = {} }, 0
	for i = 18, 1457 do
		local t = (i + EPS) / 60
		local cf, fov, shot = ctx.camera(t)
		local h = Vector3.new(cf.LookVector.X, 0, cf.LookVector.Z)
		if h.Magnitude > 1e-3 then
			local lateral = math.abs(h.Unit.X) > 0.5 -- more than 30 deg off the corridor axis
			local lens = ctx.hall:PointToObjectSpace(cf.Position)
			if not lateral then
				if not ({ S01 = 1, S02 = 1, S10a = 1, S12 = 1 })[tostring(shot)] then out.axisFrames[tostring(shot)] = (out.axisFrames[tostring(shot)] or 0) + 1 end
			else
				if lens.X > 0.5 then bad += 1; keep(out.worst, { r3(lens.X), r3(t), "lateral lens on +x" }, 8) end
				local R, tau = cf.RightVector, ctx.C.Tau(t)
				for _, row in ctx.travellers(tau) do -- {who, velocity (world, per tau-second), want = +1 or -1, point}
					local x, y = Q.ndc(cf, fov, 16 / 9, row.point)
					if row.velocity.Magnitude > 2 and x and math.abs(x) <= 1 and math.abs(y) <= 0.8 then
						local s = row.velocity.Unit:Dot(R)
						if s * row.want < -0.17 then bad += 1; keep(out.worst, { r3(math.abs(s)), r3(t), row.who }, 8) end
					end
				end
			end
		end
	end
	out.pass = bad == 0
	return out
end
```

`ctx.travellers(τ)` gives `want = +1` (left → right) to Vader walking and to the opponent from the throw (13.90) to the landing (14.25), and `want = −1` to every bolt before its deflection and the opponent from the charge (12.25) to the catch (13.35). A lens on −x looking +x has right vector +z, so travel along +z reads left → right (brief §4.1). Deflected bolts and the trooper flights are reported only. The vault's CAMERA-04 cut rule is also evaluated: where both principals are in frame on both sides of a cut, their left-right order must not flip.

### 6.10 `strike` (QA-ANI-09) and `onset` (QA-ANI-18)

`strike` reads Vader's Right Shoulder and root pitch on T60: anticipation (the wind-up run ending at strokeStart, authored 0.7333 s) ≥ 0.15 s; strike (consecutive τ-frames ≥ 4° ending at contact) 4–8 frames, authored 7; hold (6.5's drift); recovery within 10° of the planned end pose 0.2–0.5 s after the hold (brief: 19.80). The push and the flick report the same phases. `onset` is 323's algorithm on T60 for each QA-ANI-18 cause; the palm-peak cause is computed (greatest Left Shoulder angular speed in [10.30, 10.55] for the pin, [11.55, 11.80] for the push), never typed in.

### 6.11 `ballistic` (QA-ANI-14)

Battle Beast's least-squares fit per H axis on T240, τ centred on each segment; declared drag (the throw) is fitted as declared and the residual gated.

| Segment | τ window | Kind |
|---|---|---|
| The opponent's leap | 12.75 → 13.35 (the root; K-01 ends it) | ballistic, g 60; worked check in 6.2 |
| The throw | 13.90 → 14.25 | ballistic with C3's declared drag |
| T4 and T5 push flights | 11.80 → 12.05 / 12.10 | ballistic (⟂C3) |
| T3's lift | 10.30 → 10.55 | C3's eased arc: reported against C3's curve, not gated as ballistic |
| Each bolt | fireτ → deflectτ or end | straight line, residual ≤ 0.01, constant speed ± 1 % |

A per-scale correction ramped inside the leap fails here; C3/C7 solve at bind as a constant offset, a change of v₀ or of the take-off point within its F tolerance (Battle Beast C8 §5.6).

### 6.12 `killswitch` (QA-LIF-07)

The staged `UltimateClient101` keeps the first director **module** of `V132N[hero]` that loads (lines 80–89) and calls `new(payload)` once (lines 1022–1026); a `nil` return leaves `s.director = nil` and no cutscene plays. Brief §9.7's fall-through would therefore show nothing, not v264. 323 solved this with a delegate (`SpiderDirector323.new` returns `Fallback319(payload)` when `profile.Duration ~= DURATION`, lines 6, 118–136); the test assumes C7 does the same (Conflict 1):

```lua
function handlers.killswitch()
	local SC = RS.SpiderCombat
	local backup = SS.UltimateBackups:FindFirstChild("UltimateConfig101_pre324y")
	assert(backup, "no _pre324y backup")
	local cfg = SC.UltimateConfig101:Clone()
	cfg:SetAttribute("Vader324", false)
	local now, before = require(cfg).ForHero("DarthVader"), require(backup:Clone()).ForHero("DarthVader")
	local same, diffs = QA.deepEqual(now, before, { RealToAuthored = { -1, 32.0, 50 }, AuthoredToReal = { -1, 32.0, 50 } })
	setup({ config = "real", killSwitch = true, stub264 = true })
	local delegated = _G.QA324V_264 == S.payload.id and S.dir.stub == true
	for t = 0, 1, 1 / 60 do step(t, 1 / 60) end
	local mine = 0
	for _, c in workspace:GetChildren() do if c.Name:match("^Vader.-324") then mine += 1 end end
	_G.QA324V_264 = nil
	return { sameProfile = same, diffs = diffs, name = now.Name, duration = now.Duration, damageAt = now.DamageAt,
		delegated = delegated, ourInstances = mine, pass = same and delegated and mine == 0 }
end
```

Profile functions are compared by their outputs. The staged copy predicts "DARK LORD", 40 / 32.0; step 0 re-reads the live values. Requirements on C7 (⟂C7): the `-- 324y` block reads `script:GetAttribute("Vader324")`; `VaderDirector324.new` delegates to `require(VaderDirector264).new(payload)` when Duration ≠ 25.0, before building anything; the same delegate runs when strict validation and the §9.7 minimal version both fail. Play session D confirms v264 itself.

### 6.13 `aura` (QA-VFX-08) and the flicker

On every R60 frame from 198 (3.30) to 1500:

| Check | Rule |
|---|---|
| Vader in frame | his Head or Torso projects inside \|x\| ≤ 1, \|y\| ≤ 0.8 (q.Z < 0), unblocked by the set |
| Haze alive and in view | at least one `FX-AURA-HAZE` emitter (`FX:Handles()`, ⟂C7) is `Enabled` with `Rate > 0`, its origin inside the frustum or within 2 studs of an in-frame Vader part; this includes S02 before the ignition, where the haze is lit only by the strobes |
| Blade light alive | while `F.blade.on ≥ 0.99` (frames 269–1368), its PointLight `Enabled` with `Brightness > 0` |
| Absent from 22.95 (frame 1377) | blade light off; every `FX-AURA-*` emitter at `Rate = 0` or disabled except C4's `residual` haze; live particles may fade |
| Flicker (FX-AURA-RIM), R240 over 6.40–10.20 and 15.60–18.40 | max \|B − m\| / m in [0.06, 0.15] (m = the 0.5 s mean of the light's Brightness); local maxima per second in 6.5–11.5; a seeded function of real t (QA-FPS-01 confirms) |

The output gives the first failing frame per shot. GRADE-PRESSURE (the −0.02 exhale dip) and CAM-PRESSURE (FOV narrowing 2–4 % per shot) are reported, not gated.

### 6.14 `budget` (QA-VFX-04) and `timescale` (QA-VFX-09)

The particle model is Battle Beast's (its C8 §5.12), with this cut's slow rate of 0.2:
- `liveWorst(t)` = Σ over enabled emitters of `Rate · Lifetime.Max / max(TimeScale, 0.05)`, plus the bursts fired in the window `Lifetime.Max / TimeScale` (burst log from `FX:Stats()`, ⟂C7);
- `liveScaled(t)` = the same with `Rate · TimeScale` in the first term.

The gate is `liveWorst` ≤ 600 until a recorded Play check shows the engine slows emission, then `liveScaled`, logged (Battle Beast R-18). Every R60 frame: enabled Lights in the roots ≤ 8; under the FX folder ≤ 3, each Brightness ≤ 2; `Shadows = true` on the door spill only. Low or ReducedFlashes: both estimates ≤ 0.5 × default (±10 %), no FX impact light, each lamp's Brightness swing ≤ 0.5 × default ("calm the strobes", brief §9.8).

`timescale`: every emitter tagged `Clock324V = "tau"` (⟂C4/C7) has `TimeScale = clamp(Q.rateOracle(t), 0.05, 1)` ± 0.01, 0.05 in holds; `"real"` emitters (haze, strobe dust, spill motes, per C4) stay at 1.

### 6.15 `fps` (QA-FPS-01, QA-VFX-03)

This is the 323 comparator, run with a fresh setup per pattern and per window. The patterns are:

| Pattern | Steps |
|---|---|
| `30` | {1/30} |
| `60` | {1/60} |
| `144` | {1/144} |
| `irregular` | {1/30, 1/144} alternating |
| `hitch` | 60 Hz with one 0.25 s step from 19.20 to 19.45, which skips the stroke's last frames, the whole K-05 hold and the damage frame |
| `hitchSlow` | 60 Hz with one 0.25 s step from 13.20 to 13.45, inside the full slow window |
| `hitchCatch` | 60 Hz with one 0.25 s step from 14.00 to 14.25, which skips the K-01 hold and the cut to S09 |

At every k/6 s checkpoint and H19 MARK, the Q7 snapshot (lights, emitters, beams, Gui, grade, DOF, bed volumes, blade attachments, bolt heads, rendered camera) is compared with the 60 Hz run. Pass: camera within 0.001 and FOV equal; numbers within 10 % (floor 0.02); text equal; the same one-shots fired. Hitches may skip cues and bursts more than 0.25 s late and the latched flash (listed, not failed); after `hitch` the camera shows S11 with no replay and FX-STROKE fires once late or is listed as skipped (⟂C7); after `hitchCatch` the camera shows S09 with the opponent at τ 13.50. The opening fade after readiness is a declared exception (323 pass 1).

### 6.16 `breathVO` (QA-AUD-05)

```lua
function Q.breathVO(q) -- q = require(clone of CinemaCues264).Q.Vader324 (C5's table)
	local B, V, hits = {}, {}, {}
	for _, c in q.cues or {} do
		if c.tag == "breath" or tostring(c.name):match("[Bb]reath") then table.insert(B, { c.at, c.at + (c.len or c.length or 0), c.name }) end
	end
	for _, v in q.vo or {} do table.insert(V, { v.at - 0.10, v.at + (v.len or v.length) + 0.10, v.attr or v.id }) end
	for _, b in B do
		if b[2] <= b[1] then table.insert(hits, { "breath without a length", b[3] }) end
		for _, v in V do if b[1] < v[2] and v[1] < b[2] then table.insert(hits, { b[3], v[3], b[1], v[1] }) end end
	end
	return { pass = #hits == 0, breaths = #B, lines = #V, overlaps = hits }
end
```

Field names follow C5's schema; C5 tags breath cues `breath` with a length (⟂C5). The runtime half runs once with `audio = true`: a frame where a breath Sound and a VO Sound under `SoundService.CinemaAudio264` both play fails. With no voice line the probe passes trivially and says so. The rhythm (in 1.2 s, out 1.6 s) is reported as onsets and intervals.

### 6.17 Settings (QA-ACC)

Player attributes from the lobby Settings page, set on the mock player in Edit:

| ID | Setting | Pass |
|---|---|---|
| QA-ACC-01 | `ReducedFlashes = true` | no flash frame at 14.05 or 19.30 (vignette pulses instead); shake × 0.4; particle estimates ≈ 0.5 × (± 10 %); no FX impact light; strobe amplitude ≤ 0.5 × default |
| QA-ACC-02 | `HitFlash = false` | flash replaced by the vignette pulse; shake unchanged |
| QA-ACC-03 | `CameraShake = false` | zero shake, zero FOV punch, zero CAM-PRESSURE drift (QA-CAM-08); the push-ins, the breath dolly, the FOV narrowing and the S08 orbit stay, because they are path |
| QA-ACC-04 | `GuiService.ReducedMotionEnabled` (Play only; Edit stubs it through the flag table) | as ACC-03 |
| QA-ACC-05 | `Subtitles = false` | no subtitle ever; the voice line, if C5 places one, still plays |
| QA-ACC-06 | `EffectsQuality = "Low"`, and in Play Graphics Quality ≤ 3 | halved emissions, no FX impact light, calm strobes; the aura still passes QA-VFX-08 (presence, at lower density) |
| QA-ACC-07 | viewport shape | QA-CAM-05, -10 and -11 rows at 16:9, 4:3, 21:9 and 19.5:9 |
| QA-ACC-08 | game volume muted | no error; captions keep their timing |

### 6.18 `headline`

`headline` reads only the JSON of one 6.19 run: P from `stepsTau` `f30`, p/q from `plants`, c from `contacts` + `blade` + `bolts`, a/b/k/d from `camera` and `direction`, plus the clash and ignition verdicts. When any window or scale is absent it prints "MISSING <probe> s<scale> <window>" instead of the line, so a partial run cannot look clean.

### 6.19 The per-scale matrix (build step "full QA")

Five atomic calls per opponent scale (0.8, 1.0, 1.3, 1.6, 2.0 gating; 2.3, 2.65 reported), each beginning `setup {targetScale = s, config = "real"}`:

| Call | Probes |
|---|---|
| 1. W1 + W2 motion | `validate`, `stepsTau` τ 0–12.60, `plants` 0–12.60, `feet`, `onset` (pin, push, D3) |
| 2. W3 clash | `stepsTau` τ 12.60–14.85, `holds` (K-01), `stairs`, `contacts {K-01}`, `ballistic` (leap, throw), `clash`, `origins` (FX-CATCH) |
| 3. W4 stroke | `stepsTau` τ 14.85–24.1833, `holds` (K-05), `plants` 15.60–25.0, `contacts {K-05, K-06}`, `blade`, `strike`, `onset` (K-05), `origins` (FX-STROKE) |
| 4. Bolts and troopers (1.0 and 2.0 only; scale-independent) | `bolts`, `contacts {K-02, K-03, K-04a, K-04b}`, `ballistic` (T4/T5, bolts), `overlap` W2 |
| 5. Camera | `camera`, `direction`, `framing`, `clearance` 240 Hz in W3–W4 (W1–W2 at 1.0 only) |
| Once at 1.0 | costume extremes (caped, bulky armour, weapon in hand; the lead picks roster heroes): `overlap`, `contacts {K-01, K-05}`, `blade`, `clash`, prop overlaps reported, never hidden; if G1's sV ≠ 1.0, one run at `casterScale = 1.0`, reported |

The build-log table copies the 323 pass-3 layout: per scale, pops per actor (snap45), plants p/q, the twelve contact verdicts (K-01 drift, worst D miss, K-05 gap and depth), hold motion, stairs, clash.

## 7. Known-good and known-bad controls

v264 cannot be hosted in a session (an older cut hung Studio in 323), so every probe runs on synthetic fixtures through `{ "selftest", { names = {...} } }`: a fake `ctx` returning analytic CFrames and fake parts (`CFrame`, `Size`, `Name`, `FindFirstChild`), with any real Instances (emitters, Lights, Sounds) created and destroyed in the same call. The selftest runs once per Phase C slice before its green results are trusted; a probe whose bad control passes is broken, and its results in that slice are void.

| Probe | Known-bad control: must report FAIL with | Known-good control: must report PASS with |
|---|---|---|
| `stepsTau` | a Right Shoulder rotor of 40°/τ-frame over τ 12.95–13.05 (inside the slow window): `f30 = 6`. The same fixture through R60 `steps` over real 13.05–13.55 (8° per real frame) reports `f30 = 0`, the blindness QA-ANI-19 exists to remove | a 20°/τ-frame rotor: `f30 = 0`, `jitter = 0`; with one 40° out-and-back pop: `f30 = 2`, `jitter = 1` |
| `steps` (seven actors) | the same 40° pop placed on `t4` only: the headline's P = 1 and names `t4` | all seven at 20°/frame: P = 0 |
| `holds` | a breath layer driven by real t (2° amplitude, 0.36 Hz): about 0.019° per 240 Hz sample, which is under 0.05°, so it **passes** and shows the probe's floor; at 3 Hz it reaches about 0.16° and fails | the shipped spec: move 0, turn 0 |
| `stairs` | τ evaluated as floor(τ·60)/60: every moving joint shows four still frames and a jump, about 8 events per joint over 13.00–13.70 | continuous τ: no events |
| `rate` | linear ramps instead of smootherstep (at a quarter of the ramp in, rate 0.80 instead of 0.917); separately, a 323-style 0.6 s catch-up after each hold | the shipped `C.Tau`: 0 bad samples |
| `contacts` K-01 | the root keyed to drift 0.08 over 14.05–14.65 with tremor 0.03 declared; separately, the fist 0.9 from the blade | root frozen, fist 1.4 from the blade and 2.3 from the palm |
| `contacts` surface | T3's back corner 0.08 above y 14 (inside the ceiling) at 11.0; T4's hand 0.15 past x 8 | back 0.04 under the ceiling, hand 0.05 short of the wall |
| `blade` own | the wind-up blade drawn back through his own Head box by 0.1 at 18.9; a cape raycast hit | blade held clear by 0.2 |
| `blade` foe | a 0.1 touch on the opponent's Right Arm at 17.0 (outside the strike window) | no touch until 19.30 − 2 f |
| `blade` K-05 | the blade straight through the torso (depth 0.5, pierce 1); the blade across the guarding forearm leaving its far face (depth 0.12, pierce 1); the middle third 0.3 off the witness | the blade laid across the chest 0.15 under the front face: depth 0.15, pierce 0, gap 0.05 |
| `bolts` | D2's head 0.25 from the blade at its frame; an undeflected bolt passing 0.3 from Vader's Torso; D3's rebound end 0.2 above C2 | heads on the segment at 0.05, passes at ≥ 0.8, the rebound end on the face |
| `clash` | the shipped fixture with the opponent's torso at NDC (0.31, 0.05) (the 0.8 case of 6.7); a blocker part between the lens and the palm | torso (0.44, 0.33), helmet (−0.56, −0.01), palm (−0.10, −0.28), blade between them |
| `ignition` | the blade midpoint at x 0.40; a Neon strobe head brighter than the core in the picture | midpoint (0.02, −0.05); the strobe dimmer |
| `direction` | a lateral lens at H (+6, 3, 12) looking −x during S05; Vader walking right → left on a −x lens (the lens on the wrong side of the line) | the shipped camera |
| `gore` | an emitter (150, 20, 20) at the opponent's chest at 19.31; spark keypoints at hue 15°; a Decal added to the target double | sparks (255, 170, 60); haze (24, 18, 20); no new skins |
| `aura` | haze emitters disabled during S05; the blade light left on at 23.2 | the shipped FX |
| `flicker` | a constant blade light (deviation 0); a 30 Hz flicker | ±12 % at 9 Hz |
| `breathVO` | a breath cue at 5.0 for 1.2 s against a line at 5.6 | the breath moved to 7.0 |
| `budget` | an emitter with Rate 40 and Lifetime 2 at TimeScale 0.2: `liveWorst` 400, plus a second one: 800 > 600; nine enabled lights | Rate 4: 40 |
| `timescale` | a body-clock emitter left at TimeScale 1 at real 13.3 | the shipped FX: clamp(rate) ± 0.01 |
| `killswitch` | a config clone whose block ignores the attribute: `sameProfile = false`; a director that returns `nil` on the killed profile: `delegated = false` | the delivered block and the delegate: both true, `ourInstances = 0` |
| `census` | a Folder left in workspace: `workspace` +1; a `Vader…324` ColorCorrection left in Lighting | setup and teardown without a run: empty diff |
| `census` (shared Studio) | a Lighting child named `BeastGrade324` present before setup: it must still be present after our teardown | (it is not ours, so the H6 pattern never matches it) |
| `plants` / `feet` | a foot creeping 0.03/frame for 10 frames: drift 0.30; a sole 0.2 below the floor | a 10°/frame pivot about one corner: step 0 |
| `overlap` / `setGeo` / `clearance` | boxes overlapping 0.3; a hand inside a rib at z 20; a lens path through crate C1 | open corridor; a lens at H (−4, 4, z) moving 1 stud/frame |
| `framing` | a witness at x 0.70 at 16:9 fails at 4:3 (0.93) | the same witness at 16:9 |
| `fps` | an emitter Rate written with a 0.25 hysteresis (323 pass-1 defect): mismatches at 30 against 144 Hz | the shipped FX: only the declared readiness fade |
| `flash` | a rewind from 19.31 to 19.29 that shows the flash early; a white (255, 255, 255) flash at 19.30; a bright pulse at 14.05 | the shipped latch |
| `onset` | T3 lifting 1 frame before the palm's peak; the opponent reacting 3 τ-frames before 18.55 | the shipped performances |
| CON | a reversed V132N list; one changed byte in a copy of the server source; an `Animation` inside a double; a `Trail` created by FX; an invented `rbxassetid://1`; a mid-line comment; a shared-script copy with one Battle Beast character altered | the delivered build |

**Optional offline known-bad.** v264 had a one-frame blade graze on the foe at 33.03 (`04 Characters and Pop Culture/SMASH Roster/Darth Vader.md`). Its saber, caster and target rows are in `Blender/Vader264/game/data/` (hilt: "origin at the grip, blade along −Z", `CONTRACT.md`); a Python replay of `Q.blade` with R6 forward kinematics should flag 33.03 and nothing else, calibrating the probe on a real defect at no Studio cost. C8 does not depend on it.

## 8. Manual visual review (QA-VIS)

### 8.1 Passes and viewing conditions

| Pass | Conditions | What it answers |
|---|---|---|
| 1. Effects-off animatic (QA-VIS-01) | normal speed, shot cameras; `VaderQA324FX = false` keeps bodies, camera, a thin blade core, props, letterbox and subtitles (⟂C7); once muted, once with sound | do the bodies and contacts read without effects? |
| 2. Diagnostic side camera | Edit `export` rendered offline, or a recording with `VaderQA324Diag = true` (⟂C7): lens at x = −7.0, height 3 (10 for K-03), FOV 40, aimed +x at the contact's z | gaps and slides a dramatic lens hides |
| 3. Final | effects and sound on | the intended look |
| 4. Narrow viewport | 4:3, sound off | framing survives |
| 5. Slow motion | S08 at normal speed (suspension, not a stall); as a τ-paced strip (equal τ steps); 13.70–13.90 and 14.05–14.10 frame by frame | does time return cleanly, and does the stop read as "stopped dead", not a hitch? |
| 6. Darkness | S01 and S12 on a calibrated screen, then at Graphics Quality 1 | silhouettes read against the spill and strobes; nothing the shot needs is lost to black |
| 7. Interruption | session C recordings | clean exits |

Aids, not verdicts: strips flipped horizontally (screen direction), an actors-hidden pass (effects without a source), greyscale (the blade the brightest thing at the ignition and in S11).

Every capture carries a slate in its name or a sidecar: spec fingerprint, build step, frame rate, graphics level, target hero and scale, sV, shot, frame, t, τ, rate, FOV, aspect, effects on/off, for example `S08 f843 t14.050 tau13.350 r0.00 hold fov45 16x9 tgStarter s1.0 sV1.00 fx-on.png`. The Studio-only timecode (gated by `VaderQA324`) prints t, τ, rate, shot and frame on every recorded frame.

### 8.2 Per-shot sign-off and stills

The reviewer signs each row with mode, date and verdict. Frames are t × 60. Receipts are C6's (⟂C6); the reviewer opens the media and states the review mode. M1 (*Rogue One*) exists only as memory and description, so it is compared with C6's written breakdown, without an overlay; M5 (v264's previs) is a **contrast** receipt whose defects (tube glow, graze) must be absent.

| Shot | Must read (brief §3.2, §6) | Stills (brief §10 list in bold) | QA-CAM-05 witnesses | Compare with |
|---|---|---|---|---|
| S00 | Black, letterbox, the sting: something is coming | 9 | — | — |
| S01 | The victim's view; the defenders aim into the dark; the light dies toward us | **panels 66, 90, 114, 138, 162**; strobes 150; first breath 168 | opponent Head (rim from the spill), T1/T2 silhouettes, the corridor's vanishing point (pt) | M1 (C6), M2 corridor sheets |
| S02 | Nothing but breath, then the blade ignites and reveals him | 240 (dark), **ignition 258, 261, 269**, 280 | the blade midpoint, his Head | M1 (C6) |
| S03 | The mask lit from below; the head turns: he has seen them | **mask 300, 336 (head turn), 372** | his Head, the blade | M1, M3 dossier (stable helmet shape) |
| S04 | Fire into the dark; he turns it aside; he grows in frame | 387, **D1 417, D2 438, D3 474**, K-02 483 | his Head, each D point (pt), C2 top (pt) | M2 (bolt readability), M1 |
| S05 | The walk never breaks | **D4 549, D5 573**, steps 537, 582 | his Head, Torso, soles; the D points | M3 (economical moves), M4 |
| S06 | Power without effort: the pin | pinRaise 618, **pin 633**, 660 | his left palm, T3 Torso against the ceiling | M4 (gesture to threat) |
| S07 | The push; the charge begins far away | pushWind 693, **push 708**, walls 723/726, T3 drop 732, charge 735 | his palm, T4/T5 Torsos, the opponent far right | M4 |
| S08 | The iconic clash: stopped dead in mid-air | leap 765, 790, 822, **clash 843**, 845 | QA-CAM-10's set | M1 (C6), M4 (rotating view) |
| S09 | Thrown down the hall | strain 860, **throw 879**, landing 900, rest 921 | opponent Torso, TL (pt) | — |
| S10a/b | Inevitable: he walks out of the haze | kneel 972, **walk 1008, 1053**, 1098 | his Head; opponent Head (S10a) | M1, M3 |
| S11 | One heavy stroke; sparks, no gore | windup 1107, 1140, **strokeStart 1151, contact 1158**, 1162 (first after the hold), 1170, collapse 1206 | the K-05 point, both Heads, the blade | M5 (contrast: no graze, no tube), C6 |
| S12 | The final image; the blade goes out; the dark returns | breath 1236, headRise 1284, **final image 1340**, deactivate 1368, 1377, last strobe 1416, 1450 | his Head and silhouette, the opponent down | M1 (C6), M4 (change of power) |

A shot fails when its must-read line does not land at normal speed, whatever its numbers say. QA-VIS-04 is the lead's sign-off on the owner's Play recording of the whole cut.

### 8.3 Captures

| Capture | Frames | Checklist |
|---|---|---|
| Contacts (QA-VIS-02), shot and side cameras | c − 1, c, first after the hold, c + 6: K-01 842/843/846/849; K-05 1157/1158/1162/1164; D1–D5; K-03 633, 700; K-04 723, 726; K-06 900 | K-01: palm, fist, blade between, the face lit red. K-05: blade, chest, guard, sparks, flash, **no blade beyond the far silhouette**. D rows: arrival and departure at the blade |
| Slow-motion strip (QA-VIS-03) | every 3 frames 756–846, plus the τ-paced strip | steady progress, clean stop |
| Aura strip | one still per shot S02–S12, effects on and off side by side | haze, rim and flicker visible wherever he is in frame (QA-VFX-08's eyes-on half) |
| Filmstrips | 10 fps, W1–W4 | — |
| Costume worst cases | a caped target in `TG_CAUGHT`, `TG_THROWN`, `TG_COLLAPSED`; bulky armour at K-05; a weapon in the leap and catch; Vader's cape in `V_WINDUP`, `V_STROKE_END` | nothing through a cape; the blade never through his |
| Red check | effects on and off, same run, 1158, 1162, 1170, 1206 | QA-VFX-07 Play half |
| Reference comparisons | the 8.2 stills | side by side at the same aspect; 50 % overlay only for M2, M4, M5 |

Routes, in order: the owner's Play recording (Win+Alt+R; frames via the ffmpeg bundled in `imageio-ffmpeg`, `python -I -c "import imageio_ffmpeg; print(imageio_ffmpeg.get_ffmpeg_exe())"`, then `-vf fps=10` or `-vf select`; counts with PIL); Edit `export` rendered offline, labelled previs; an Edit viewport capture only if it renders.

**Recording cut audit (QA-CAM-01 in Play):** mean absolute difference of consecutive 160 × 90 frames, peaks over six times the running median, each within one recorded frame of its 2.3 time. Cuts between near-black shots (S01 → S02) may not peak; the timecode is the fallback.

### 8.4 Defect log

Every finding is one row in `06 Build log.md`. Reviewers never move a locked item (brief §4.1, §4.3 L points, §8.2, §8.3 L events) to make a frame look better.

| # | First visible frame | Shot | Observation | Must-read line threatened | Layer (body, contact, blade, bolt, camera, VFX, light, audio, stage, clock) | Hypothesis | One-variable retest, same camera | Evidence mode | Status |
|---|---|---|---|---|---|---|---|---|---|

Status is one of: open, fixed-unverified, verified (with the re-run report path), or accepted-limitation (with the lead's reason). For the "clock" layer, a defect that appears only in the slow window or the holds is first re-run on a spec copy with `timeRate = {{0, 1}}` and no holds, to see whether the body or the clock is at fault.

## 9. The owner's Play checklist

Play is where Edit's plugin rights stop hiding runtime-only failures. **No agent starts or stops Play, and no agent calls Studio while it runs**, except `get_studio_state` at most every two minutes. The owner presses the keys and says "done"; only then does the lead read anything.

**Before Play (lead, in Edit):**
1. Confirm that the harness suite and the selftests are green or logged.
2. Set the attribute `VaderQA324 = true` on `ReplicatedStorage.SpiderCombat`. In Studio only, it prints one summary line per scene and shows a timecode in the bottom bar (⟂C7):

`[VaderQA324] id=… role=caster target=<hero> sT=1.00 sV=1.00 first=0.000 ready=0.300 assets=full end=25.000 lease=ours fps=59.8/57.1 dtmax=21ms upd=0.40/1.10ms lights=7/2 liveMax=420 flash=14.050,19.300 hp=19.316 kill=off err=0`

**Owner, before Play:**
1. In Task Manager, check that at least **8 GB** of memory is free. Close the Roblox Player and any other Studio window.
2. Start each run's recording with **Win+Alt+R**, and stop it when control returns.
3. Each session below begins with **Play** (F5): pick **Darth Vader** and join the round. It ends with **Stop** (Shift+F5): say "done".

### Session A — the cold run, a large target, a caped and armed target (about 10 minutes)

1. **Cold run on a bot:** stand 10–30 studs from a bot (or press F8 → SPAWN COMBAT AI), aim at it and press **T**. Touch nothing until control returns.
2. **A large target:** press T on a bot that is clearly bigger than normal. Examples from the roster's measured sizes are Godzilla (1.55), Hulk in Gamma Rage (1.54) or a giant ability (up to 2.65). Say which hero it was.
3. **A caped and armed target:** press T on a bot whose costume has a cape and a held weapon. The lead names one from the roster before the session. Say which hero it was.

### Session B — settings (about 10 minutes)

1. In the lobby, open **Settings** and set VISUALS → EFFECT DETAIL **Low** and REDUCED FLASHES **on**. In Roblox's own menu, set Graphics Quality to manual **2**. Play, press T on a bot (run B1), then Stop.
2. Settings: REDUCED FLASHES **off**, EFFECT DETAIL back to normal, Graphics Quality back to automatic, CAMERA SHAKE **off**, AUDIO → VOICE SUBTITLES **off**. Play, T on a bot (run B2), Stop.
3. The lead sets `VaderQA324FX = false`, and you put the settings back to normal. Play, T on a bot (run B3, effects off), Stop and say "done". Switch any setting you changed back on a later lobby visit.

### Session C — interrupts (about 8 minutes)

1. **Esc in the slow motion:** press T. At about **13 s** (the opponent's leap in slow motion) press **Esc**, wait 2 s, press Esc again. The scene keeps playing, with no camera jump.
2. **A second ult attempt:** during a scene, press **T** again at about **10 s**. Nothing changes.
3. **Reset at the catch:** press T. At about **14 s** (the opponent frozen in the air) press Esc → Reset Character → Reset. The scene ends. After respawn, the normal camera, HUD and arena lighting are back: no letterbox, dark hall, red strobes, haze, blade light or slowed sound left over.
4. **Reset just after the stroke:** press T and reset the same way at about **19.5 s**. Same checks. The damage has already landed; it must not land twice.
5. **After respawn:** press T once more (the third cycle) and let it finish.

### Session D — kill switch (about 4 minutes)

1. **The lead, in Edit,** sets the attribute `Vader324 = false` on `ReplicatedStorage.SpiderCombat.UltimateConfig101`.
2. Play, T on a bot. You should see the **old** cut, "DARK LORD", the reactor-shaft duel of about 40 seconds, not the hallway. Stop and say "done".
3. The lead then removes the attribute and re-checks the config fingerprint against the installed value.

### What to look for

| Real time | What should happen | What is a failure |
|---|---|---|
| 0.00–0.30 | Black with bars, a sting | a flash of the arena or the HUD; black longer than 1 s |
| 0.30–3.30 | From behind the opponent at the door: the defenders aim into the dark; the ceiling lights die bank by bank toward you; red strobes; the first breath | feet shuffling or sliding at the door; lights dying all at once; a white light |
| 3.30–4.30 | Almost black; only strobe edges and breathing | total black with no shape at all for more than a second; a cut that jumps |
| 4.30–4.50 | The red blade ignites in the centre of the frame and reveals his silhouette and the haze at his feet | the blade off-centre, a tube-like glow (v264's fault), or something brighter than the blade |
| 4.90–6.40 | His mask close, lit red from below, haze curling off him; the head turns at 5.60 | a twitch in the head turn; the helmet glowing |
| 6.40–10.20 | They fire; he walks at a steady pace; five bolts turned aside by small blade moves; one rebounds into the right-hand crate and a defender drops | his walk stopping; feet sliding; a bolt passing through him; a blade sweep that looks like a trail or arc sheet |
| 10.20–12.60 | His left hand rises; a defender is lifted and pinned to the ceiling; a palm thrust throws two into the walls; far away the opponent charges | troopers moving before his hand does; bodies inside the ceiling or walls |
| 12.60–14.05 | Slow motion: the opponent leaps; the camera keeps moving; red light slides across their face | the bodies freezing and jumping (a stutter); dust blowing at normal speed; a lurch when time returns |
| 14.05 | **Stopped dead in mid-air** one blade-length from him, his palm forward, the blade between them; a dark ring, never a bright flash | a white flash; the opponent sliding after the stop; the palm hidden |
| 14.10–15.60 | The strain, the flick, the throw down the hall, the landing and skid | a pop at the flick; the landing sinking into the floor |
| 15.60–18.40 | The opponent rises to a knee; he walks out of the haze toward the camera, breathing | sliding feet; the breathing stopping |
| 18.40–19.30 | The two-handed wind-up, then a fast stroke; at 19.30 sparks and a warm-red flash, a short freeze. The damage lands now (the HUD is hidden; the lead reads the time from the summary line) | the blade passing through the body or out of its back; red drops or anything that reads as blood; sparks that are red, not orange-yellow |
| 19.37–22.80 | The opponent collapses and lies still (one weak breath); he stands over them, breathing | the body sliding or twitching |
| 22.80–25.00 | The blade retracts; the last strobe outlines him; black; control returns | a hitch when control returns; bars, red light, haze or a dark sky left over |

If a bigger target was used, the palm must still stop them one blade-length away and the stroke must still meet the chest; note any pop with its time. Session B checks:
- B1 shows no flash at all (a vignette pulse instead), calmer strobes and thinner effects, and the haze must still be visible;
- B2 shows no shake and no subtitles, while the voice still plays;
- B3 shows bodies, camera and the thin blade line only.

### After each session (lead)

1. After the owner says "done", read the Output (`get_console_output`) **only once `get_studio_state` reports Edit**; reading during Play is a Studio call, and those have crashed Studio.
2. Look for: the `[VaderQA324]` line per scene (`hp` in [19.30, 19.45]; `flash=14.050,19.300`, none in B1; `err=0`; `lease=ours`; `assets=full`; `fps`, `upd` against QA-PERF; `lights` ≤ 8/3; `liveMax` ≤ 600; in D no `[VaderQA324]` line at all, since v264 prints its own); errors or warnings naming `VaderDirector324`, `VaderStage324`, `VaderFX324`, `VaderChoreography324`, `VaderData324`, `CinemaAudio264` or `UltimateClient101`; session C's restore lines. Copy only the relevant lines into the build log.
3. Move the recordings from `%USERPROFILE%\Videos\Captures` to `04 Characters and Pop Culture/SMASH Roster/Media/Darth Vader 324/10 Play/`, named by session and run; make the sheets and counts; fill the sign-off (8.2) and the defect log; mark every step passed, failed or not run.
4. **Clear `VaderQA324`, `VaderQA324FX` and `VaderQA324Diag` before the owner saves.**

**Kill switch for the owner:** `Vader324 = false` on `ReplicatedStorage.SpiderCombat.UltimateConfig101`; servers started afterwards play v264. **Full revert:** reverse our insertions in the five scripts by exact string (never overwrite from a `_pre324y` backup, which would erase Battle Beast's rows, 5.6); the new modules are then inert.

## 10. Evidence pack and build log

```
04 Characters and Pop Culture/SMASH Roster/Media/Darth Vader 324/
  00 G1 look-dev/          the hall at O in the dark, oracle rays, sV, light census, the hilt in hand, trooper rig
  01 Shots effects-off/    stills per shot (8.2), slate in the name
  02 Shots final/          the same frames, effects on
  03 Contacts/             K-01...K-12 at c-1, c, after-hold, c+6; shot and side cameras
  04 Blade and bolts/      blade depth plots per frame, K-05 close frames, D1-D5 overhead and side intercept diagrams, the D3 rebound
  05 Slow motion and holds/ the 3-frame strip 756-846, the tau-paced strip, hold frames 843-846 and 1158-1162, the S08 azimuth plot
  06 Scales/               K-01, K-05 and the clash frame at 0.8, 1.0, 1.3, 1.6, 2.0 (and 2.3, 2.65); costume cases
  07 Aura and light/       aura presence timeline, blade-light flicker trace and peak count, strobe and panel timeline, zebra and brightest-cluster counts
  08 Filmstrips/           10 fps W1-W4
  09 Aspect and reference/ 16:9, 4:3, 21:9, 19.5:9 at the key moments; side-by-side and overlays with receipt ids
  10 Play/                 recordings A-D, extracted sheets, cut audit, red counts, summary lines
  11 QA reports/           harness JSON, selftest JSON, census diffs, fingerprints, the headline block per run
```

`06 Build log.md` keeps the 323 layout: the slice table, the gate table (probe, fixture, scale, pass, failed ids, report path), the defect log (8.4), measured constants (sV, oracle hits, rib depth, blade length, lights at rest), the per-scale table with the headline block, fingerprints at each run (shared-script check included) and the Play sessions. Deviations are logged with date, step, id, before, after and reason (brief §12).

## 11. The final report: FIXED • IMPROVED • TESTED • FOUND • NEXT

```
VADER 324 PASS REPORT  (the section 4 block, pasted from `headline`, unedited)

FIXED — <defect>: <what changed> (evidence: <path>, <label>)
IMPROVED — <quality change>, before -> after under matched conditions (same probe, scale, window, pattern)
TESTED — Static: <ids passed> / failed: <ids>
         Edit-verified: <probe ids passed> / failed: <ids> / not run: <ids and why>
           at scales: <list>; frame patterns: <list>; windows: W1-W4
         Play-verified (<date>, owner sessions <A/B/C/D>): <steps> / not run: <steps>
         Visually reviewed (<mode>): <shots signed off> / not reviewed: <shots>
FOUND — <issue outside scope or unresolved>, severity (blocks play / corrupts state / degrades feedback / noise), mitigation
NEXT — <smallest next step>
Press Ctrl+S, then Publish.
```

Rules for whoever writes it:

1. The headline block comes first, pasted from `headline`; a MISSING line is named in the first sentence.
2. Label every claim with its evidence: a probe pass is never "looks right", a still never "smooth", a slow-window pass never "the slow motion reads well".
3. List failed and not-run checks beside the passes; a subagent's pass is unreviewed until its report file is opened.
4. No "perfect", "AAA", "zero bugs" or "fully optimized" (PROCESS-06).
5. State the completion level and what was verified statically, in Edit and in Play, and what was not (brief §12).
6. Keep known limitations visible with severity and mitigation ([release acceptance](../../../../10%20Optimization%20and%20QA/Development%20Studies/Quality%20assurance/Release%20acceptance%20with%20unresolved%20defects.md)); publishing is the owner's decision.
7. End with: **Press Ctrl+S, then Publish.**

## Conflicts and open questions for the lead

Each item carries the default this chapter's probes use until reconciliation decides.

1. **The kill switch cannot fall through (conflict with brief §9.7).** The staged `UltimateClient101` keeps the first director module that loads and calls `new()` once (lines 80–89, 1022–1026); a `nil` return plays nothing. **Default:** `VaderDirector324.new` delegates to `require(VaderDirector264).new(payload)` when Duration ≠ 25.0 (323's `Fallback319` pattern); QA-LIF-07 tests it with a stub, session D in Play (⟂C7; Phase C re-reads the live client).
2. **Off-grid events:** `strokeStart 19.18` and `oppCollapse 19.37`. **Default:** 19.1833 (frame 1151, a seven-frame stroke to 1158) and 19.3667; hush [19.1833, 19.30).
3. **QA-CAM-10 across scales.** No fixed lens passes 0.8 and 2.0 in the worked check (6.7). **Default:** gate at all five scales at 16:9; C1 solves the S08 aim and FOV per scale at bind (⟂C1/C3).
4. **Screen direction against near-axis shots** S04, S06 ("behind his left shoulder" is +x, since he faces +z) and S10b, outside the brief's axis list. **Default:** lateral = horizontal look more than 30° off z; the +x ban and travel signs apply to lateral frames only; other axis frames are listed for C1.
5. **Key-point heights.** The leap check (v₀ 23.33, apex 4.54) matches only if KC's y is height above the standing root. **Default:** probes read points through C7's accessors, never against a raw HumanoidRootPart height (⟂C7/C3).
6. **CAM-PRESSURE with CameraShake off.** **Default:** the 0.15° drift is shake-class and removed; push-ins, breath dolly and FOV narrowing are path and stay (⟂C1).
7. **QA-CAM-11's "brightness maximum"** is not measurable in Edit. **Default:** Edit proxy reported; the Play brightest-cluster check gates.
8. **TimeScale and emission.** **Default:** Battle Beast R-18 (`clamp(rate, 0.05, 1)`, 0.05 in holds); budget gates `liveWorst` until Play shows emission slows.
9. **The scope of "no red."** The blade, strobes and bolts are red by the brief's palette. **Default:** the red band is gated on particles within 1.0 stud of a body, on drips, and on FX-STROKE sparks (hue 20°–50°); the haze takes red only from LightInfluence; the blade is judged by depth, pierce and eye.
10. **Shared names and harness inputs (⟂C7).** All our names carry `Vader` and `324` (H6 never touches Battle Beast's); `ActorsShim324V` copies the 310 weapon filter; C7 exposes `C.Actor`, `C.Blade`, `C.Bolts`, `FX:Handles()` with role tags, the cape part list and the `VaderQA324`/`FX`/`Diag` gates. **Default:** C7 requirements; a probe missing an input reports NOT RUN.

**Vault-checklist rules the brief overrides on purpose** (reported, not failed; [compliance checklist](../../../../14%20Studio%20Production/Workflows/VFX%20and%20animation%20compliance%20checklist.md), `14 Studio Production/Workflows/Compliance/auto_checks.md`):

| Rule | Vault value | This cut | Why it is reported, not failed |
|---|---|---|---|
| TIMING-01 | 39–41 s, or the contract duration ± 0.5 s | 25.00 s | the contract is 25.0 (brief §3.4, argued from the 2026-10-19 owner rule) |
| TIMING-03 | climax hit-stop ≤ 2 frames | K-05 holds 4 frames, K-01 3 | brief §8.2 locks them; the owner prefers hit-stops to slow motion |
| TIMING-04 | slow motion ≤ 1.0 s, none in [c − 0.5, c + 0.1] of the climax | 1.05 s (12.85–13.90); the climax K-05 at 19.30 runs at full speed | brief §8.2 locks it; the decisive stroke is never slowed (O-10 satisfied) |
| TIMING-07 | no dead hold ≥ 15 frames | 3.30–4.30 (black and breath) and 22.95–24.30 (the dark) | the breath, haze and strobes carry those frames by design (brief §3.5); TIMING-07 reports them for the eyes |
| CAMERA-02 | aim ≤ 4° per 30 fps frame | ≤ 6° per 60 Hz frame (9° at two hits) | the brief's number gates; the 30 fps-equivalent count is reported |
| ANIM-01 | ≤ 30° per 30 fps frame | ≤ 30° per 60 Hz τ-frame | ours is twice as strict |
| ANIM-15 | contact −0.02…+0.10 | ±0.2 (K-05), 0.15 (D1–D5) | the band is reported per contact |
| ANIM-21 | tremor < 4 reversals per window | the declared K-01 strain tremor and breath layers | declared noise (brief §7.1) |
| CAMERA-01, LIGHT-05, LIGHT-01 | lens 0.3; light Brightness ≤ 3; bloom threshold ≥ 0.9 | 0.6/0.5; ≤ 2; ≥ 1.25 | ours are stricter |

## Reference receipts

No film, game footage or reference image was viewed for this chapter, and it borrows no visual idea. QA-VIS compares against C6's receipts, which the reviewer opens. This chapter's evidence is data, code and text.

| Source | Excerpt | Review mode | Taken | Limitation |
|---|---|---|---|---|
| `04 Characters and Pop Culture/SMASH Roster/Darth Vader Ultimate 324/00 Master brief.md`, `01 Chapter plan.md` | whole files | note read | every §10 id, the events, the rate map, the geography, the C8 contract | phase-a brief; chapters may refine ⟂ values |
| `04 Characters and Pop Culture/SMASH Roster/Spider-Man Ultimate 323/chapters/C8 QA and acceptance.md` | whole chapter | note read | structure, probe catalogue, controls, Play checklist, report template | written before the 323 build; the build log corrects it |
| `…/323/05 Build sheet.md` | Part A, B10 | note read | Studio rules, thresholds | 323 values |
| `…/323/06 Build log.md` | passes 1–3 in full, the Play checklist | note read | every lesson in 1.1, fingerprints in 5.6, the per-scale table layout | measurements are 323's |
| `04 Characters and Pop Culture/SMASH Roster/Battle Beast Ultimate 324/chapters/C8 QA and acceptance.md`, `04 Reconciliation.md` (R-08, R-18) | whole chapter; two rows | note read | T60/R60 grids, `stepsTau`, `holds`, `stairs`, `rate`, `splash` → `clash`, `direction`, `killswitch`, `budget`, R-18 TimeScale | written for another cut; values adapted |
| `RobloxGames/Pending323/spider323/src/SpiderUltPreview323.lua`, `QA323.lua`, `ActorsShim323.lua`, `blk_C8_qa.lua`, `diag_pops.lua`, `diag_plants.lua`, `diag_scales.lua`, `diag_acc.lua`, `tools/diag_pops.lua`, `tools/receive.py` | whole files | code read | the H1–H33 and Q1–Q10 diffs; the shim's no-op `SetCutscene310` | staged sources, not the live place |
| `…/src/SpiderChoreography323.lua` (lines 320–355), `SpiderDirector323.lua` (lines 1–10, 112–170, 405–420), `SpiderFX323U.lua` (`FX:Stats`, the QA gate) | cited functions | code read | the catch-up model this cut removes; the Fallback319 delegate; the summary-line pattern | — |
| `…/src/UltimateClient101.lua` (lines 36–100, 1015–1030), `UltimateConfig101.lua` (lines 92–96, 405–436, 480–495) | cited lines | code read | Conflict 1 (no fall-through); the v264 profile (Name, 40 / 32.0, Range and damage values); the 323 kill-switch block pattern | staged copy predates `Cutscenes324` and the live 324 edits |
| `Blender/Vader264/CONTRACT.md`; `04 Characters and Pop Culture/SMASH Roster/Darth Vader.md` (known faults) | the saber row and hilt convention; the 33.03 graze | note read | the optional offline known-bad (section 7) | v264 data not replayed here |
| Python, `%LOCALAPPDATA%\Temp\claude\vader324\c8\tau.py`, `clash.py` | τ integration; clash NDC sweeps | computation | the 2.1 table, the cut frames, the off-grid events, the leap check, the 6.7 worked check and the clash controls | nominal bodies and blade assumed |
| `10 Optimization and QA/Development Studies/Quality assurance/` (18 studies and INDEX) | each note's body | note read | oracles, cancellation matrix, respawn cycles, matched visual conditions, evidence labels, release acceptance, timing interference | guidance, not executed tests |
| `08 Scripting and APIs/Development Encyclopedia/Engineering Recipes/04`, `06`, `09`, `11`; `Animation Research/12` | full notes | note read | worst-frame reporting, camera lease, bounded summary lines, one time source and catch-up, interruption matrix | guidance |
| `14 Studio Production/Workflows/Reference-first creation and visual acceptance.md`; `99 Vault Administration/Rules/INDEX.md`; `99 Vault Administration/Rules/Owner preferences.md`; `14 Studio Production/Workflows/Compliance/INDEX.md`; `auto_checks.md` (check table) | full / full / full / full / section 5 | note read | the completion gate, the effects-off review, owner rules, the [AUTO] check ids in the override table | `rules_A…F` were not read in full; the override table cites ids from `auto_checks.md` |

## Ledger adoptions

(Filled in reconciliation.)
