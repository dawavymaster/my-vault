---
title: "Battle Beast Ultimate 324 — C1 Camera direction"
tags: [battle-beast, thragg, ultimate, cutscene, phase-b, chapter, camera, cinematography, update-324]
date: 2026-10-24
status: phase-b-chapter
implementation: false
---

# C1 Camera direction

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [323 C1 precedent](../../Spider-Man%20Ultimate%20323/chapters/C1%20Camera%20direction.md) · [323 05 Build sheet](../../Spider-Man%20Ultimate%20323/05%20Build%20sheet.md) · [323 06 Build log](../../Spider-Man%20Ultimate%20323/06%20Build%20log.md) · [Cinematography library](../../../../01%20Cutscenes/Development%20Studies/Cinematography/INDEX.md)

**Purpose.** This chapter gives every shot of "WORTHY ADVERSARY" (S00–S09, with S08 split into S08a/S08b) its complete camera data: rig, clock, keys in real t and τ, aim, lens, roll, depth of field, shake and FOV punch. Each shot carries its framing at the key moments inside the 10 % letterbox, a clearance plan against the 281 ruins, its behaviour at 16:9, 4:3, 21:9 and 19.5:9, and an alternate. The centre of the chapter is S04: a real-time arc around a slow-motion pair that lands, at 8.10–8.40, on the comic splash and passes QA-CAM-10 with the FX-SUN core between the two fighters. Section 7 is the `camera.shots` table, ready to paste; it parses with StyLua in Luau mode.

**How the numbers were made.** Nothing here touched Studio. All values come from an offline planning model in `%LOCALAPPDATA%\Temp\claude\bb324\c1\` (`setmodel.py`, `plan.py`, `shots.py`, `splash.py`, `analyze.py`, `emit.py`):

- **The set** is rebuilt from `Blender/BattleBeast281/env/ruins.py` and the manifest's `_hero` block, converted R → A with brief §4.1's matrix: colosseum segments with caps, columns, the lintel, the toppled columns drum by drum, the gate, the banners, and the PillarCrack at the free spot. The 183 rubble rocks and 14 sand mounds are regenerated from `ruins.py`'s own seeded generator (`random.Random(2811)`), so they match the export.
- **The bodies** follow brief §4.3/§7.1 with the assumptions of section 1.9.
- **The camera evaluator** mirrors `SpiderChoreography323.C.Camera` plus the 324 deltas of section 1.2.
- **The checks:** 240 Hz clearance sweeps, 60 Hz aim and position steps, projection at four aspects.

It is evidence for geometry, not a render; Phase C confirms it on stage clones (section 1.7).

## 1. Camera grammar for this cut

### 1.1 Spaces and rigs

- **Space.** Every shot is authored in **arena space A** (`space = "arena"`): O324 rotated −33.69° about y (brief §4.1). Battle Beast travels −z, the foe +z, the sun is on −x. The ruins frame R appears only in clearance notes (R is where the 281 manifest lives).
- **Rigs.** The rigs are the composer's own, with one rename:

| Rig | Lens | Used by |
|---|---|---|
| `black` | Parked on the next shot's first key | S00 |
| `keys` | Hermite through position keys in A; each segment eased by its own ease name | S01, S02, S05, S06, S07, S08a, S08b, S09 |
| `follow` | Actor root (τ − lag) + keyed offset in A axes (`frame = "world"`), blended to a fixed A point by `toPos` | S03 |
| `orbit` | Fixed A centre + (sin az·r, h, cos az·r); az measured from +z toward +x; columns eased per key | S04 |

- **`follow.toPos` is 323's `follow.toTrain` renamed.** It takes `{t0, t1, space = "arena", pos, ease}`: the follow position is lerped to a fixed arena point between t0 and t1. S03 uses it to leave Battle Beast's shoulder and settle on a fixed wide while he loads and launches. A follow that stayed attached would fly up with him at 6.20. ⟂C7
- **Aim targets** are the composer's: `{actor, part, lag, off}`, `{space = "arena", pos}`, `{mix = {A, B}, w}` and `{keys = {...}}`. The actor names are `"beast"` and `"target"` (brief §9.3 item 7). No shot aims at the HumanoidRootPart.
- **No `lead`.** 323's S03 `lead` produced a 28° aim step in its first frames until it was rebuilt (06 Build log, pass 1). C1 uses keyed offsets instead.
- **Fixed points for held compositions** (the S02 apex, the S04 splash, the S07 landing): the aim is a fixed arena point, which also pins FX-SUN's screen position (it depends only on the lens orientation).

### 1.2 Clocks (brief §8.1, §9.3 items 5–6)

- **Every shot except S05 is `clock = "real"`.** Its keyed tracks (position, offset, orbit columns, aim keys, FOV, roll, DOF, punch) are evaluated on real t clamped into [t0, t1].
- **Bodies are always sampled at τ = `C.Tau(t)`.** That is what lets S04 orbit at full speed while the pair moves at 10 %.
- **Lag is in τ.** A target with `lag = L` samples its actor at τ(t) − L. In the clock-real shots that lag is only used where rate = 1 (S01, S02, S03), so τ and t lags coincide. ⟂C7
- **S05 is `clock = "tau"`.** Its keys are written in τ (6.8375 → 7.5208), so the camera freezes with the bodies on the two hit-stops while the shake runs on real t (323's S10b, the owner's "boom boom bam"). The composer must clamp τ shots into [Tau(t0), Tau(t1)], not [t0, t1]: with no catch-up, τ trails t by 2.0292 s after 9.3667, and a [t0, t1] clamp would freeze the shot on its first key. ⟂C7
- **Punch keys are written in the shot's own clock** (S01 and S07 in real t, S05 in τ). The composer evaluates `punch` on the shot clock. ⟂C7
- **Shake impulses are always real t.** The composer sums the trauma of the current and previous shot, so the 9.30 impulse's tail runs into S06.

### 1.3 Ease, keys and the stop-at-every-key trap

The composer eases the Hermite parameter of each segment by that segment's ease name. With "smooth" (smootherstep), "smooth3" or "out" on a middle segment, the lens therefore arrives at that key with zero velocity. Where motion must carry through a key, C1 uses "linear" on the segment that ends there. The deliberate exceptions:

- S04's orbit uses "out" into 8.10, so the arc decelerates onto the splash and stops dead there.
- S05 uses "out2" into the K-05 key, so the lens arrives slowing as τ freezes.

### 1.4 Shake, punch and roll

- **Shake.** The 323 R-41 variant: `CinematicMath101.shake` with the roll term zeroed and a per-impulse `dir` in camera-local axes (x screen right, y up, z toward the viewer); trauma = Σ trauma·e^(−decay·(t − tᵢ)), capped at 1. Impulses sit only on declared events (land1, launch, K-05, K-06, crash, land2, the rim steps, the roar). Every decay is ≥ 5 s⁻¹; only the roar's 5–6 gives a rumble of about 0.6 s.
- **FOV punch.** −3 % at land1, −5 % at K-05, −10 % at K-06 and −4 % at land2: fov × (1 + amount·e^(−Δ/decay)).
- **Settings.** `CameraShake = false` and `GuiService.ReducedMotionEnabled` remove the shake and the punches; ReducedFlashes scales both by 0.4 (323 R-40). S04's roll is path, not shake, so it stays.
- **Roll.** One authored roll in the cut: S04 eases from 0° to +6.98° (composer sign: `CFrame.Angles(0, 0, rad(roll))` after `lookAt`) and holds through 8.75. It is the splash's Dutch angle (section 4.3). Every other shot holds 0°. QA-CAM-07 declares S04's roll; every other shot must stay within ±0.5°. ⟂C8

### 1.5 Framing coordinates and the letterbox

Framing uses 323's picture coordinates (u, v): u runs 0 → 1 across the full width, v runs 0 → 1 down the letterboxed picture (the middle 80 % of the screen). NDC is x = 2u − 1, y = 0.8 − 1.6v. QA-CAM-05's box (|x| ≤ 0.90, |y| ≤ 0.70) is u ∈ [0.05, 0.95], v ∈ [0.0625, 0.9375].

No subtitle window is planned in this cut. C5 decides whether any Battle Beast VO exists (brief §1.2 rule 8). If C5 places a line in S08b or S09, the box tightens to v ≤ 0.906 while it shows. Every S08b/S09 witness below already sits at v ≤ 0.84 except the S09 crater foe (v 0.73–0.80), so a subtitle needs no reframing. ⟂C5

### 1.6 Aspect

Roblox fixes the vertical FOV, so hFOV = 2·atan(tan(vFOV/2)·aspect). A 4:3 screen loses width; 21:9 and a 19.5:9 phone in landscape gain it. Every shot was projected at all four aspects (section 3, "Aspect"). The one shot where the wider aspects change a QA result is S04. At 21:9 the thirds relax (Battle Beast's torso at u 0.36, the foe's at 0.635), so QA-CAM-10 is measured at 16:9 (section 4.3). A 4:3 crop is fixed by re-staging deeper, never by widening (323 ledger L01-0076).

### 1.7 Clearance method

- **The law** (brief QA-CAM-04): a lens sphere 0.6 studs from the set and 0.5 from any actor part.
- **Brief §4.2's camera-safe volume** is used as the first filter: below y 7 the lens stays inside r < 58; above y 40 it may be anywhere inside r < 120. Every lens below y 7 in this chapter is at r ≤ 47.7 (R), and every lens between 7 and 40 was checked mesh by mesh.
- **The 281 set is not empty inside the arena.**
  - 183 rubble rocks (tops ≤ 1.1, ≤ 2.2 near the wall) and 14 sand mounds (≤ 1.6 high) are scattered at R radius 28–58.
  - The four toppled columns have capitals up to y 5.9.
  - In A, the E-toppled column runs from (34.9, −16.1) to (52.1, −1.0). The N-toppled one runs from (33.8, 25.5) to (48.2, 9.2).
  - Both cross the natural place for a low orbit on the +x side. They are the reason S04's arc starts high (y 11.6) and descends.
- **Nothing queries the set at runtime.** 323's raycast oracle hit box hulls about 140 studs off (06 Build log), so every clearance and line of sight here is baked into section 7. Phase C confirms with QA-CAM-04's swept sphere on stage clones, with the planning model as the fallback oracle. ⟂C8
- **When a lens fails**, Phase C slides it along its view axis to the nearest clear point, keeping aim and FOV, writes the new key into section 7 and logs before and after (323 rule, ledger L06-0210). No per-frame solver moves the camera.
- **Props owned by C4 that this chapter assumes** (each ⟂C4):
  - `BB281_PillarCrack` standing at the free spot A (17.2, 0, 25.8), radius 3.9, top 23.7;
  - the 281 crater at X with rim radius 5.8 and height 1.18;
  - the planted mace near L1 at about A (1.6, 0, 54.5), standing about 5.5 high (⟂C2).

  Lenses keep ≥ 1.8 studs from each.
- **A set fact for C2/C4.** Sand mound #5 of `BB281_Mounds_01_Sand` sits under L1: A centre (4.3, 55.4), footprint radius up to 9.7, height up to 1.38. The landing at 1.43 is on its flank, so the K-01 plants must use the measured sand height there (open question 6). It does not affect the S01 lens. ⟂C2 ⟂C4

### 1.8 Actor sizes

Battle Beast is nominally sB 1.5 (7.5 studs tall); the foe is nominally 1.0 (5 studs). Two shots frame the foe tightly enough to need scale rules (section 3, S02 and S05; open question 3). The rest hold every foe scale from 0.8 to 2.0 inside the box without change.

### 1.9 Body assumptions the framing rests on (hand-offs)

The nominal paths are the brief's, made physical where the brief leaves a choice. Every item is a ⟂ that reconciliation replaces with C2's and C3's solved paths. Section 4.3 gives the S04 re-solve rule if they move.

| Item | Value used | Owner |
|---|---|---|
| Vault | P0 (0, 36, 90) at 0.30 → L1 at 1.43, vz −30.09, vy0 +4.70, gCine 60; torso y 3.0 on landing | ⟂C2 |
| Rise / head snap | standing torso (0, 4.5, 55.4) by 2.25 | ⟂C2 |
| Sprint | z 55 → 18.5 over 3.40–5.85 (smootherstep, peak 26.8 studs/s); load to (0, 2.5, 16) by 6.20 | ⟂C2 |
| Launch | from (0, 2.5, 16), v (0, 52.6, −14.6), so the torso is at (0, 25.6, 3.0) at τ 7.0875 with fist_L on K (brief ≈ (0, 58, −18) puts the torso 4.7 high) | ⟂C2 |
| Foe apex | torso (0, 90, −76), facing +z, held 2.60–3.40 | ⟂C3 |
| Dive | straight line Apex → torso-at-contact (0, 30.0, −2.5); speed 0 → 40 over 3.40–6.03, then 40 | ⟂C3 |
| Splash pair (τ 6.675, real 8.25) | Battle Beast torso (0, 20.7, 9.1), foe torso (0, 40.4, −15.3), 31 studs apart | derived |
| After K-05 | foe torso recoils to (0, 30.4, −3.2) by K-06; Battle Beast to (0, 26.4, 2.4) | ⟂C3 / ⟂C2 |
| Knock-down | foe torso to X (0, 1.2, −24) by τ 8.1708 (real 10.20) | ⟂C3 |
| Recoil fall | Battle Beast from (0, 26.4, 2.4) to L2 (1, 2.9, −11.5) at τ 8.6708 (real 10.70) | ⟂C2 |
| Rim | three steps to torso (0.6, 4.5, −18.3) by real 13.05 | ⟂C2 |

## 2. Screen direction

### 2.1 The law and how C8 measures it

QA-CAM-06 (brief §10): Battle Beast's travel reads left → right and the foe's right → left on every shot from S02 to S05. The cameras that carry the law sit on the +x side of the action plane x = 0. A lens looking −x has screen right = −z, so Battle Beast's −z travel goes right and the foe's +z travel goes left.

C1 proposes this measurement (⟂C8):

- **Per frame at 60 Hz in S02–S05**, for each actor whose torso is inside the picture and whose horizontal speed is ≥ 2 studs/s (in τ):
  - s = dot(v_horizontal, camera.RightVector) / |v_horizontal|;
  - Battle Beast needs s ≥ +0.15; the foe needs s ≤ −0.15.
- **This works for follow rigs too.** A screen-velocity test fails a camera that tracks its subject, because a tracked subject barely moves on screen; the camera-relative test does not.
- **Window.** For the foe the law holds until K-05 (9.00). After K-05 he is driven back along −z (brief §7.1): his recoil and his knock-down must read **left → right**, in Battle Beast's direction. That is the visual statement that the force won.

| Window | Battle Beast | Foe | Shots |
|---|---|---|---|
| 2.60–9.00 | s ≥ +0.15 | s ≤ −0.15 | S02–S05 |
| 9.00–10.55 | s ≥ +0.15 | s ≥ +0.15 (driven back) | S05–S06 |

The planning model finds 0 violating frames in 2.60–9.00 and in 9.0667–10.55 (the holds are skipped: no velocity). The tightest value for either actor is 0.22, in S03, where both travel mostly into depth. Per shot, the minimum |s| is: S02 0.85 (the foe; Battle Beast is off screen); S03 0.22; S04 0.74; S05 0.99 before K-05; and 0.76 after K-05.

The S06 high wide (lens at +x, +z) and the S09 wide (+x) keep the same side. S07 also stays on +x, at the front-right of Battle Beast's landing.

### 2.2 Overhead map (A; +x right, +z up; not to scale)

```text
 +z                        P0 (0,36,90) vault over the arcade, between piers A(-3.4,83.9) & A(9.8,83.4)
  ^                        L1 (0,0,56) landing on mound #5; mace planted ~(1.6,0,54.5)
  |      NW col (-5.1,45.7) ====lintel y23.7-25.5==== NNW col (15.1,44.5)
  |                 S03 lens start (4.6,5.5,47.5) behind his right shoulder, looks -z
  |                 S03 lens end (9,3,38) looks -z/-x, wide
  |  S01 lens (3.4,2.2,28)->(2.6,1.8,34.4) looks +z (neutral, on the axis)
  |                              PillarCrack (17.2,25.8)       N-toppled (33.8,25.5)->(48.2,9.2)
  |                 L (0,0,16) launch                 S04 arc start (21.6,11.6,17.8) az 46
  |                                                         NE col (44.2,12.9)
  |  SUN <-- (-0.891, 0.454, -0.023)    K (0,28,0)   S05 lens (23.6->21.5, y26, 2.2->0.9) looks -x
  |                                                           S04 splash lens (44.1,5.0,-0.5) looks -x, up 29
  |   SW col (-45.1,-13.2)          L2 (1,0,-11.5)         E-toppled (34.9,-16.1)->(52.1,-1.0)
  |                         Rim (0.6,0,-18.5)    S09 lens (15,2,-15)->(18.6,2.8,-13.4) looks -x
  |                         X (0,0,-24) crater    S07 lens (7,1.4,-21) looks +z/-x
  |                S08b (-4.5,2.3,-31) looks +z     S08a (5.0,1.85,-29.7) looks +z (neutral)
  |   gate (-33.3,-49.9)        SE col (5.3,-47.7)
  |                        Apex (0,90,-76) foe; S02 lens (8.9,82,-70.9) looks -x, up 35
  |                                                   S06 lens (52,50,34) high, looks -x/-z, down 30
 -z ------------------------------------------------------------------------------------------> +x
          Battle Beast travels -z (screen right on +x cameras); the foe travels +z (screen left)
```

### 2.3 Why S01, S08a and S08b are neutral

- **S01** stands on the axis and looks +z at the wall Battle Beast comes over; he travels toward the lens, so there is no left/right to establish. It plants the geography instead: the wall, the floor, the sun off screen right.
- **S08a and S08b** look +z along the crater-to-rim line; he walks and roars toward the lens. They are along-axis bridges (323's "neutral" rule).
- **S09** returns to +x, so the final image keeps the clash's order: Battle Beast left, the crater and foe right.

### 2.4 Cut audit

No cut falls on a contact: the nearest are 8.75, 15 frames before K-05, and 9.55, 11 frames after the K-06 hold. Every cut changes the viewer's question ("Cut when the action changes the viewer's question"; "04 Causality and editorial bridges").

| Cut (t, frame) | The outgoing shot asks… | The incoming shot answers… | Bridge |
|---|---|---|---|
| 0.30, 18 | something is coming (sting on black) | a lion vaults a ruin wall against the sky | sound → picture |
| 2.60, 156 | what is he looking at? (head snap 2.25) | the rival, high in the sun | gaze (he looks up past the lens toward −z) |
| 4.40, 264 | where is the foe going? (dives out of frame low-left, across the sun) | toward him: Battle Beast sprints; the foe enters the sky ahead | action (the dive continues into S03's sky) |
| 6.60, 396 | they are on one line; what happens when they meet? | time stretches; the arc reveals them both and the sun | time (the slow ramp starts at 6.40 inside S03) |
| 8.75, 525 | the fists are about to meet | full speed, side-on, the two hits | action (S04's push-in accelerates into the cut) |
| 9.55, 573 | the foe is driven down-right | how big was that? (the dome, the crash) | action (screen-right/down travel continues) |
| 10.55, 633 | where does Battle Beast come down? | he drops into a low frame and lands | action (he falls out of S06, into S07 from the top) |
| 11.75, 705 | he rises; what now? | from the crater: he walks to the rim | gaze (the foe's point of view) |
| 13.05, 783 | he stops at the rim | the roar, frontal | stillness → release |
| 14.60, 876 | the roar settles | the held result | sound (the roar tail into the wind) |

## 3. Shots S00–S09

**How to read this section.**

- Each shot gives its "Information" line, keys, DOF, impulses, framing, clearance, aspect and an alternate.
- Key tables give real t and τ side by side. Times are on the 60 fps grid (frame = round(t·60)).
- Positions are arena space A.
- "BB" is Battle Beast and "TG" the target (the foe).
- Framing is (u, v) at 16:9 unless an aspect is named.
- Body positions are the ⟂ values of section 1.9.

### S00 — Black (0.00–0.30, frames 0–18) · hold · neutral

Black; the sting at 0.05. `rig = "black"` parks the lens on S01's first key, so a late fade-up (up to 1.00, brief §9.7) reveals S01 already in motion.

### S01 — Over the Wall (0.30–2.60, frames 18–156) · reveal, then accompany · neutral · M5, M2

**Information:** a huge lion clears a ruined colosseum wall against the sky, lands hard in the sand on his mace, rises, and looks up at something. Geography: the wall he came over, the floor, the sun on the −x side.

| Real t | τ | Lens (A) | Aim | vFOV | Roll | Ease (pos / aim / fov) |
|---|---|---|---|---|---|---|
| 0.30 | 0.30 | (3.4, 2.2, 28.0) | BB Torso, lag 0.04, + (0, −6.0, 0) | 50 | 0 | — |
| 0.80 | 0.80 | path | BB Torso, lag 0.04, + (0, −5.0, 0) | path | 0 | — / linear / — |
| 1.43 | 1.43 | (3.2, 2.1, 29.6) | BB Torso, lag 0.02, + (0, 0.6, 0) | 47 | 0 | linear / smooth3 / linear |
| 1.80 | 1.80 | path | BB Torso + (0, 0.8, 0) | path | 0 | — / linear / — |
| 2.60 | 2.60 | (2.6, 1.8, 34.4) | BB Torso + (0, 0.9, 0) | 44 | 0 | in2 / smooth / smooth |

- **Composition logic:** a low lens 28 studs in front of L1 looks up at the arcade. The aim holds him high in frame as a silhouette, tilts down with him on a 0.04 s lag, then a 4.8-stud push (`in2`) makes the head snap a full-figure low angle (section 4.1).
- **DOF:** off. The silhouette and the wall need depth.
- **Impulses:** shake {1.43, 0.32, decay 8, dir (0, −1, 0)}; punch {1.43, −0.03, 0.08}.
- **Framing** (numbers in section 3.11): during the vault he sits between the two segment-36 piers, his whole body above the pier tops (v 0.50/0.56 at 0.55) and the seating line (v 0.67), against open sky, at 16 % of picture height. He lands with his feet and the mace head at v ≈ 0.86–0.90 while the sand burst fills the lower third. At the head snap he is a full figure (48 %) with the standing mace beside his right (screen-left) hand, and his eyeline leaves up and over the lens toward the apex: the gaze bridge into S02.
- **The two-column proscenium.** The NW and NNW columns stand 18–21 studs ahead of the opening lens, at screen right and left (31 % of the 0.40 frame is column). They frame the vault as a doorway. The lintel sits above the picture top (elevation 51–54° against a picture top of about 45°).
- **Clearance:** nearest mesh is a rubble rock at 5.46 (0.30) and 4.17 (2.60); the sand at 1.8 (2.60). The line of sight to his torso and head was ray-checked clear at 0.30, 0.45, 0.60, 0.80, 1.00, 1.20, 1.43 and 2.25. At 0.30 the ray passes the arcade at A z 84, x ≈ 0.3, between the piers, 2.2 studs above the 30.5 cap.
- **Aspect:** every witness sits at u 0.50 ± 0.01, so all four aspects pass. At 21:9 the two flanking columns move inward, still clear of him.
- **Alternate:** if C2's vault crest drops below y 34, raise the 0.30 and 0.80 aim offsets by the same amount, so the silhouette margin over the pier tops is kept (P0 is F ± 2). If G1's sand height at the lens is above 0.6 (mound edge), raise every key by the excess.

### S02 — Out of the Sun (2.60–4.40, frames 156–264) · reveal authority · +x · M3, M2

**Information:** the rival, alone and high, beside the sun. He holds, chooses, and commits to the dive (the Thragg study: authority through staging, one dominant silhouette, a chosen change of movement).

| Real t | τ | Lens (A) | Aim | vFOV | Ease (pos / aim / fov) |
|---|---|---|---|---|---|
| 2.60 | 2.60 | (8.89, 82.01, −70.90) | fixed (−6.67, 93.55, −75.87) | 40 | — |
| 3.40 | 3.40 | path | same fixed point | path | — / linear / — |
| 3.75 | 3.75 | path | TG Torso, lag 0.06 | path | — / smooth / — |
| 4.40 | 4.40 | (8.6, 80.9, −69.6) | TG Torso, lag 0.30 | 38 | linear / linear / linear |

- **Composition (solved).** The lens is 13 studs from the apex torso, in front of him and to his left (+x) and below: ¾ front-left, looking up 35°. The fixed aim was solved so that the foe's torso sits on the upper-right third and the FX-SUN core on the lower-left third.
  - The diagonal "foe upper right, sun lower left" is the splash diagonal with the sun standing in for Battle Beast. S04 resolves it by putting the sun between them.
- **The dive.** From 3.40 the aim joins him (3.75), then lets the sampling lag grow from 0.06 to 0.30 s, so the camera is visibly outrun. He crosses right → left and down, passing the FX-SUN core at 4.30–4.39 ("out of the sun"), 9.6 studs from the lens at the cut (brief §6: "lets him pass the lens at 4.30").
- **DOF:** off (a sky background gains nothing from blur).
- **Impulses:** none. Authority is stillness; the dive is carried by the outrun camera and C5's air pressure.
- **Framing:** the foe's torso holds the upper-right third through the apex (67 % of picture height at sF 1), with the sun core on the lower-left third. At 4.30 he crosses the sun core going down-left. Sky only behind him (100 %).
- **Clearance:** 44.5 to the colosseum (the lens is above y 80). The foe passes 9.6 studs from the lens at its closest; QA-CAM-04's 0.5 to actors holds with 7.2 to spare.
- **Aspect:** at 4:3 the sun core is at u 0.19–0.23 and the foe's torso at 0.67–0.69, both inside. The tightest witness margin is the foe's head at 4:3 near 4.23 (0.255 NDC) as he exits. At 21:9 everything moves toward the centre.
- **Target scale (⟂C3, ⟂C7).** This is the cut's tightest framing on the foe. At sF 2.65 a 13-stud foe overfills a 7.5-stud picture. The lens and the fixed aim are therefore relative to the foe's apex torso and scale with sF: lens = TG torso(τ 2.80) + sF·(8.89, −7.99, 5.10); aim = TG torso(τ 2.80) + sF·(−6.67, 3.55, 0.13).
  - C7 adds a `scaleBy = "target"` field (or bakes per-scale keys at bind).
  - At sF ≥ 1.6 the lens is ≥ 20.8 studs away, still in open sky.
- **Alternate:** if C3's dive starts faster (the foe exits before 4.25), keep everything and reduce the 4.40 lag to 0.20.

### S03 — Collision Course (4.40–6.60, frames 264–396; τ 4.40–6.51) · pull-back reveal · +x · M1, M6

**Information:** they are going to meet, both on one line converging on one point in the sky, K, and Battle Beast is the one launching into it. This is the shot where "a zoom out of them going towards each other" happens (owner request).

| Real t | τ | Lens | Aim | vFOV | Ease (lens / aim / fov) |
|---|---|---|---|---|---|
| 4.40 | 4.40 | follow BB root (lag 0.04) + (4.6, 1.5, 3.6) | BB Torso + (−0.8, 0.9, −7.0) | 40 | — |
| 4.75 | 4.75 | follow + offset → (5.4, 1.3, 4.8) at 4.80 | BB Torso + (−0.8, 1.9, −8.0) | path | linear / linear / — |
| 4.70–5.95 | 4.70–5.95 | `toPos` blend to fixed (9.0, 3.0, 38.0) | blend to fixed (0, 13.0, −2.5) by 5.95 | 68 at 5.95 | smooth / smooth / smooth |
| 5.95–6.60 | 5.95–6.51 | fixed (9.0, 3.0, 38.0) | fixed (0, 13.0, −2.5) | 70 at 6.60 | — / — / linear |

- **Pull back and down.** The shot opens behind his right shoulder, 6.7 studs from him at y 5.5. From 4.70 the follow blends to a fixed point while he sprints away: the lens drops 2.5 studs and moves 4.4 right as the FOV widens 40 → 68. Relative to him it pulls back from 6.7 to 24 studs; in the world it travels only 11.
- **Why the end lens is fixed.** Battle Beast stops (load 5.85–6.20) and launches straight up (6.20). A follow would fly up with him; a fixed lens lets the launch leave the frame upward toward K.
- **The colonnade.** In C1's nominal sprint he has already passed under the NW lintel (A z ≈ 45.1) at τ ≈ 4.18. If C2's sprint has him at z ≥ 47 at 4.40, he and the trailing lens pass under the architrave inside S03 (≈ 4.5–4.6), the brief's "framing gift" (open question 7). The camera data does not change either way.
- **DOF:** off (the wide carries the geography).
- **Impulses:** shake {6.20, 0.28, decay 9, dir (0, 1, 0)}, the ground kicking up as he tears out of the sand. The slow ramp starts at 6.40 on real t; the lens holds still through it, so the slow motion reads in the bodies and FX-LAUNCH's rocks, not in a camera change.
- **Framing:** the opening is an over-the-shoulder, his right shoulder and mane filling the left third, the gate and the SE column ahead. The foe enters top right at ≈ 5.60–5.70 (u ≈ 0.66). From 5.70 to the cut, Battle Beast (launch point L at v 0.85), K and the foe share one near-vertical screen line (u 0.42–0.54): "one line, one point". Landmarks: the gate, the SW and SE column tops and the future crater. The PillarCrack at the right edge (u 0.80–0.98) sets up its crack in S06 ("A visual setup that earns its later payoff").
- **Clearance:** the opening lens is 6.7 from his torso and ≥ 2.8 from his swinging arms. The nearest set mesh is sand mound #5 at 4.12 (4.40) and a rubble rock at 2.14 (5.89). Steps: aim 0.50°/frame, position 0.45 studs/frame.
- **Aspect:** at 4:3 the opening torso is at u 0.13, inside. The end frame keeps every witness within u 0.40–0.55 at all aspects. At 21:9 the pillar moves fully into frame, still at the right edge.
- **Alternate:** if the PillarCrack is placed and the lead finds the right-edge pillar too heavy (27 % of the 6.30 frame), move the fixed point to (6.5, 3.2, 39.0) and the aim to (0, 13.0, −2.0). The pillar slides to u ≥ 0.83 with the same composition (verified in the model).

### S04 — The Splash (6.60–8.75, frames 396–525; τ 6.51–6.8375) · slow-motion reveal · +x · clock real · M1, M6

**Information:** the moment before the clash, held. Who is rising (lower left), who is diving (upper right), the sun between them, the torn rocks hanging, the ruins below: the comic splash. Section 4.3 gives the design and the proof; here are the data.

| Real t | τ | Orbit (centre A (0, 30.6, −3.0), ref world): az / r / h | Lens (A) | Aim | vFOV | Roll | Ease |
|---|---|---|---|---|---|---|---|
| 6.60 | 6.5100 | 46.0° / 30.0 / −19.0 | (21.58, 11.60, 17.84) | `mix`(BB Torso, TG Torso), w 0.42 | 56 | 0 | — |
| 8.10 | 6.6600 | 86.71° / 44.20 / −25.62 | (44.13, 4.98, −0.46) | fixed (0.44, 29.26, −1.91) | 44.12 | 6.98 | out (all) |
| 8.40 | 6.6900 | held | held | held | 44.12 | 6.98 | linear (hold) |
| 8.75 | 6.8375 | 86.2° / 38.6 / −22.7 | (38.52, 7.90, −0.44) | held | 41.0 | 6.98 | in (orbit, fov) |

- **Move:** a 40.7° arc in 1.5 s real (radius 30 → 44.2, height 11.6 → 5.0), starting at speed ("out", 0.9 stud/frame: the cut on motion) and settling on 8.10. Static hold 8.10–8.40, kept alive by the bodies at 10 %, the mane and the hanging rocks. Then a 6.3-stud push and 44 → 41 lens on "in" through the ramp-out, cutting on motion into S05.
- **DOF:** off. A comic splash is sharp edge to edge.
- **Impulses:** none. Slow motion is stillness; any shake would read as a camera fault at 10 % speed.
- **Framing:** at the cut Battle Beast rises into frame from below with the sun core entering at the left; by 7.35 the sun has slid into the gap. In the splash hold (frames 486–504) the torsos sit on the lower-left and upper-right thirds, the sun 0.031 picture units below the segment between them, at pitch 29.1° (Battle Beast 24 % of picture height at 49 studs, the foe 13 % at 60). The push to 8.75 tightens without breaking it.
- **Backdrop.** At 8.25 the frame is 94 % sky. The colosseum's ragged −x arcade crosses the bottom edge, tilted by the roll: segments 26 and 28 stand at full height (38) with their banners at v 0.82–0.89, while their broken neighbours fall below the frame. The tops of the NW column and the PillarCrack sit just outside the left edge (u −0.16 and −0.08). At 21:9 the PillarCrack's top enters (u 0.06) and the NW column's top touches the edge.
- **Clearance:**
  - At the start the lens is 5.18 from the PillarCrack and 22.9 from Battle Beast.
  - At the splash the lens (r 44.1 in R, y 5.0) is 3.18 from the E-toppled column's capital (whose far end is at A (52.1, −1.0)). It is inside the brief's safe volume (y < 7, r < 58).
  - The arc passes the NE column at ≥ 6.8 and stays above the N-toppled column (top 5.9).
  - Steps: aim 1.17°/frame, position 0.88 studs/frame (both at 6.617).
- **Aspect:** QA-CAM-10 holds at 16:9 and at 4:3 (BB u 0.256–0.268, TG u 0.737–0.744). At 21:9 and 19.5:9 the torsos sit at u 0.35–0.36 and 0.635–0.65: the composition holds, but not the strict thirds (section 4.3).
- **Alternate:** if C2's or C3's solved bodies at τ 6.66–6.69 move more than 1.0 stud from section 1.9's values, re-solve the 8.10 key with the splash solver (section 4.3). Changing only the orbit radius or height is not enough: the sun's screen position depends on orientation alone. Worked case: C3's draft (apex at x 1.5, constant-acceleration dive) puts the foe's torso at (1.5, 39.1, −13.9) at 8.25, 2.4 studs from section 1.9; this key then leaves him at u 0.667, on the third line. The re-solve gives orbit 86.25° / 44.26 / −25.6, aim (0.45, 29.23, −1.46), roll 7.74°, vFOV 43.04, and puts BB at (0.322, 0.707), TG at (0.679, 0.290) and the sun at (0.494, 0.553), 3.3 from the E-toppled capital.

### S05 — Clash (8.75–9.55, frames 525–573; τ 6.8375–7.5208) · punctuate, twice · +x · clock τ · M2, M4

**Information:** the fists meet (K-05) and the second blow lands (K-06), the decisive one, at the exact frame the server applies damage. Both full bodies read side-on.

| Real t | τ | Lens (A) | Aim | vFOV | Ease (lens / aim) |
|---|---|---|---|---|---|
| 8.75 | 6.8375 | (23.6, 26.0, 2.2) | `mix`(BB Torso, TG Torso), w 0.5 | 52 | — |
| 9.00 (hold to 9.05) | 7.0875 | (21.9, 26.2, 1.2) | fixed (0, 27.4, 0.4) | 52 (punch −5 %) | out2 / out2 |
| 9.30 (hold to 9.3667) | 7.3375 | (21.5, 26.3, 0.9) | fixed (0, 27.4, 0.4) | 52 (punch −10 %) | linear / linear |
| 9.55 | 7.5208 | (23.6, 25.8, −0.8) | fixed (0, 28.4, −2.4) | 52 | out / smooth |

- **Move:** 1.9 studs in on "out2" into K-05 (τ frozen frames 540–542); 0.5 studs more through the haymaker, frozen again 558–561; then 2.7 studs out with the aim lifting toward Battle Beast's recoil while the foe leaves right and down (brief §6).
- **DOF:** focus = aim, radius 8, far 0.25. The ruins 100+ studs beyond soften behind the contact; both bodies (within ±6 studs of the focus) stay sharp.
- **Impulses (real t):** {9.00, 0.35, decay 10, dir (1, 0, 0)}, a lateral jolt along the line of the fists; {9.30, 0.60, decay 8, dir (0.6, −0.8, 0)}, the jolt along the blow (screen right and down).
- **Punch (τ):** {7.0875, −0.05, 0.07}; {7.3375, −0.10, 0.083}. Both hold at full depth through their hit-stops.
- **Framing:** at K-05 the fists meet on K at the frame's centre; Battle Beast is 45 % and the foe 30 % of picture height, both full bodies. At K-06 the receiving chest is up-right of K; by 9.50 the foe drops right-down while Battle Beast rises. The sun stays above the picture top (v −0.10 to −0.15) through both hits, so the two flashes are the only bright events (QA-VFX-02, -06). The SW column's top behind the clash (0.61, 0.67) is the one architectural anchor.
- **The 9°/frame allowance (QA-CAM-02)** is not needed: the aim moves at most 1.50°/frame (8.767, the mix-to-fixed handover) and 0° during the holds.
- **Clearance:** the lens is at y 26 in open air, 18.7 from the NE column's abacus; at least 17 studs from Battle Beast's torso.
- **Aspect:** at 4:3, BB at u 0.40 and TG at 0.61 at K-05; at 21:9 and 19.5:9 nearer the centre. The tightest margin over the shot is Battle Beast's torso entering from the bottom at 8.75 (0.145 NDC).
- **Target scale (⟂C3).** C3 solves K-05/K-06 per scale. For sF > 1.3 the lens offsets from the aim point scale by (1 + 0.35·(sF − 1)), keeping both full bodies in frame (at sF 2.0: 30 studs out, the same vFOV).
- **Alternate:** if C3's K-05 torso positions differ from section 1.9 by more than 1 stud, keep the lens and move the fixed aim to the midpoint of the two solved torsos at τ 7.0875, raised 0.5.

### S06 — The Boom (9.55–10.55, frames 573–633; τ 7.5208–8.5208) · prove scale · +x · M4

**Information:** how big that was. The dust dome rolls over the ruins, the column cracks, the foe streaks into the floor at X (10.20) and the crater bursts, while Battle Beast falls back toward the floor.

| Real t | τ | Lens (A) | Aim | vFOV | Ease |
|---|---|---|---|---|---|
| 9.55 | 7.5208 | (52.0, 50.0, 34.0) | fixed (0, 12.0, −8.0) | 58 | — |
| 10.55 | 8.5208 | (49.0, 46.5, 31.0) | fixed (0, 9.0, −12.0) | 56 | linear (lens, fov), smooth (aim) |

- **Why high.** The brief allows high (above y 40) or low (r < 58). C1 takes high: it is the only shot that shows the arena floor as a plan, so the dome reads as a shape spreading over known ground. The crater lands on the same floor the viewer saw in S03. The lens drifts 5.5 studs down and in, a slow settle: the camera reacts to the blast without shaking.
- **DOF:** off.
- **Impulses:** the 9.30 impulse's tail carries over from S05 (cross-cut summation); {10.20, 0.30, decay 7, dir (0, −1, 0)}, the crash, felt at a distance.
- **Framing:** the foe's flight from K to X reads as a down-right diagonal and lands on X at 10.20 near the centre; Battle Beast arcs over and falls toward L2. Anchors:
  - the SE and SW column tops and the gate in the background;
  - the PillarCrack in the lower-left foreground, where FX-PILLAR's crack plays (⟂C4);
  - the NE column top at the bottom-right corner;
  - the launch point L.

  The bodies are small (Battle Beast 12 %): this is the scale shot.
- **Clearance:** 20.6 to the nearest banner; the lens stays above y 46 (the brief's safe volume).
- **Aspect:** all witnesses within u 0.43–0.56; every aspect passes.
- **Alternate:** if C4's dome hides X at 10.20 in the effects-on still, lower the aim to (0, 6.0, −14.0) at 10.55, so the crater sits nearer the centre as the dust thins.

### S07 — Landing (10.55–11.75, frames 633–705; τ 8.5208–9.7208) · consequence on him · +x · M5

**Information:** the winner comes down. He drops into frame, lands in a feral three-point landing that sinks and holds, and rises. Behind him is the floor he crossed; in the far background, the mace he left in the sand.

| Real t | τ | Lens (A) | Aim | vFOV | Ease |
|---|---|---|---|---|---|
| 10.55 | 8.5208 | (7.0, 1.4, −21.0) | fixed (1.0, 3.0, −11.5) = L2 + 3 | 54 | — |
| 11.20 | 9.1708 | path | fixed (same) | 54 | — / linear / — |
| 11.75 | 9.7208 | (6.5, 1.8, −20.1) | BB Torso + (0, −0.9, 0) | 58 | smooth3 / smooth / smooth |

- **Composition logic.** The aim is pinned on the landing spot, so he drops in from the top of frame (torso v 0.11 at 10.62, above the frame before that). He lands at frame centre (10.70), holds, then the aim rises with him and the lens widens to keep his feet in.
- **DOF:** focus BB Torso, radius 6, far 0.15, near 0.35. The landing dust rolling past the lens softens, and he stays sharp.
- **Impulses:** shake {10.70, 0.40, decay 9, dir (0, −1, 0)}; punch {10.70, −0.04, 0.08}.
- **Framing:** he is above the frame until ≈ 10.60, lands at frame centre with the three-point contact at v ≈ 0.83–0.88, and stands to 82 % of picture height. Behind him (looking +z and −x), all to his left: the segment-36 piers he came over in S01, the NW and NNW column tops, the planted mace and L. This is the shot that ties the ending to the opening geography.
- **Clearance:** sand at 1.4–1.8; the nearest rock is 10.3 away; 7.6 from the crater centre X (rim 5.8, ⟂C4); 5.2 from the lying foe's torso.
- **Aspect:** 4:3 and wider are identical in u (he is centred). The tightest margin is his head on entry at 10.67 (0.114 NDC).
- **Alternate:** if C2's landing spot moves within L2's F ± 1.5, move the fixed aim with it. If the solved three-point pose puts his palm or feet below v 0.9375, widen the 10.55–11.20 lens to 57.

### S08a — To the Rim (11.75–13.05, frames 705–783; τ 9.7208–11.0208) · threat from below · neutral

**Information:** from the beaten foe's side of the crater, the winner walks in: three planted steps, and he stops at the rim above us.

| Real t | τ | Lens (A) | Aim | vFOV | Ease |
|---|---|---|---|---|---|
| 11.75 | 9.7208 | (5.0, 1.85, −29.7) | BB Torso + (0, −0.4, 0) | 60 | — |
| 13.05 | 11.0208 | (4.8, 1.9, −29.3) | BB Torso + (0, −0.8, 0) | 58 | linear |

- **Position.** The lens sits on the crater's far lip (7.2–7.6 from X, outside a 5.8 rim, y 1.85), looking up +z past the lying foe at Battle Beast walking toward the lens. The 0.4-stud creep forward and 2° narrowing over 1.3 s let him grow from 18.5 to 12.1 studs away. The camera does not chase him; he comes to it.
- **DOF:** focus BB Torso, radius 7, far 0.12. The foe, 7–8 studs from the lens and within the focus band, stays sharp.
- **Impulses:** {11.95, 0.08, 14, (0, −1, 0)}, {12.45, 0.08, 14}, {12.95, 0.10, 14}: the weight of each footfall (K-09…K-11), small enough to read as mass, not as shake.
- **Framing:** he walks in at frame centre, growing from 31 % to 73 % of picture height, feet in; the foe's torso is in the lower-right foreground. At the stop the planted mace, the NW column top and the arcade piers stand left of him, clear of his outline, and the cracked PillarCrack is at the far left.
- **Tangency check:** at 12.2 the NW column top passes within 0.01 of his left edge for about 0.3 s while he walks. At the stop (12.95–13.05) every background vertical is ≥ 0.04 clear of his outline (323 ledger L04-0021).
- **Clearance:** sand 1.85; rubble 5.2; the foe's torso 7.2–7.6 (crude sphere 4.8).
- **Aspect:** the tightest margin is the foe's torso at 4:3 at 11.95 (0.171 NDC). At 21:9 the foe is at u 0.71.
- **Target scale (⟂C3).** A lying foe at sF 2.65 extends up to 6.6 studs from X. If C3's lying pose puts any foe part within 1.1 studs of the lens path (0.5 law + 0.6 margin), slide both keys outward along the view axis by the excess. The same rule applies to S08b.
- **Alternate:** if C4's crater rim radius exceeds 5.8, move both keys −z by (R_rim − 5.8) so the lens stays outside the rim.

### S08b — The Roar (13.05–14.60, frames 783–876; τ 11.0208–12.5708) · release · neutral

**Information:** the roar, his signature. Inhale 13.05–13.30, roar 13.30–14.20, settle 14.20–14.60. It is frontal and low, his face to the sky, the pressure pushing dust out along the ground (FX-ROAR).

| Real t | τ | Lens (A) | Aim | vFOV | Ease |
|---|---|---|---|---|---|
| 13.05 | 11.0208 | (−4.5, 2.3, −31.0) | BB Head + (0, −1.6, 0) | 54 | — |
| 14.60 | 12.5708 | (−4.3, 2.2, −30.0) | BB Head + (0, −1.4, 0) | 54 | linear |

- **Position.** The lens is in front of him and a little to his left (the −x side), on the far side of the crater (8.4 → 7.4 from X), looking up 12–14°. The sun is behind the lens, so his face and mane are front-lit in warm light during the roar.
  - The lens was moved from −2.2 to −4.5 so that the PillarCrack stands entirely behind his silhouette (u 0.51 against his 0.42–0.58) instead of grazing his outline, and the NW column top and the mace clear his right side.
- **DOF:** focus BB Head, radius 5, far 0.20.
- **Impulses:** {13.30, 0.24, decay 5, dir (0, 0, 1)} and {13.62, 0.16, decay 6, dir (0, 0, 1)}: the roar's pressure pushing toward the viewer, twice, as one rumble about 0.6 s long. It is not continuous shake: both impulses are gone (< 0.1 % of full scale) by 14.40.
- **Framing:** head at v ≈ 0.37, torso 0.56–0.57, knees at the picture bottom (a medium shot). There is sky above his head for the roar to go into (about a third of the frame), with the NW column top and the mace at his right. The foe is below the frame by design (S08a already placed him).
- **Clearance:** 1.91 to a rubble rock; 7.4–8.4 from X; 5.0 from the foe's torso.
- **Aspect:** centred; every aspect passes (tightest margin 0.485 NDC).
- **Alternate:** if C4's FX-ROAR dust rises above his chin in this lens, raise both keys by 0.6 (pitch down 2°) so the ground ring reads below his face.

### S09 — Worthy (14.60–18.00, frames 876–1080; τ 12.5708–15.9708) · the held result · +x

**Information:** the outcome as one image. The winner stands on the rim with the sun behind him, mane in the wind; the beaten rival lies in the crater; the ruins hold. The camera eases back and up a little and stays.

| Real t | τ | Lens (A) | Aim | vFOV | Ease |
|---|---|---|---|---|---|
| 14.60 | 12.5708 | (15.0, 2.0, −15.0) | BB Torso + (0, 1.0, −1.5) | 60 | — |
| 18.00 | 15.9708 | (18.6, 2.8, −13.4) | BB Torso + (0, 1.0, −2.5) | 62 | out2 (all) |

- **The move.** A 4.0-stud push-out with a 0.8-stud crane-up on "out2": it starts at 2.4 studs/s and settles by the cover at 17.50. The lens is still moving under the black (17.80–18.00), so control returns from a camera that was never frozen.
- **DOF:** focus BB Torso, radius 14, far 0.10, near 0.25. It softens the sand nearest the lens and keeps the crater and the far wall sharp.
- **Impulses:** none.
- **Framing:** he stands centre-left (42 % of picture height), feet at v ≈ 0.81. The foe lies low right in the crater. The FX-SUN core is up-left of his head, behind his back (he faces screen right). The splash diagonal is inverted: sun upper left, winner standing, rival low right ("Design the ending image before the middle spectacle"). The SW column top and the gate flank him without touching his silhouette.
- **Head turn (⟂C2).** C2's slow head turn toward the sun (−x) is away from this lens. Up to 35° of turn keeps his face in a three-quarter profile; beyond that the shot shows the back of his mane. Default: turn ≤ 35°.
- **Clearance:** sand 2.0–2.8; the nearest rock 6.7; 17.5–21.5 from the foe.
- **Aspect:** tightest margin is the foe's torso at 14.60 (0.214 NDC). At 21:9 and 19.5:9, everything sits within u 0.37–0.59.
- **Alternate:** if FX-SUN's core overlaps his head at any aspect (C4's final size), raise both lens keys by 0.4. The camera pitches 1.3° down and the sun climbs 1.3° on screen, away from him.
- **Exit:** cover 17.50 → black by 17.80 → restore under black → fade up to gameplay by 18.00 (brief §6, §8.3). The image already shows where he is and which way the arena lies when control returns ("Return to gameplay with an orientation the player can use").

### 3.11 Framing at the key frames (16:9, picture coordinates)

| Real t | Frame | τ | Shot | BB head | BB torso | TG torso | Other |
|---|---|---|---|---|---|---|---|
| 0.30 | 18 | 0.30 | S01 | (0.500, 0.359) | (0.500, 0.396) | — | piers (0.536, 0.439), (0.406, 0.498); tier line v 0.61 |
| 0.55 | 33 | 0.55 | S01 | (0.501, 0.349) | (0.501, 0.390) | — | piers v 0.498, 0.557; tier line v 0.671 |
| 1.43 | 86 | 1.43 | S01 | (0.502, 0.475) | (0.502, 0.600) | — | mace (0.464, 0.448) |
| 2.25 | 135 | 2.25 | S01 | (0.500, 0.413) | (0.500, 0.554) | — | feet 0.848; mace (0.456, 0.481) |
| 2.90 | 174 | 2.90 | S02 | — | — | (0.635, 0.396) | TG head (0.626, 0.249); sun (0.288, 0.731) |
| 3.40 | 204 | 3.40 | S02 | — | — | (0.643, 0.390) | sun (0.267, 0.749) |
| 4.30 | 258 | 4.30 | S02 | — | — | (0.324, 0.675) | TG head (0.209, 0.789); sun (0.197, 0.747) |
| 4.40 | 264 | 4.40 | S03 | (0.218, 0.208) | (0.223, 0.836) | above frame | gate (0.52, 0.30); SE column top (0.84, 0.21); X (0.80, 0.56) |
| 5.70 | 342 | 5.70 | S03 | (0.407, 0.574) | (0.404, 0.680) | (0.544, 0.089) | K (0.497, 0.161) |
| 6.20 | 372 | 6.20 | S03 | (0.429, 0.649) | (0.427, 0.741) | (0.531, 0.125) | K (0.495, 0.184); L (0.425, 0.848) |
| 6.50 | 390 | 6.4859 | S03 | (0.458, 0.276) | (0.458, 0.339) | (0.524, 0.142) | K (0.495, 0.190); gate top (0.41, 0.53); SW top (0.24, 0.45) |
| 6.60 | 396 | 6.5100 | S04 | (0.250, 0.733) | (0.236, 0.863) | (0.637, 0.311) | sun (0.118, 0.402) |
| 7.35 | 441 | 6.5850 | S04 | (0.299, 0.696) | (0.290, 0.771) | (0.702, 0.266) | sun (0.441, 0.540) |
| 8.10 | 486 | 6.6600 | S04 | (0.325, 0.647) | (0.317, 0.716) | (0.683, 0.284) | sun (0.492, 0.554); K (0.471, 0.532) |
| 8.25 | 495 | 6.6750 | S04 | (0.329, 0.637) | (0.321, 0.705) | (0.677, 0.290) | sun (0.492, 0.554) |
| 8.40 | 504 | 6.6900 | S04 | (0.334, 0.627) | (0.326, 0.695) | (0.672, 0.297) | sun (0.492, 0.554) |
| 8.70 | 522 | 6.7882 | S04 | (0.340, 0.586) | (0.332, 0.661) | (0.652, 0.321) | sun (0.490, 0.560) |
| 8.90 | 534 | 6.9875 | S05 | (0.388, 0.504) | (0.388, 0.635) | (0.647, 0.227) | BB feet 0.905 |
| 9.00 | 540 | 7.0875 | S05 | (0.426, 0.475) | (0.426, 0.615) | (0.579, 0.342) | K (0.511, 0.463); BB feet 0.900 |
| 9.30 | 558 | 7.3375 | S05 | (0.440, 0.416) | (0.439, 0.567) | (0.608, 0.301) | K (0.512, 0.460) |
| 9.50 | 570 | 7.4708 | S05 | (0.424, 0.344) | (0.424, 0.467) | (0.610, 0.501) | — |
| 9.80 | 588 | 7.7708 | S06 | (0.461, 0.203) | (0.462, 0.243) | (0.530, 0.364) | K (0.447, 0.292) |
| 10.20 | 612 | 8.1708 | S06 | (0.474, 0.274) | (0.475, 0.312) | (0.558, 0.542) | X (0.558, 0.555); SE top (0.69, 0.21); PillarCrack top (0.27, 0.70) |
| 10.50 | 630 | 8.4708 | S06 | (0.490, 0.428) | (0.490, 0.461) | (0.555, 0.538) | L (0.34, 0.80) |
| 10.62 | 637 | 8.5908 | S07 | above frame | (0.483, 0.110) | behind lens | — |
| 10.70 | 642 | 8.6708 | S07 | (0.500, 0.264) | (0.500, 0.511) | behind lens | piers (0.22, 0.29); mace (0.19, 0.60) |
| 11.70 | 702 | 9.6708 | S07 | (0.500, 0.172) | (0.500, 0.402) | behind lens | feet 0.92; NW top (0.29, 0.31) |
| 11.95 | 717 | 9.9208 | S08a | (0.500, 0.342) | (0.500, 0.473) | (0.773, 0.743) | feet 0.746 |
| 12.95 | 777 | 10.9208 | S08a | (0.500, 0.230) | (0.500, 0.429) | (0.702, 0.796) | feet 0.863; mace (0.33, 0.62); NW top (0.38, 0.35) |
| 13.30 | 798 | 11.2708 | S08b | (0.500, 0.367) | (0.500, 0.560) | below frame | NW top (0.72, 0.41); mace (0.68, 0.72) |
| 14.00 | 840 | 11.9708 | S08b | (0.500, 0.372) | (0.500, 0.570) | below frame | — |
| 15.50 | 930 | 13.4708 | S09 | (0.448, 0.415) | (0.447, 0.555) | (0.585, 0.763) | sun (0.348, 0.156); X (0.586, 0.834) |
| 17.50 | 1050 | 15.4708 | S09 | (0.443, 0.424) | (0.442, 0.548) | (0.562, 0.726) | sun (0.333, 0.109); SW top (0.31, 0.32); gate top (0.60, 0.33) |

## 4. The signature moves

### 4.1 S01: the wall-crest silhouette and the tilt-down

The silhouette is a geometric fact of segment 36 of the colosseum, not a lighting trick. At the crossing (A x ≈ 0, z 82–86) the arcade has piers at A (−3.4, 83.9) and (9.8, 83.4), capped at 30.5 and 26.9, and is open between them above the 17–18 band; the seating behind tops out at 21.4. From the opening lens 2.2 studs above the floor, the seating edge is at about 19.6° elevation, the pier caps at 24–27° and Battle Beast's torso at the crest at 31°. He is therefore against open sky, framed by two piers. P0 is F ± 2: if C2 lowers the vault, the alternate moves the aim, not the lens.

The tilt-down is an aim move on a 0.04 s lag. The offset closes from −6 to +0.6 between 0.30 and 1.43, so he travels from the top third to the centre while the frame sinks with him; the fastest frame is 2.12°/frame at 1.45 (QA-CAM-02 allows 6). The lens moves only 1.6 studs before the landing, so the background stays put while he falls through it: a camera that falls with a falling subject removes the fall ("Flight choreography built from destinations and decisions"). After the landing the `in2` push delivers the head snap as a full figure with the mace beside him.

### 4.2 S03: the pull-back reveal

The dolly-out and the FOV widening have different owners, so they can be reviewed separately ("Choosing a dolly move or a field-of-view change"). The dolly-out is mostly his: he sprints away from a lens that `toPos` brings smoothly to a stop, never reversing and never accelerating toward him. The widening is the lens's: 40 → 68 by 5.95 and 70 by 6.60, bringing in the sky, K and then the diving foe. Phase C reviews once with the FOV frozen at 68 (both bodies must still read by 5.95) and once with the lens frozen at its 4.40 position.

The end frame puts Battle Beast at L, K and the foe on one near-vertical screen line (u 0.42–0.54). Their line points almost into the lens, so it reads as a collision course rather than a lateral pass, and it leaves the lateral, sunlit view for S04 to reveal. The pillar at the right edge is set up here to crack in S06.

### 4.3 S04: the slow-motion arc that lands on the splash

**What QA-CAM-10 demands.** In 8.10–8.40 (frames 486–504):

- Battle Beast's torso in the lower-left third, the foe's in the upper-right third;
- the FX-SUN core between them;
- lens pitch ≥ 25° up.

**Why the brief's lens cannot do it.** FX-SUN sits along the fixed direction s = (−0.891, 0.454, −0.023): azimuth −x, elevation 27°. "Between them on screen" means the ray from the lens along s passes through the gap between the two bodies. So the lens lies on a line from a gap point G back along −s:

L = G + λ·(0.891, −0.454, 0.023)

The pair's middle at τ 6.675 is (0, 30.6, −3.1). For "just below the gap", G is taken 2–3 studs lower, ≈ (0, 27.5, −1.6). With the lens height h, λ = (27.5 − h)/0.454.

| Lens height h | λ | Lens (x, z) | Comment |
|---|---|---|---|
| 2 | 56 | (50.0, −0.3) | inside the E-toppled column's capital (A (52.1, −1.0), radius 3.1, top 5.9); impossible |
| 5 | 50 | (44.2, −0.5) | 3.2 clear of that capital, inside the safe volume (r < 58 at y < 7); chosen |
| 10 | 39 | (34.3, −0.7) | possible, but less worm's-eye |
| 14 | 30 | (26.5, −0.9) | needs a 69° lens; the figures shrink toward the edges |

From the brief's nominal lens (30, 1.5, 2) the sun is lower than both bodies, so it cannot sit "between" them (conflict 1). The pitch follows from the same geometry: with the sun mid-picture the axis is within a few degrees of 27°, and the solved 29.1° satisfies "≥ 25°".

**The solve.** `splash.py` runs a Nelder–Mead search over lens (x, y, z), yaw, pitch, roll and vFOV, minimising the squared screen error of Battle Beast's torso → (0.31, 0.70), the foe's torso → (0.69, 0.30) and the sun → (0.50, 0.55) at 8.25, with pitch ≥ 25.5, set clearance ≥ 3.0, the requested lens height and a small roll penalty. At h = 5 it returns lens (44.13, 4.98, −0.46), yaw −91.9°, pitch 29.05° (the fixed aim point (0.44, 29.26, −1.91) is 50 studs along that ray), roll +6.98° and vFOV 44.12, with residuals below 0.015 in every coordinate.

**Why the roll.** The pair's world diagonal at τ 6.675 rises 19.7 studs over 24.3 studs of z: 39° in the action plane. The picture is 2.22 : 1 (16:9 with the bars), so the diagonal between its thirds points (1/3, 2/3) and (2/3, 1/3) runs at atan(1/2.22) = 24°. Without roll the solver could not put both torsos on their thirds at a size that keeps Battle Beast's legs in frame. It needed about 7° of authored Dutch angle; the worm's-eye perspective, which flattens the diagonal, closes the rest of the gap.

The roll is declared (QA-CAM-07) and eased in over the arc, so it reads as part of the move; the broken arcade along the bottom edge shows the tilted horizon of a comic splash.

**Real time and body time.** The orbit, aim, roll and FOV keys run on real t and the bodies on τ(t). The camera covers 40.7° and about 32 studs of path in 1.5 s while the pair covers 5–6 studs: the arc reveals the lateral geometry that S03's depth view hid, then stops. 323's S06 proved this full-speed camera around a slowed subject; here it ends on a composition instead of passing through one. Every value is sampled from time, so the arc is identical at every frame rate (QA-FPS-01).

**Why the arc starts high.** A low +x orbit at radius 30–44 runs into the N-toppled column, the NE column and the E-toppled capital (section 1.7). The arc starts at y 11.6 above the toppled drums and reaches its lowest point, y 5.0 and 3.2 from the E-toppled capital, exactly on the splash.

**QA-CAM-10 probe (proposed to C8).** At 16:9, every frame 486–504:

- BB torso u ≤ 1/3 and v ≥ 2/3; TG torso u ≥ 2/3 and v ≤ 1/3;
- the FX-SUN core's projected centre inside the rectangle the two torsos span, and at most 0.08 picture units from the BB–TG segment, on the lower side;
- camera pitch (look vector y) ≥ sin 25°.

| Measure (planning model) | Value |
|---|---|
| BB torso | (0.317–0.326, 0.716–0.695) |
| TG torso | (0.683–0.672, 0.284–0.297) |
| Sun's distance to the segment | 0.031, below |
| Pitch | 29.1° |

Margins are thin on u (0.007 at 8.40) because the thirds are exact targets; a body change of about 1 stud breaks them, so the re-solve rule below is part of the shot.

At 4:3 the probe passes with more room. At 21:9 and 19.5:9 it is reported, not judged: wider screens show more sky on both sides, and the torsos sit at u 0.35/0.64 there.

**Re-solve rule.** If C2/C3's solved torsos at τ 6.66–6.69 differ from section 1.9 by more than 1.0 stud, rerun `splash.py` with the solved torsos at τ 6.675. Then:

- write the 8.10/8.40 orbit key and the fixed aim point;
- keep 8.75's key at the same proportional push (r × 0.873, h + 2.9);
- log before and after.

If FX-SUN moves (C4/G1), rerun with the new s. FX-SUN is our own effect along a chosen direction, so it need not match Roblox's sun exactly; 323 could not steer `GetSunDirection` (06 Build log FOUND 2).

**What the effects must leave clear (⟂C4):**

- the FX-SUN core at most 0.05 picture height in radius (≈ 2.2° at vFOV 44), so it stays 0.17 from the nearer torso;
- FX-LAUNCH's hanging rocks and sand kept out of a 0.06 radius around both torsos, both heads, the two fists and the sun core in 8.10–8.40, with the comic's floating debris placed around that clear window. Rocks nearer the lens than Battle Beast are allowed, if they stay below his torso on screen.

**Why no S04b.** The brief offers a close profile of the two fists 0.5 studs apart at 8.40–8.75. With the locked rate map, τ at 8.75 is 6.8375 and K-05 is at τ 7.0875. In C1's nominal bodies the torsos are still 21 studs apart at 8.75 and the fists about 14. They close at about 60 studs/s and meet only in the last 0.25 s, all of it at full speed after the cut. A 0.5-stud insert would need different bodies or a different rate map, both locked or owned elsewhere. S04 therefore stays one unbroken shot. Its 8.40–8.75 push-in is the anticipation, and S05 delivers the release on a cut (conflict 2).

### 4.4 S05: the two hits

K-05 and K-06 are 0.30 s apart. Cutting between them would put three cuts inside 0.8 s around the decisive contact, against the owner's "never cram several actions into a blink" ("Action density is different from cutting faster"). One side-on camera shows the fists meeting on K, the guard opening, the haymaker crossing the frame, the chest receiving it at 9.30 and the knock-down leaving right and down.

On the τ clock the lens, the aim and the punch freeze on the two hit-stops while the shake runs on real t (323's S10b). The punch depths (−5 %, −10 %) and the shake traumas (0.35 lateral, 0.60 along the blow) escalate, so the second hit reads as the bigger one. The sun is held above the picture top, so no bright disc sits in the frames QA-VFX-06 measures. The aim uses at most 1.5°/frame of QA-CAM-02's 9: the force is in the bodies, the punch and the shake, not in a whip of the camera that would hide the contact ("Compose the impact in screen space before adding shock").

### 4.5 S09: the final image

The ending inverts the splash. In S04 Battle Beast is small, lower left and rising, the foe upper right and diving, the sun between them. In S09 Battle Beast stands centre-left at 42 % of picture height on firm ground, the foe lies low right in the crater, and the sun is upper left, behind the winner. The camera eases back 4 studs and up 0.8 on a decelerating curve, so the last unfaded frame (17.50) is nearly still without being frozen; the mane and haze carry the motion (C2's noise, C4's motes). The low lens keeps him above the far arcade, with the gate screen-right of him and the SW column screen-left. The planted mace cannot be in this image: it stands 74 studs along +z, 90° from the sun's azimuth (conflict 5).

## 5. Lens table

vFOV is Roblox's vertical field of view; hFOV is at 16:9. "Subject" is the key subject's share of picture height (the 80 % letterboxed band) at the stated distance, for Battle Beast 7.5 studs and the foe 5 (sF 1). The steps are the planning model's 60 Hz maxima; clearance is the swept minimum (240 Hz) to the set.

| Shot | vFOV | hFOV 16:9 | Key moment / subject / distance | Subject | Pitch | Aim °/f | Pos st/f | Set clearance |
|---|---|---|---|---|---|---|---|---|
| S01 | 50 → 44 | 79.3 → 71.4 | 0.55 BB 63.7; 2.25 BB 24.0 | 16 %; 48 % | +27.5 … +1.9 | 2.12 | 0.14 | 1.8 (sand); rock 4.2 |
| S02 | 40 → 38 | 65.8 → 62.9 | 2.90 TG 13.0 | 67 % | +35.2 … +39.0 | 0.95 | 0.02 | 44.5 |
| S03 | 40 → 70 | 65.8 → 102.4 | 4.40 BB 6.7 (OTS); 6.20 BB 23.8 | close; 19 % | −2.7 … +13.6 | 0.50 | 0.45 | 2.1 (rock) |
| S04 | 56 → 44.1 → 41 | 86.8 → 71.5 → 67.3 | 8.25 BB 49, TG 60 | 24 %; 13 % | +29.1 … +29.3 | 1.17 | 0.88 | 3.2 (E-toppled capital) |
| S05 | 52 (punch −5 %, −10 %) | 81.9 | 9.00 pair 22.5 | 45 %; 30 % | +2.9 … +9.7 | 1.50 | 0.57 | 18.7 |
| S06 | 58 → 56 | 89.2 → 86.8 | 10.20 BB 72 | 12 % | −30.0 … −29.5 | 0.07 | 0.09 | 20.6 |
| S07 | 54 → 58 | 84.3 → 89.2 | 11.70 BB 10.3 | 82 % | +5.7 … +10.2 | 0.44 | 0.02 | 1.4 (sand); rock 10.3 |
| S08a | 60 → 58 | 91.5 → 89.2 | 12.95 BB 12.1 | 73 % | +6.9 … +8.8 | 0.22 | 0.01 | 1.85 (sand); rock 5.2 |
| S08b | 54 | 84.3 | 13.30 BB head 14.2 | medium (knees up) | +11.8 … +13.9 | 0.03 | 0.01 | 1.9 (rock) |
| S09 | 60 → 62 | 91.5 → 93.8 | 17.50 BB 18.4 | 42 % | +7.9 … +13.0 | 0.08 | 0.04 | 2.0 (sand); rock 6.7 |

Actor clearance (lens to the nearest body, less a 2.4–2.6 body radius) is ≥ 2.8 everywhere: S03's over-the-shoulder at 4.40 is the closest.

## 6. Backdrop audit

Shares come from 448 rays (32 × 14) across the 16:9 picture through the planning model. The arcade counts as solid up to each cap, so arches that really show sky count as colosseum: the sky shares are conservative. Mesas are listed by their `mesas_xhz` index when their tops project inside the frame (some may hide behind the arcade). The two baked moons (A (0.85, 0.44, 0.29) and (0.51, 0.64, 0.58)) are in no shot's frame: they sit behind every +x camera and above S08's frames.

| Shot (t) | Sky | Colosseum | Floor | Columns / pillar | Rubble | Landmarks and notes |
|---|---|---|---|---|---|---|
| S01 (0.40) | 28 % | 39 % | 0 | 31 % | 0 | the segment-36 piers flanking him; NW/NNW columns as a proscenium; mesas 6, 7 behind the wall |
| S01 (1.43) | 0 | 58 % | 15 % | 18 % | 8 % | landing on the floor in front of the wall; the mace beside him |
| S02 (3.00) | 100 % | 0 | 0 | 0 | 0 | sky and the sun only |
| S03 (4.50) | 4 % | 40 % | 39 % | 9 % | 3 % | his shoulder and mane; the gate ahead; the SE column; the floor he runs over |
| S03 (6.30) | 33 % | 17 % | 16 % | 3 % + pillar 27 % | 4 % | K, the gate, the SW and SE columns; the PillarCrack at the right edge; mesas 2–4 |
| S04 (6.70) | 84 % | 10 % | 0 | 2 % | 0 | sky; the arcade bottom left |
| S04 (8.25) | 94 % | 4 % | 0 | 0 | 0 | sky; segments 26/28 with banners along the tilted bottom edge; mesa 9 |
| S05 (9.00) | 50 % | 43 % | 0 | 2 % | 0 | the −x arcade and banners behind the pair; the SW column top |
| S06 (10.20) | 0 | 46 % | 31 % | 8 % + pillar 4 % | 7 % | the whole floor as a plan: X, L, the SE/SW columns, the gate, the PillarCrack |
| S07 (10.75) | 29 % | 25 % | 29 % | 8 % + pillar 3 % | 3 % | the wall he came over (segment 36), the NW/NNW columns, the mace, L |
| S08a (12.95) | 32 % | 26 % | 29 % | 6 % + pillar 6 % | 1 % | the foe in the foreground; the mace and the NW column beside him |
| S08b (13.60) | 34 % | 29 % | 19 % | 10 % + pillar 4 % | 1 % | sky above his head; the NW column top and the mace to his right |
| S09 (17.50) | 22 % | 31 % | 27 % | 10 % | 3 % | the gate and the SW column flanking him; the crater; the sun upper left |

No shot shows the void or an unfinished edge. The 281 horizon (dunes from r 95, mesas, the closed butte ring) surrounds every view. Phase C confirms presence on the viewing client after the stage reports ready (323 L01-0133).

## 7. Camera data in the spec schema (`BeastData324.camera`)

Field names follow the 323 composer (`compileCamera`, `C.Camera`, `lensPos`, `target`, `shake`) with the 324 deltas:

- `space = "arena"`;
- `clock = "real" | "tau"`, with τ shots clamped to [Tau(t0), Tau(t1)] (section 1.2);
- `follow.toPos` (rename of `toTrain`);
- `side = "plusX" | "neutral"` (QA-CAM-06 bookkeeping);
- punch on the shot clock. ⟂C7

Actor names are `"beast"` and `"target"`. Every position is in A. S05's key times are τ; every other shot's are real t. Shake times are always real t.

Values that depend on another chapter are nominal and are regenerated by the rules in section 3:

- S02 positions × sF about the apex torso;
- S05 offsets × (1 + 0.35(sF − 1)) above sF 1.3;
- S04's 8.10–8.75 keys by the splash re-solve;
- S07's aim on C2's L2.

The block below was emitted from the planning model's data and parses with StyLua 2 (`--syntax Luau`).

```lua
return {
	shots = {
		{ id = "S00", t0 = 0.00, t1 = 0.30, rig = "black", side = "neutral" },
		{ id = "S01", t0 = 0.30, t1 = 2.60, rig = "keys", side = "neutral", space = "arena", clock = "real",
			pos = { { 0.3, { 3.4, 2.2, 28 } }, { 1.43, { 3.2, 2.1, 29.6 }, "linear" }, { 2.6, { 2.6, 1.8, 34.4 }, "in2" } },
			aim = { keys = {
				{ 0.3, { actor = "beast", part = "Torso", lag = 0.04, off = { 0, -6, 0 } } },
				{ 0.8, { actor = "beast", part = "Torso", lag = 0.04, off = { 0, -5, 0 } }, "linear" },
				{ 1.43, { actor = "beast", part = "Torso", lag = 0.02, off = { 0, 0.6, 0 } }, "smooth3" },
				{ 1.8, { actor = "beast", part = "Torso", off = { 0, 0.8, 0 } }, "linear" },
				{ 2.6, { actor = "beast", part = "Torso", off = { 0, 0.9, 0 } }, "smooth" } } },
			fov = { { 0.3, 50 }, { 1.43, 47, "linear" }, { 2.6, 44, "smooth" } }, roll = { { 0.3, 0 } },
			shake = { { 1.43, 0.32, 8, dir = { 0, -1, 0 } } },
			punch = { { 1.43, -0.03, 0.08 } } },
		{ id = "S02", t0 = 2.60, t1 = 4.40, rig = "keys", side = "plusX", space = "arena", clock = "real",
			pos = { { 2.6, { 8.89, 82.01, -70.9 } }, { 4.4, { 8.6, 80.9, -69.6 }, "linear" } },
			aim = { keys = {
				{ 2.6, { space = "arena", pos = { -6.67, 93.55, -75.87 } } },
				{ 3.4, { space = "arena", pos = { -6.67, 93.55, -75.87 } } },
				{ 3.75, { actor = "target", part = "Torso", lag = 0.06 }, "smooth" },
				{ 4.4, { actor = "target", part = "Torso", lag = 0.3 }, "linear" } } },
			fov = { { 2.6, 40 }, { 4.4, 38, "linear" } }, roll = { { 2.6, 0 } } },
		{ id = "S03", t0 = 4.40, t1 = 6.60, rig = "follow", side = "plusX", space = "arena", clock = "real",
			follow = { actor = "beast", part = "root", frame = "world", lag = 0.04,
				off = { { 4.4, { 4.6, 1.5, 3.6 } }, { 4.8, { 5.4, 1.3, 4.8 }, "linear" } },
				toPos = { t0 = 4.7, t1 = 5.95, space = "arena", pos = { 9, 3, 38 }, ease = "smooth" } },
			aim = { keys = {
				{ 4.4, { actor = "beast", part = "Torso", off = { -0.8, 0.9, -7 } } },
				{ 4.75, { actor = "beast", part = "Torso", off = { -0.8, 1.9, -8 } }, "linear" },
				{ 5.95, { space = "arena", pos = { 0, 13, -2.5 } }, "smooth" } } },
			fov = { { 4.4, 40 }, { 5.95, 68, "smooth" }, { 6.6, 70, "linear" } }, roll = { { 4.4, 0 } },
			shake = { { 6.2, 0.28, 9, dir = { 0, 1, 0 } } } },
		{ id = "S04", t0 = 6.60, t1 = 8.75, rig = "orbit", side = "plusX", space = "arena", clock = "real",
			orbit = { center = { space = "arena", pos = { 0, 30.6, -3 } }, ref = "world",
				keys = { { 6.6, 46, 30, -19 }, { 8.1, 86.71, 44.2, -25.62, "out" }, { 8.4, 86.71, 44.2, -25.62, "linear" }, { 8.75, 86.2, 38.6, -22.7, "in" } } },
			aim = { keys = {
				{ 6.6, { mix = { { actor = "beast", part = "Torso" }, { actor = "target", part = "Torso" } }, w = 0.42 } },
				{ 8.1, { space = "arena", pos = { 0.44, 29.26, -1.91 } }, "out" },
				{ 8.75, { space = "arena", pos = { 0.44, 29.26, -1.91 } }, "linear" } } },
			fov = { { 6.6, 56 }, { 8.1, 44.12, "out" }, { 8.4, 44.12, "linear" }, { 8.75, 41, "in" } }, roll = { { 6.6, 0 }, { 8.1, 6.98, "out" }, { 8.75, 6.98, "linear" } } },
		{ id = "S05", t0 = 8.75, t1 = 9.55, rig = "keys", side = "plusX", space = "arena", clock = "tau",
			pos = { { 6.8375, { 23.6, 26, 2.2 } }, { 7.0875, { 21.9, 26.2, 1.2 }, "out2" }, { 7.3375, { 21.5, 26.3, 0.9 }, "linear" }, { 7.5208, { 23.6, 25.8, -0.8 }, "out" } },
			aim = { keys = {
				{ 6.8375, { mix = { { actor = "beast", part = "Torso" }, { actor = "target", part = "Torso" } }, w = 0.5 } },
				{ 7.0875, { space = "arena", pos = { 0, 27.4, 0.4 } }, "out2" },
				{ 7.3375, { space = "arena", pos = { 0, 27.4, 0.4 } }, "linear" },
				{ 7.5208, { space = "arena", pos = { 0, 28.4, -2.4 } }, "smooth" } } },
			fov = { { 6.8375, 52 }, { 7.5208, 52 } }, roll = { { 6.8375, 0 } },
			dof = { { 6.8375, focus = "aim", radius = 8, far = 0.25, near = 0 } },
			shake = { { 9, 0.35, 10, dir = { 1, 0, 0 } }, { 9.3, 0.6, 8, dir = { 0.6, -0.8, 0 } } },
			punch = { { 7.0875, -0.05, 0.07 }, { 7.3375, -0.1, 0.083 } } },
		{ id = "S06", t0 = 9.55, t1 = 10.55, rig = "keys", side = "plusX", space = "arena", clock = "real",
			pos = { { 9.55, { 52, 50, 34 } }, { 10.55, { 49, 46.5, 31 }, "linear" } },
			aim = { keys = {
				{ 9.55, { space = "arena", pos = { 0, 12, -8 } } },
				{ 10.55, { space = "arena", pos = { 0, 9, -12 } }, "smooth" } } },
			fov = { { 9.55, 58 }, { 10.55, 56, "linear" } }, roll = { { 9.55, 0 } },
			shake = { { 10.2, 0.3, 7, dir = { 0, -1, 0 } } } },
		{ id = "S07", t0 = 10.55, t1 = 11.75, rig = "keys", side = "plusX", space = "arena", clock = "real",
			pos = { { 10.55, { 7, 1.4, -21 } }, { 11.75, { 6.5, 1.8, -20.1 }, "smooth3" } },
			aim = { keys = {
				{ 10.55, { space = "arena", pos = { 1, 3, -11.5 } } },
				{ 11.2, { space = "arena", pos = { 1, 3, -11.5 } } },
				{ 11.75, { actor = "beast", part = "Torso", off = { 0, -0.9, 0 } }, "smooth" } } },
			fov = { { 10.55, 54 }, { 11.2, 54 }, { 11.75, 58, "smooth" } }, roll = { { 10.55, 0 } },
			dof = { { 10.55, focus = { actor = "beast", part = "Torso" }, radius = 6, far = 0.15, near = 0.35 } },
			shake = { { 10.7, 0.4, 9, dir = { 0, -1, 0 } } },
			punch = { { 10.7, -0.04, 0.08 } } },
		{ id = "S08a", t0 = 11.75, t1 = 13.05, rig = "keys", side = "neutral", space = "arena", clock = "real",
			pos = { { 11.75, { 5, 1.85, -29.7 } }, { 13.05, { 4.8, 1.9, -29.3 }, "linear" } },
			aim = { keys = {
				{ 11.75, { actor = "beast", part = "Torso", off = { 0, -0.4, 0 } } },
				{ 13.05, { actor = "beast", part = "Torso", off = { 0, -0.8, 0 } }, "linear" } } },
			fov = { { 11.75, 60 }, { 13.05, 58, "linear" } }, roll = { { 11.75, 0 } },
			dof = { { 11.75, focus = { actor = "beast", part = "Torso" }, radius = 7, far = 0.12, near = 0 } },
			shake = { { 11.95, 0.08, 14, dir = { 0, -1, 0 } }, { 12.45, 0.08, 14, dir = { 0, -1, 0 } }, { 12.95, 0.1, 14, dir = { 0, -1, 0 } } } },
		{ id = "S08b", t0 = 13.05, t1 = 14.60, rig = "keys", side = "neutral", space = "arena", clock = "real",
			pos = { { 13.05, { -4.5, 2.3, -31 } }, { 14.6, { -4.3, 2.2, -30 }, "linear" } },
			aim = { keys = {
				{ 13.05, { actor = "beast", part = "Head", off = { 0, -1.6, 0 } } },
				{ 14.6, { actor = "beast", part = "Head", off = { 0, -1.4, 0 } }, "linear" } } },
			fov = { { 13.05, 54 }, { 14.6, 54 } }, roll = { { 13.05, 0 } },
			dof = { { 13.05, focus = { actor = "beast", part = "Head" }, radius = 5, far = 0.2, near = 0 } },
			shake = { { 13.3, 0.24, 5, dir = { 0, 0, 1 } }, { 13.62, 0.16, 6, dir = { 0, 0, 1 } } } },
		{ id = "S09", t0 = 14.60, t1 = 18.00, rig = "keys", side = "plusX", space = "arena", clock = "real",
			pos = { { 14.6, { 15, 2, -15 } }, { 18, { 18.6, 2.8, -13.4 }, "out2" } },
			aim = { keys = {
				{ 14.6, { actor = "beast", part = "Torso", off = { 0, 1, -1.5 } } },
				{ 18, { actor = "beast", part = "Torso", off = { 0, 1, -2.5 } }, "out2" } } },
			fov = { { 14.6, 60 }, { 18, 62, "out2" } }, roll = { { 14.6, 0 } },
			dof = { { 14.6, focus = { actor = "beast", part = "Torso" }, radius = 14, far = 0.1, near = 0.25 } } },
	},
}
```

Cut frames (QA-CAM-01): 0, 18, 156, 264, 396, 525, 573, 633, 705, 783, 876; the end is frame 1080.

## 8. Camera QA risk map

| Test | Shots most at risk | Measure and what to watch |
|---|---|---|
| QA-CAM-01 cuts | S04 → S05 (8.75, inside the ramp-out); S05 → S06 (9.55, τ trails t by 2.0292 s) | Shot = the one whose [t0, t1) holds real t. A τ-clock shot clamped to [t0, t1] instead of [Tau(t0), Tau(t1)] freezes on its first key: that is the signature of a missing C7 change. |
| QA-CAM-02 aim ≤ 6°/frame (S05 ≤ 9) | S01 2.12 (the landing tilt), S05 1.50, S04 1.17 | Path only, shake excluded. If C2's landing is faster than 60 studs/s, raise S01's 1.43 lag from 0.02 to 0.03. |
| QA-CAM-03 position ≤ 2.5 studs/frame | S04 0.88 (start of the arc), S03 0.45 | Arena space. The S04 value scales with the arc length; a re-solve that moves the splash lens by more than 8 studs needs a re-check. |
| QA-CAM-04 clearance | S07 (1.4 to the sand), S08a (1.85 to the sand), S08b (1.9 to a rock), S03 (2.1 to a rock), S04 (3.2 to the E-toppled capital), S03 (2.8 to Battle Beast) | 240 Hz swept sphere on stage clones of `Beast324Assets` (the mounds and rubble are single meshes: their hulls must not be box-collided for the probe). The fallback oracle is the C1 planning model. The crater, mace and PillarCrack are C4/C2 props; re-check after C4 fixes their sizes. |
| QA-CAM-05 framing | S03 (the foe enters at 5.60; witness from 5.70), S07 (head at 0.114 NDC on entry), S04 (BB torso at 0.119 at 6.60), S08a (TG at 4:3, 0.171) | C8's box at 16:9, 4:3, 21:9 and 19.5:9. Per-shot witness windows: S01 BB head/torso; S02 TG head/torso to 4.25 (it exits by design); S03 BB torso, TG from 5.70; S04 both torsos and BB head; S05 both torsos to 9.30, BB after; S06 both torsos; S07 BB from 10.67; S08a BB and TG; S08b BB; S09 BB and TG. |
| QA-CAM-06 direction | S03 (s = 0.22, the only tight shot) | The camera-relative test of section 2.1, with the foe's sign flipping at 9.00. |
| QA-CAM-07 roll | S04 (declared +6.98° 8.10–8.75, eased in from 6.60) | Every other shot ±0.5°; the shake has no roll term. |
| QA-CAM-08 settings | S05 (two punches), S01 and S07 (one each), S08b (roar rumble) | CameraShake off or ReducedMotion: path only, punches 0. ReducedFlashes: × 0.4. S04's roll and S09's move stay. |
| QA-CAM-10 splash | S04 frames 486–504 at 16:9 | Section 4.3's probe. Most likely failure: C2/C3 bodies moved without the re-solve. Second most likely: FX-SUN moved by C4. |
| QA-FPS-01 | S04 (the real-t arc over τ bodies) | 30/60/144 Hz and irregular dt give the same lens at the same t (sampling, not integration). |
| QA-VIS | S01 0.55, S02 2.90, S03 6.30, S04 8.25, S05 9.00 and 9.30, S06 10.20, S07 10.70, S08b 13.30, S09 17.50 | Stills from the shot cameras beside their receipts (section "Reference receipts"). S04's still is compared with the comic splash description, point by point (C6). |

## Hand-offs (⟂) in one place

| To | What C1 needs or assumes | Where |
|---|---|---|
| ⟂C2 | Vault crest ≥ y 34 at z 82–86 between the segment-36 piers; the landing on sand mound #5 (plants at the measured height); the standing mace at about A (1.6, 0, 54.5), about 5.5 high; sprint at z ≥ 47 at 4.40 (optional colonnade gift); launch giving torso (0, 25.6, 3.0) at τ 7.0875; recoil fall to L2; three steps to the Rim; S09 head turn toward the sun ≤ 35°; BB_RISE_PUNCH readable from +x (right arm drawn back on the lens side, left fist forward screen right) | 1.7, 1.9, S01, S03, S04, S09 |
| ⟂C3 | Apex torso (0, 90, −76) held 2.60–3.40, facing +z, head turning down toward +z; the dive profile; torso at K-05 (0, 30.0, −2.5); recoil along −z after K-05; the knock-down to X by 10.20; the lying pose's extents (S08a/S08b clearance); scale rules for S02 (× sF about the apex torso) and S05 (× (1 + 0.35(sF − 1)) above 1.3) | 1.9, S02, S05, S08a |
| ⟂C4 | FX-SUN along (−0.891, 0.454, −0.023), core radius ≤ 0.05 of picture height in S04; FX-LAUNCH rocks kept out of the S04 clear window; the PillarCrack at the free spot as FX-PILLAR (S03 setup, S06 crack); crater rim radius 5.8 (else S08a/S08b move out); FX-ROAR below his chin in S08b; S07 landing dust may cross the lens (DOF near 0.35 softens it) | 1.7, 4.3, S03, S06, S08 |
| ⟂C5 | Cut list for the mix: 0.30, 2.60, 4.40, 6.60, 8.75, 9.55, 10.55, 11.75, 13.05, 14.60; no subtitle window is needed by the camera; if VO is placed in S08b/S09, the framings already clear the subtitle band | 1.5, 2.4 |
| ⟂C7 | `clock = "real"` (keys on real t, bodies at τ(t), lag in τ); τ-clock shots clamped to [Tau(t0), Tau(t1)]; `space = "arena"` in `frameOf`; `follow.toPos`; punch on the shot clock; `side = "plusX"`; `scaleBy = "target"` (S02) or bake per scale; the orbit centre as an arena point | 1.1, 1.2, 7 |
| ⟂C8 | QA-CAM-06 camera-relative measurement and the 9.00 sign flip; the QA-CAM-10 probe of section 4.3 (16:9, frames 486–504); the per-shot witness windows of section 8; the planning model as the clearance fallback oracle | 2.1, 4.3, 8 |

## Conflicts and open questions for the lead

1. **S04's lens and "14° under the lens axis" (brief §6).** From the brief's lens near A (30, 1.5, 2) FX-SUN projects below Battle Beast, not between the torsos. QA-CAM-10's "between" forces the lens onto the line G − λs: at y 5 that is A (44.1, 5.0, −0.5), with the sun about 3° under the axis and an authored +6.98° roll (section 4.3). *Default:* section 3's S04; brief §6's descriptive text is updated in reconciliation.
2. **S04b (fists 0.5 apart at 8.40–8.75).** It is geometrically impossible with the locked rate map and these bodies: the torsos are 21 studs apart at 8.75 and meet at full speed after the cut. *Default:* no S04b. The push-in 8.40–8.75 carries the anticipation.
3. **Target scale in S02 and S05.** These are the only shots that frame the foe tightly. *Default:* S02's lens and aim scale with sF about the apex torso, and S05's offsets scale by (1 + 0.35(sF − 1)) above sF 1.3. C7 implements `scaleBy` or bakes per-scale keys at bind. Every other shot holds sF 0.8–2.0 unchanged; sF > 2.0 is reported (323's known limit).
4. **QA-CAM-06 after K-05.** Read literally, the brief's law ("the foe's travel right → left on every shot S02–S05") fails S05 after 9.00, where the foe is driven back the way he came. *Default:* the foe's sign flips at 9.00 (section 2.1). His recoil and knock-down read left → right, with Battle Beast's force.
5. **The planted mace in S09.** The brief wants the mace in the background of S03 and S09. In S09 the sun behind his shoulder and the mace (74 studs along +z) are 90° apart, so no lens shows both. *Default:* the sun wins in S09. The mace is in frame in S01 (the release), S03's opening, S07, S08a and S08b.
6. **Sand mound under L1.** `BB281_Mounds_01_Sand` (one mesh, 14 mounds) has a mound of up to 1.38 under L1. *Default:* C2 plants on the measured sand height (G1 raycast at L1 on the clone). The alternate is that C4/C7 remove that mesh from `Beast324Assets` (it is cosmetic). Camera unaffected.
7. **The colonnade "framing gift" in S03.** It needs Battle Beast at z ≥ 47 at 4.40 (he is at 42.9 in C1's nominal sprint). *Default:* ask C2 for a 0.2 s later sprint start or a gentler first stride (within the sprint's F ± 0.10 and the L1/L tolerances). The camera data is valid either way.
8. **S01's end lens** is 44° (brief: 50 → 42), so the head snap is a full figure with the standing mace beside him. *Default:* 44°.
9. **Launch velocity.** The framing uses v (0, 52.6, −14.6), which lands the torso where K-05 needs it; the brief's ≈ (0, 58, −18) puts the torso 4.7 high at the contact. *Default:* C2's solved value. S04 is then re-solved by section 4.3's rule.
10. **QA-CAM-10 aspect.** On 21:9 and 19.5:9 the torsos sit at u 0.35–0.36 and 0.64, outside the strict thirds, because the extra width is sky. *Default:* QA-CAM-10 is judged at 16:9 (and 4:3, which passes with more room); the wider aspects are reported.

## Reference receipts

| Id | Source | File / time | Review mode | Taken | Not taken | Limitation |
|---|---|---|---|---|---|---|
| R1-01 | The comic splash (owner's request, M1) | — | description (the lead's words) | worm's-eye toward the sun, Battle Beast lower left rising, the foe upper right diving fist first, the sun between them, debris hanging, pillars at the edges (S04) | blood, captions, lettering, halftone | no image; the composition is solved from the words |
| R1-02 | Invincible vs. Omni-Man, Prime Video upload (M2) | `01 Cutscenes/Cinematic Atlas/Character motion evidence/Frames/R7N_dKZyetI-flight-1.jpg` (270.00–275.50 s) | sampled frames, 0.5 s | 271.00: a small diver entering a warm cloud field from the upper right (S02/S03 entrance); 272.00: two fliers converging side-on in one frame (S04/S05 side composition); 274.00: a thin ring with a darker rim behind the shoulder (C4) | the graphic injury, the drawn blood | 0.5 s sampling; no continuous view |
| R1-03 | same | `…/R7N_dKZyetI-flight-2.jpg` (276.00–278.50 s) | sampled frames | 276.00: a large circular break in the cloud field after the hit, the environment carrying scale (S06 high wide) | injury imagery | as above |
| R1-04 | same | `…/R7N_dKZyetI-approach-1.jpg` (108.00–110.75 s) | sampled frames, 0.25 s | the wind-up split into face/fist inserts (considered and rejected for S05: one camera keeps both hits readable at the owner's pace) | the 110.50 black graphic streak frame (comic treatment ban) | quarter-second sampling |
| R1-05 | Invincible S4 Thragg teaser (M3) | `90 Research Archive/Campaigns/Intensive Research 2026-10-15/Evidence/ZmXJnIGPNh8-s4-overview-sheet.jpg` | sampled frames (16 stills) | 8.438: frontal flight against a plain field (S02's uncluttered sky); 10.312: a cape silhouette against a bright destroyed background (S02, the foe beside the sun); 17.812: a tiny figure hanging above a ruin of columns (S02/S03, authority by height over architecture) | the burning ground, the red pools, the branding | montage, not one continuous action |
| R1-06 | Owner reference, Wydkendrixk (M5) | `01 Cutscenes/References/cutscene-vfx/frames/wydkendrixk-owner-20261011/detail-sheet-3.jpg` (10.0–14.9 s) | sampled frames, 8 fps (upper panel) | 10.0–11.9: a low lens as a body lands into dust, then a grounded recovery (S07); 13.0–13.9: a worm's-eye looking up at a threat descending from the centre of the sky (S04's upward look) | the smoke that hides the actors; the overlays | sampled; audio not reviewed |
| R1-07 | same | `…/detail-sheet-4.jpg` (15.0–19.1 s) | sampled frames | 18.4–19.1: a wide aftermath with the sun in frame (S09) | the white blow-out at 18.5–18.9 (owner rule) | as above |
| R1-08 | SWTOR "Disorder" (M6) | `01 Cutscenes/Cinematic Atlas/Action cinematography studies/Frames/00330.875s.jpg` | sampled frame (one still) | an airborne attacker upper left and a defender lower right with the contact sparks between them, in a letterboxed frame: an aerial exchange read as one diagonal (S04/S05) | the saturated blade colours | one still |
| R1-09 | Overwatch "Dragons" (M6) | `01 Cutscenes/Cinematic Atlas/Showcase staging studies/Frames/oJ09xdxzIJQ/00312.000s.jpg` | sampled frame | a high oblique with columns at the frame edges as scale anchors while a huge effect fills the room (S06) | the energy creatures | one still |
| R1-10 | BB281 set previews | `Blender/BattleBeast281/out/previews/rn_high_overview.png`, `rn_gap_moons.png` | inspected stills | the arena's real layout (the colonnade with lintel, the collapsed gap, the mesas, the two moons over the +R z side) used to place every lens and to rule the moons out of the +x shots | — | offline renders of the 281 set |
| R1-11 | 323 precedent | `04 Characters and Pop Culture/SMASH Roster/Spider-Man Ultimate 323/chapters/C1 Camera direction.md`, `05 Build sheet.md`, `06 Build log.md`; `Pending323/spider323/src/SpiderChoreography323.lua`, `src/data/camera.lua` | document and code reading | the rig vocabulary, the τ-frozen hit camera (S10b), the full-speed orbit around a slowed hero (S06), the shake variant (R-41), the camera lessons (S03 `lead` step, S04 position step, failed raycast oracle) | the train space | the 323 cut is built in Edit, not Play-verified |

## Ledger adoptions

To be filled in reconciliation (04).
