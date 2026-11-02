---
title: "Spider-Man Ultimate 323 — C1 Camera direction"
tags: [spider-man, ultimate, cutscene, phase-b, chapter, camera, cinematography, update-323]
date: 2026-10-22
status: phase-b-chapter
implementation: false
---

# C1 Camera direction

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [03 Current cutscene teardown](../03%20Current%20cutscene%20teardown.md) · [C7 Technical implementation and data](C7%20Technical%20implementation%20and%20data.md) · [C8 QA and acceptance](C8%20QA%20and%20acceptance.md) · [Cinematography library](../../../../01%20Cutscenes/Development%20Studies/Cinematography/INDEX.md)

**Purpose.** This chapter gives every shot of "The Last Train" (the black cold open and 22 picture shots, S00–S16) exact camera data: rig, keys, aim, lens, roll, depth of field, shake and punch. Each shot is checked for clearance, screen direction, letterbox framing at four aspect ratios and backdrop, so a Studio integrator can transcribe section 7 without a creative decision. The numbers come from an offline planning model, with no Studio call: the brief's train profile (§4.4), C3's actor paths, the v319 heightmap (`Blender/Spider316/ult/v319/hmap.json`, 2-stud grid) and the part bounds in `Archive/SmashUniverse_AutoRecovery_20261022_2145.rbxl`. They are nominal: every value that depends on a Phase C measurement or a solver is marked, with its recomputation rule.

Where this chapter changes a brief camera value, the reason is a measured failure of that shot's own "Information" line, of a §10 test or of a brief rule (brief §11.4: chapter 1 owns where the camera is). Every change is listed in "Conflicts with the master brief".

## 1. Camera grammar for this cut

### 1.1 Spaces and rigs

| Rig | Position | Used by |
|---|---|---|
| `black` | Lens parked at the next shot's first key under the fade (C7 §2.7) | S00 |
| `keys` | Centripetal Catmull–Rom through position keys in `city` or `train` space; ease per segment (C7 §2.2 vocabulary) | S01, S02, S08a, S08b, S10b, S11a, S11b, S12a, S13–S16 |
| `follow` | Actor root sampled at τ − lag in the rig's space, plus a keyed offset in a named frame | S03, S04, S09, S10a, S12b |
| `orbit` | Centre + (sin az·r, h, cos az·r) in a reference frame; az, r, h keyed | S05, S06, S07 |

- **Spaces.** `city` is the set frame O; `train` is (0, ROOF_Y, zNose(τ)) with city axes (brief §4.1). Train shots are composed with the train frame, including the 17.60 lurch (C7 §3.9), so S11a rides the lurch with no extra field.
- **Follow frames.** C7 offers `yaw | velocity | train`. Two rigs need a fourth, **`world`** (offset in city axes, actor sampled in city space): S03 and S04, where Spider-Man's heading is east during the dive and a yaw or velocity frame would put the lens inside the west facade (section 3, S04). ⟂C7
- **Orbit convention (C7).** az is measured from the reference frame's +z toward its +x. With `ref = "world"`: az 0° is north (+z) and az 90° is east (+x). With `ref = "facing"`: the actor's frame, where +z is behind the actor (Roblox LookVector is −z), so az 0° is behind him and az 90° is his right side. Spider-Man faces south from 5.10 onward, so his right is east.

### 1.2 Lag, lead and aim

- **Lag is time-sampled, never a spring** (`01 Cutscenes/Development Studies/Cinematography/Sampling camera motion from time instead of frame count.md`). `lag = L` means the subject is sampled at τ − L **in the rig's space**. A train-space rig samples the train-space path at τ − L and places it with the train at τ. A city-space rig samples city positions. Sampling a train rider's *city* position 0.08 s late would put the aim 2.9 studs behind at cruise.
- **Lead** (S03 only) samples the actor's velocity over [τ, τ + 0.20]. The path is authored in advance, so a look-ahead is deterministic.
- **Aim targets** are named parts, witnesses or points, never the HumanoidRootPart (ledger L01-0084). Extensions used in section 7: `mix = {A, B}, w` (a point between two targets), `mid = {"spider", "target"}` (the fighters' midpoint, x = 0, at height `y`), `toward` (head plus 0.4 studs toward the fist, S06), `web = "A", at = "anchor"` (a solved web anchor), `lead` (S03). ⟂C7
- **`aimBlend` turns the look direction, not the target point** (slerp of directions, ramped in and out). A 30 % point blend toward an anchor 90 studs away swings the frame about 80 % of the way and drops Spider-Man out of the picture (measured for S04). ⟂C7
- **Pitch.** No shot exceeds 67.2° from horizontal (S02's end; S03 is capped at 66° by `pitchMax`), so C7's up-vector fallback at |dir·up| > 0.985 never triggers.

### 1.3 Cuts and clocks

- **The shot is chosen by real t; its path is evaluated at τ clamped into [t0, t1]** (C7 §3.9). Each frame is computed from exactly one shot, so nothing interpolates across a cut. That removes v319's defect, where `rows()` suppressed interpolation one frame late at half-frame cut times (4.55, 5.55, 6.75…) and the camera whipped up to 62 studs and 125° (teardown §2.2, §4).
- Every boundary in section 7 is on the 60 fps grid and equals brief §8.1.
- **Clock ownership.** Paths, aims, lens keys, DOF keys and FOV punches run on **τ**, so they freeze during the four hit-stops (10.40, 11.25, 12.95 for 2 frames; 17.00 for 3). Shake and S14a's drift run on **t**, so the punch-in holds while the camera still kicks during a stop. This is the owner's "boom boom bam" hit-stop (`99 Vault Administration/Rules/Owner preferences.md`, 2026-10-13; brief §1.2 rule 7).
- **Impulses cross cuts.** Trauma is a sum over impulse times on t, so the 17.50 slam's tail continues into S11a. The composer sums impulses from the current and the previous shot. ⟂C7

### 1.4 Shake, punch and drift

- **Shake** (C7 §3.9): `CinematicMath101.shake(t, seed, 0.2, 0.015, 6, trauma)`, trauma = Σ trauma·e^(−(t − tᵢ)·decay), capped at 1. Every decay in this chapter is ≥ 6 s⁻¹, so offsets fall below 0.1 % of full scale within 0.4 s, which is C8's QA-CAM-08 window. Impulses sit only on declared events (section 7). There is no continuous shake.
- **Roll in shake.** The reused function's roll term peaks at 0.43° at trauma 1 and 0.13° at the largest impulse (0.55). That is inside QA-CAM-07's ±0.5° band. Recommendation: a 323 variant with the roll term zeroed, following `01 Cutscenes/Cinematic Atlas/Cutscene direction/Camera shock that follows force instead of random noise.md` and ledger L01-0152. ⟂C7
- **Direction.** The same note (ledger L02-0067) asks for force-directed kicks: the heel lateral, the uppercut up, the hammer down, the kick toward screen-right. Section 7 records a `dir` per impulse for C7 to adopt; ignoring it is harmless. ⟂C7
- **FOV punch** (τ): fov × (1 + Σ amount·e^(−(τ − tᵢ)/decay)).
- **Settings.** `CameraShake = false` and `GuiService.ReducedMotionEnabled = true` remove the shake *and* the punches. `ReducedFlashes` scales both by 0.4. S14a's drift is part of the shot's path and stays, as C8 QA-ACC-03 rules. ⟂C7: C7 currently counts the drift as shake.

### 1.5 Framing coordinates, safe area and subtitles

Framing is given in **picture coordinates (u, v)**: u runs 0 → 1 left to right across the full width; v runs 0 → 1 top to bottom of the letterboxed picture (the middle 80 % of the screen). C8's NDC test converts as x = 2u − 1, y = 0.8 − 1.6v. QA-CAM-05's box (|x| ≤ 0.90, −0.70 ≤ y ≤ 0.70) is therefore **u ∈ [0.05, 0.95], v ∈ [0.0625, 0.9375]**. While a subtitle shows, the box tightens to **v ≤ 0.906**: C7 §5.4 keeps 319's label at screen y 0.835–0.885, which is picture v 0.92–0.98. Subtitles run 5.30–7.99, 9.15–11.19, 14.60–15.51, 18.45–20.33 and 26.05–28.40.

### 1.6 Clearance and aspect

- **Clearance law (brief §6, QA-CAM-04):** lens sphere 0.6 studs from city, train and beam; 0.5 from any actor part, accessories included (L01-0089). The planning model swept every shot at 240 Hz against train and beam boxes and actor capsules, and at 30 Hz against the heightmap.
- **Nothing queries the city at runtime.** The city MeshParts are `CanQuery = false` with box collision (C8 §2.1), so a Studio raycast sees nothing, or boxes. Every clearance and line of sight here was solved offline against `hmap.json`, the part bounds and the train, beam and actor volumes, and is baked into section 7. Follow rigs qualify because their subjects' paths are authored and fixed.
- **Confirmation** is C8's QA-CAM-04 on its own stage clones, with CanQuery and fidelity restored once the eight-ray oracle passes; if the oracle fails, the fallback is the same 2.5-D heightmap check used here. The heightmap cannot see under overhangs: it treats the |x| = 16 cornices (76–106 high) as full columns, so riding lenses report 1–2 studs. This chapter keeps every riding lens at x ≤ 13.4: the heightmap shows nothing inside x = 15 along those paths, so the margin is at least 1.6 studs whatever the cornices' true heights.
- **When clearance fails**, Phase C slides the lens offline along its view axis to the nearest clear point, keeping aim and FOV (ledger L06-0210), writes the new key into section 7 and logs before and after values in `build log.md`. No per-frame solver nudges the camera (`01 Cutscenes/Development Studies/Cinematography/Camera clearance as a swept volume problem.md`).
- **Aspect.** Roblox fixes the vertical FOV, so hFOV = 2·atan(tan(vFOV/2)·aspect). 4:3 loses width and 21:9 or a 19.5:9 phone in landscape gains it. Every key moment below was checked at 16:9, 16:10, 4:3, 21:9 and 19.5:9 (`01 Cutscenes/Development Studies/Cinematography/Action-safe framing across viewport shapes.md`). A 4:3 crop is fixed by re-staging deeper, never by widening (ledger L01-0076).

## 2. Screen direction

### 2.1 The law and its measurement

From S05 (5.35) to the end, no camera may look more than 30° east of the track axis: horizontal look-x ≤ +0.5 (QA-CAM-06). Side-on cameras sit east looking west, so −z travel reads left to right, Spider-Man is screen-left of the target (he is north of it from 5.10 to 17.00), and the finisher sends the target to screen-right. Along-track shots are the neutral bridges (`01 Cutscenes/Development Studies/Cinematography/Screen direction continuity through an attack exchange.md`). C7's validator tags each shot `side = "east" | "neutral"`. The tags are set in section 7.

### 2.2 Overhead maps (x east → right of each map, z north → top)

```text
ACT I (0-5.35)                     ACT II (5.35-17.55), train space      ACT III (17.55-28.5)
z+  train enters from N (fill)     roof z: 0 nose ... 68.8 rear          S11a on nose, looks N (neutral)
 |  S01 lens (2.5,66,300) looks N    rear  [====Rear====]                S11b over beam z-240..-352 looks S
 |   at train (head-on)              mid   [====Mid=====] SM z~36  <-S05 S12a in S crossing x 70 looks W
 |  P perch (-24.5,200,372)                 TG z~31   S06 orbit E     S12b rides east of him (x+10.5)
 |   S02 lens P+(4.5,13.4,-8.6)            S07/S08a/S09/S10 cams      S13/S14a in front of nose, look N
 |     looks N-down (beyond edge)           at x +8..+13.4, look W    S14b high east, behind, looks S
 |   S03 lens N-above him, looks S          S08b x+6 low, looks S     S14c/S15/S16 S of the end, look N
 |   S04 lens N-below him, looks S   nose  [====Nose====]             end of line z -400 (beam stub)
z-                                     travel -z = screen right       fill zone beyond z -400 (avoid)
```

- **Act I** precedes the law. S02 and S03 both put west on screen-right and north at screen-top (S03 through its 180° roll), so the cut between them keeps the map consistent.
- **Act II** is entirely east or along-track. S05's start sits over his **right** (east) shoulder, so Spider-Man is screen-left from the first frame.
- **Act III** alternates east side-on (S12a, S12b) with along-track views. The threat, the end of the line to the south, stays ahead of the train in every view: screen-right in side-on shots, behind the lens in S13, S14a and S14c, and below the lens's view in S16.

### 2.3 Cut audit

Every cut changes the viewer's question and carries a bridge (`01 Cutscenes/Cinematic Atlas/Cutscene direction/Cut when the action changes the viewers question.md`; `01 Cutscenes/Directed Production/Direction and Trailers/04 Causality and editorial bridges.md`; ledgers L02-0071, L03-0146). No cut falls on a contact (L01-0088). Each shot ends when its question is answered, so section 3 does not repeat this table.

| Cut (t) | The outgoing shot asks… | The incoming shot answers… | Bridge / anchor |
|---|---|---|---|
| 0.30 | something is coming (sting) | a train and an enemy in a canyon | sound → picture |
| 1.70 | who will stop it? | he is far above, watching it | eyeline (the enemy's scan → his head snap 1.85) |
| 2.60 | will he go? | he steps off; the world turns over | action (the coil releases) |
| 4.20 | how does he stop falling? | one web to the east tower | action: fall direction continues out of the roll (L02-0081) |
| 5.35 | where is the enemy? | 9.8 studs ahead, turning | he lands; the camera rises off his shoulder |
| 8.00 | the lunge launches | time slows around his head | action (the lunge) |
| 9.25 | did he dodge? | he did; he counters | the completed slip; same east side |
| 12.75 | it lands and gathers | it pounces and hammers | action (the take-off); same axis |
| 13.40 | he caught the edge | he dangles beside the rushing car | hand on the edge in both frames |
| 14.55 | the foot is raised | he is gone, hauled up the web | the stomp threat |
| 15.95 | he is behind it | it turns; he yanks | the target's turn |
| 16.80 | mid-tuck | the extension and contact | action continues left to right, mid-tuck |
| 17.55 | the enemy slams the cab | the cab sparks; the train surges | sound (slam → arcing); the target on the nose |
| 18.25 | where is it heading? | the beam ends ahead | gaze (his look forward at 17.95) |
| 19.10 | the track ends | he runs for the front | the beam → the crossing span |
| 19.90 | can he reach the front? | he zips over the enemy to the nose | the runner on the Mid car |
| 20.65 | he is braced | the stitch fan | his brace, from his front |
| 22.25 | eight strands | the cost (strain, the snap) | push-in on the same axis |
| 23.05 | it is costing him | the size of the load | widening to the whole train |
| 24.10 | still not enough | the stop at the edge | the beam end ahead of him in S14b |
| 25.25 | he did it | exhaustion and the cocoon | silence after the hush |
| 26.55 | he looks back at the cocoon | the web over Manhattan | gaze (26.10–26.50 look → the reveal) |

## 3. Shots S00–S16

Each shot lists its verb (ledger L03-0161), keys, lens, depth of field, impulses, framing at its key moments (C8 §3.2 frames and witnesses), clearance, aspect and alternate. "SM" is Spider-Man and "TG" the target. City coordinates are set space; train coordinates are train space. Measured values carry these tags:

- ⟂G1: ROOF_Y = 57.4 and ROOF_HW = 3.5 are nominal until gate G1 measures them.
- ⟂C2: the stand point. The preferred stand point is the soles on the nose front, Y_SP (his chest, train y) = −2.9. The fallback is the roof's front edge, Y_SP = +3.5.
- ⟂C3: contact witnesses and the target's path. Every shot from S05 to S11a is framed on C3 §4.1's root segments and C3's required Spider-Man roots at the contacts.
- ⟂C4: web anchors.
- ⟂P: the perch P = (−24.5, 200, 372), measured offline from `hmap.json` (capstone 200.0, matching C8's oracle cell (−30, 370)) and confirmed on C8's stage clones.

### S00 — Cold open (0.00–0.30) · hold · neutral

Black with the letterbox in place; the sting at 0.05. `rig = "black"` parks the lens on S01's first key, so a late fade-up (readiness, up to 1.00 s, C7 §5.6) reveals S01 already moving and never a stale camera.

### S01 — The Line (0.30–1.70) · accompany · neutral · M1

**Information:** an elevated train in a canyon, at speed, with an enemy on top. Brief values kept.

| t | Position (city) | Aim | Lens | Roll | Ease |
|---|---|---|---|---|---|
| 0.30 | (2.5, 66.0, 300.0) | TG Torso, lag 0.08 (city) | 12° | 0 | — |
| 1.70 | (2.5, 65.6, 303.5) | same | 14° | 0 | linear (pos), smooth (lens) |

- **DOF:** off. Long-lens depth is the point.
- **Impulses:** none.
- **Framing at 1.00 (frame 60):**
  - TG head (0.50, 0.47), feet (0.50, 0.61); the nose (0.51, 0.66); the rear car's roof (0.50, 0.56).
  - TG is 176 studs away and 16 % of picture height. It holds at 16:10, 4:3, 21:9 and 19.5:9 because everything sits on the centre line.
- **Clearance:** 17.6 studs to the train and beam, the nearest geometry. The avenue is open.
- **Backdrop:** 87 % fill. The train is at z 426–545, inside the low-detail zone (z > 400), so the canyon behind it is fill from any camera; the long lens and the Atmosphere haze (Density .30, Haze 1.4) make it read as skyline.
- **Alternate:** the brief's side-on pass-by at z ≈ 380 is impossible (the nose reaches z 380 at ≈ 3.0 s). The alternate is the same rig at 9° → 10.5°, which enlarges the train and TG by a third and crops most of the canyon. **Trigger:** the G1 still at frame 60 shows flat or untextured walls behind the train.

### S02 — The Perch (1.70–2.60) · reveal · neutral · M7

**Information:** Spider-Man, very high, has seen the train.

- **Why the brief's camera fails.** It sits behind-right of him, 1.1 studs above the capstone and about 6 studs in from the edge. The train passes 144 studs below, 68–77° under its horizon, and at that angle every ray hits the roof long before the edge.
- **The redesign.** The lens moves out beyond the east face, 13–14 studs above the capstone and 8 studs south, looking north and down past his shoulder. He sits upper right, and the train with the enemy on the Mid roof slides toward him far below. A grid search over offsets, aim weights and lenses found this family, requiring him, the train and a clear sightline at all four check times.
- **Composition.** He is on the right third: looking north from the west tower puts west on screen-right, the convention S03 keeps.

| t | Position (city, from P) | Aim | Lens | Roll | Ease |
|---|---|---|---|---|---|
| 1.70 | P + (4.5, 13.4, −8.6) | `mix`(SM Head, train (0, 0, 11)), w 0.15 | 54° | 0 | — |
| 2.20 | — | same | 54° | 0 | hold |
| 2.60 | P + (4.1, 13.9, −8.0) | `mix`(SM Torso, train (0, 0, 11)), w 0.12 | 54° | 0 | smooth |

- **DOF:** focus SM Head, radius 12, far 0.06, effectively deep. The train is the information and must stay sharp.
- **Impulses:** none.
- **Framing:**
  - At 1.85 (frame 111): SM head (0.67, 0.24), soles (0.63, 0.46); the nose roof (0.42, 0.69); TG head (0.42, 0.50).
  - At 2.25 (frame 135): SM head (0.67, 0.18). At 2.60: (0.64, 0.13). The rise into `LAUNCH_COIL` lifts him; the aim's blend to his torso keeps the head inside.
  - Pitch runs −60° → −67°. His crouched figure is about 29 % of picture height at 14 studs.
  - 4:3 puts his head at u 0.73; 21:9 at 0.63.
- **Clearance:** 57 studs above the setback; 11.9 from him. The line of sight to the train was ray-checked clear against the heightmap at 1.70, 1.85, 2.20 and 2.60.
- **Backdrop:** 64 % hero blocks, 29 % fill (the far canyon around the train, which is still north of z 400), 6 % street.
- **Alternate:** if the clone measurement moves P, keep the offsets relative to P. If the setback hides the train at any of the four check times, raise the lens 2 studs.

### S03 — Leap of Faith (2.60–4.20) · fall · neutral · M3

**Information:** he commits; the height; the train under him. The frame is upside down from the first frame and rights itself at 3.85–4.20.

**Why the brief's start fails.** P + (−4, +6, +5) sits over the tower roof. Following him down at 85 % of his vertical speed, it drops through the capstone (y 200) at about 3.27, still over the roof at x ≈ −23.5. The redesign follows him from north-east of him and above (`frame = "world"`, lag 0), so the lens clears the tower face before it descends. The separation grows from 6.5 to 13.7 studs, matching the brief's 6 → 14.

| t | Offset from SM root (city axes) | Aim | Lens | Roll | Ease |
|---|---|---|---|---|---|
| 2.60 | (1.8, 4.0, 4.8) | SM Torso + 2 studs along velocity sampled over [τ, τ + 0.20], `pitchMax` 66° | 58° | 180° | — |
| 3.00 | (2.0, 4.6, 4.6) | same | — | 180° | smooth |
| 3.60 | (2.0, 7.6, 5.0) | same | — | 180° | smooth |
| 3.85 | — | same | — | 180° | hold |
| 4.20 | (2.0, 12.0, 6.2) | same | 64° | 0° | smooth |

- **DOF:** off.
- **Impulses:** none. The wind and the whoosh are sound.
- **Framing** (inverted until 3.85):
  - At 3.45 (frame 207, the swan held 3.30–3.60): SM head (0.53, 0.71), chest (0.52, 0.62). He is 7.9 studs from the lens and 67 % of picture height, a poster pose, centre-low in the inverted frame. The street, beam and walls form the "ceiling" above him.
  - The nose enters the inverted frame's top edge at 3.75 and slides toward him. At 4.00 (frame 240, roll 114°) his torso is at (0.54, 0.51); the nose at (0.37, 0.54).
  - At 4.15, upright: SM head (0.49, 0.40); the nose (0.57, 0.68); TG head (0.54, 0.93).
  - Pitch runs −29° → −64°.
  - All aspects pass: his figure stays near the centre.
- **"The sky at the bottom":** not achievable with the train in frame. At pitch ≤ 70° and a 58–64° lens, the inverted bottom edge shows the far canyon in haze. The train, the Information line, wins.
- **Clearance:** 4.0 studs at 3.30, the closest pass by the setback and west facade line; 4.5 from him.
- **Backdrop:** 92–94 % hero, 6–8 % street, no fill.
- **Alternate:** if the solved launch (brief §4.6) moves his 3.30 position more than 2 studs, keep the offsets. They are relative to his root.

The roll is section 4.1's signature move.

### S04 — The Swing (4.20–5.35) · pursue · neutral · M6

**Information:** he arrives on the moving train, in control. The anchor (C4's W-A, city (25.0, 185, 312)) and then the landing roof are in frame before each turn (`01 Cutscenes/Cinematic Atlas/Cutscene direction/Web-swing staging starts with an anchor the viewer can infer.md`; ledger L02-0077).

**Why the brief's rig fails.** At 4.20–4.30 he falls at 87–93 studs/s with an eastward heading. A velocity frame puts the brief's (0, −3, 9) offset 9 studs *west* of him, inside the west facade (measured clearance 0.0). The 0.10 s lag also lifts the lens above him, so the anchor can never share the frame. C1 uses a world-axes follow, keyed from below-behind to behind, with lag 0.06 s and directional aim blends.

| t | Offset from SM root, city axes (lag 0.06) | Aim | Lens | Ease |
|---|---|---|---|---|
| 4.20 | (−1.0, −9.0, 9.0) | SM Torso | speed map | — |
| 4.45 | (−0.5, −7.5, 9.5) | `aimBlend` 30 % toward anchor W-A (in 4.20–4.45, out 4.45–4.70) | speed map | smooth |
| 4.70 | (0.0, −3.0, 9.0) | `aimBlend` 30 % toward train (0, 0, 30), the landing roof (in 4.65–4.90, out 5.05–5.30) | speed map | smooth |
| 4.95 | (0.4, −1.0, 8.5) | same | speed map | smooth |
| 4.95–5.20 | blend into train (0.4, 3.8, 44.0) = landing point (−0.4, 1.4, 37.0) + (0.8, 2.4, 7.0) | — | — | smooth |
| 5.30 | held in train space | SM Torso | 60° | smooth (lens from 5.05) |

- **Lens:** `speedFov` maps 40–90 studs/s to 62–74° until 5.05. The speed comes from the composer's analytic velocity, never per-frame displacement (ledger L06-0045).
- **DOF:** off.
- **Impulses:** shake {5.10, trauma 0.25, decay 9, dir down}.
- **Framing:**
  - At 4.25 (frame 255): SM torso near (0.50, 0.50); anchor A (0.62, 0.30).
  - At 4.30: anchor A (0.61, 0.24). Pitch is +22.6°, and 10 % sky opens above the east tower.
  - At 4.40 (frame 264): anchor A at NDC (0.18, 0.52).
  - At 4.85: SM head (0.49, 0.36); TG head (0.52, 0.49); the Mid roof (0.52, 0.77).
  - At 5.10 (frame 306): his torso centred (0.49, 0.48).
  - All four aspects pass.
- **Clearance:** 5.0 studs to the city; 2.2 to the roof as the lens lands with him.
- **Solver dependency:** max aim step 4.3°/frame. Max position step 2.59 studs/frame on the nominal path, over QA-CAM-03's 2.5: the lens follows him, so it fails whenever his solved speed exceeds 150 studs/s. See open question 1.
- **Alternate:** if the solved anchor A sits outside the frame at 4.30 at 4:3, raise the 4.45 blend weight to 0.40.

### S05 — "Rooftop fight? Real original." (5.35–8.00) · reveal (mawarikomi) · east · M1

**Information:** the opponent, the distance, the threat. One continuous arc from above Spider-Man's **right** shoulder to side-on east, around the fighters' midpoint z_mid (lag 0.15).

| t | Orbit (ref world; centre `mid`, y 0): az / r / h | Aim | Lens | Ease |
|---|---|---|---|---|
| 5.35 | 6.0° / 8.55 / 4.4 (= train (0.9, 4.4, 39.4)) | `mix`(TG Torso, SM Torso), w 0.32 | 40° | — |
| 6.90 | — | `mix`, w 0.48 | — | smooth |
| 7.40 | 90° / 13.0 / 2.4 | `mid`, y 2.4 | — | smooth |
| 8.00 | 90° / 13.0 / 2.4 | same | 36° | hold (lens smooth 5.35–8.00) |

- **DOF:** off.
- **Impulses:** none.
- **Framing:**
  - At 6.60 (frame 396, subtitle): SM head (0.25, 0.31); TG torso (0.67, 0.51).
  - At 7.75 (frame 465, subtitle): SM head (0.34, 0.20), feet (0.34, 0.84); TG head (0.67, 0.20), feet (0.67, 0.86), at C3's stance root z 30.75. The bodies are 70 % of picture height at 13.8 studs, inside the subtitle limit.
  - At 4:3, frame 465 puts him at u 0.28 and TG at 0.72.
- **Clearance:** 3.5 to him at the start (over the shoulder); 3.7 to the roof; city 2.0 (grid-limited near the x = 16 cornices).
- **Eclipse:** none. Their torsos stay at least 0.35 NDC apart across the arc, so TG's turn is never hidden (ledger L02-0006 asks that any eclipse fall inside the turn).
- **Alternate:** if 4:3 crops his head mid-arc, start the aim weight at 0.40.

### S06 — Spider-Sense (8.00–9.25) · reveal in slowed time · east · M4

**Information:** he sees everything; he is faster. The orbit runs at full speed while the world runs at 10 %. Section 4.2 has the design. C1 reverses the brief's sweep direction so the fist is in frame from the first frame (C8 frame 481) and crosses between his face and the lens at 9.10.

| t | Orbit (ref facing; centre SM Head): az / r / h | Aim | Lens | Ease |
|---|---|---|---|---|
| 8.00 | 30° / 3.2 / 0.3 (behind his east shoulder) | SM Head + 0.4 toward TG `fist_R` | 38° | — |
| 9.00 | 95° / 3.6 / 0.8 (east profile, slightly front) | same | — | smooth |
| 9.25 | 100° / 4.0 / 0.6 | same | 34° | smooth (lens over the shot) |

- **DOF** (focus distance is the live lens-to-target distance; ledger L06-0053):
  - 8.00–8.90: SM Head, radius 1.5, far 0.25.
  - 9.05: TG `fist_R`, radius 2.0, smooth.
  - 9.25: SM Head, radius 6, far 0.05, smooth.
- **Impulses:** none. The real-time snap at 9.05 is sound and grade.
- **Framing:**
  - At 8.02 (frame 481): SM head at NDC (−0.08, −0.04); the cocked fist (0.33, 0.15), soft, 5° from the target's head (C3 keeps it behind the head until 9.05).
  - At 9.10 (frame 546): SM head NDC (−0.19, 0.07); the fist (0.25, −0.09), level with his face at the same 3.8 studs from the lens and sweeping toward it on C3's path (3.2 studs by 9.13).
  - Close-up: his head at 3.8 studs fills the frame.
  - All four aspects pass; at 4:3 the 9.10 fist is at NDC x 0.33.
- **Clearance:** 2.2 studs to any actor part; C3's fist comes no closer than 3.2 to the lens. **Rule:** ≥ 0.5 studs to TG's arm along C3's real punch path (with NearPlaneZ able to reach −0.5, the margin must be real; ledger L05-0041). If violated, add +0.6 to r on every key.

### S07 — The Exchange (9.25–12.75) · observe · east · M1, M6; Rivals combat 14.8–16.9 s

**Information:** he out-fights the enemy and puts it in the air. One side-on relation holds for 3.5 s while six events land (ledger L02-0061). Lens and distance are set for **full bodies**: the brief's 11.5 studs at 30° cuts the shins, and planted feet are an owner rule. The launch then widens and lifts. C3 lands the target from its back-flip at 12.25 (two arcs, C3 §5.3), so the aim comes back down for the landing and the gather (12.00–12.30).

| t | Orbit (ref world; centre `mid` lag 0.15, y 0): az / r / h | Aim | Lens | Ease |
|---|---|---|---|---|
| 9.25 | 90° / 13.0 / 2.5 | `mid`, y 2.3 | 32° | — |
| 10.95 | 90° / 13.0 / 2.5 | same | 32° | hold |
| 11.80 | 90° / 13.4 / 4.5 | `mid`, y 4.75, dz −0.6 | 56° | smooth |
| 12.00 | held | same | 56° | hold |
| 12.30 | held | `mid`, y 2.6 | 56° | smooth |
| 12.75 | held | held | 56° | hold |

- **DOF:** off.
- **Impulses (shake, t):**
  - {9.40, 0.10, 14, dir +x screen-right}; {9.70, 0.10, 14}
  - {10.40, 0.30, 9, lateral}; {11.25, 0.35, 9, up}
- **Punch (τ):** {10.40, −0.04, 0.06}; {11.25, −0.05, 0.07}.
- **Framing:**
  - At 10.40 (frame 624, subtitle): SM head (0.39, 0.15), feet (0.39, 0.88); TG head (0.64, 0.13), feet (0.64, 0.89), on C3's guard roots. The bodies are 79 % of picture height. At 4:3 they sit at u 0.35 and 0.69.
  - Contact torsos at 9.40, 9.70, 10.40 and 11.25 sit between NDC y 0.06 and 0.32, never in the subtitle band.
  - At 11.75 (frame 705): TG head (0.56, 0.15) at the top of its back-flip; SM crouched, head (0.41, 0.57). His feet stay inside the picture (NDC −0.74 to −0.76 over 11.25–11.95) but below the action-safe line.
  - From 12.25 both stand in full figure again (feet NDC −0.42 to −0.50) for the landing and the gather into the pounce.
  - The launch fires against the north crossing gap (the fighters pass city z 158 → 142 at about 10.95–11.45).
- **Clearance:** 9.3 to the train; the lens peaks at x 13.4 (section 1.6).
- **Heel smear:** S07's lens sits nearly in the heel's plane, so the smear may read as a line (ledger L04-0093). C4 gives the heel Trail vertically separated attachments. C1 keeps the level lens for the guard read.
- **Alternate:** for a target at scale s > 1, raise the S07–S10b aim heights by 1.5·(s − 1) (C3 §6.4); at s = 1.6 also widen the launch lens to 60°.

### S08a — The Hammer (12.75–13.40) · observe → follow down · east · M1

**Information:** the enemy hits back hard; he goes over the side. C3 makes the hammer a pounce: the target springs at 12.75 and hammers from the top of the leap at 12.95 (C3 §4.1, R8–R9). The aim rises with the pounce, then follows him over the edge to the 13.30 catch, which the brief's level aim loses.

| t | Position (train) | Aim (train) | Lens | Ease |
|---|---|---|---|---|
| 12.75 | (13.0, 3.8, 33.0) | (0.2, 4.2, 32.6) | 48° | — |
| 12.95 | — | (0.2, 4.0, 33.4) | — | smooth |
| 13.30 | (12.6, 2.4, 33.6) | (3.5, −0.6, 34.4) = edge ⟂G1 | — | smooth |
| 13.40 | held | (3.8, −1.0, 34.6) | 48° | smooth |

- **DOF:** off.
- **Impulses:** shake {12.95, 0.35, 9, dir down-east}; punch {12.95, −0.05, 0.07}.
- **Framing:**
  - At 12.95 (frame 777): TG head (0.55, 0.35) at the top of its pounce, above SM head (0.45, 0.47); the higher body owns the blow (C3 §5.4).
  - At 13.30 (frame 798): his hand on the edge (0.50, 0.40), SM head (0.42, 0.55), TG's feet back on the roof (0.55, 0.36).
  - All aspects pass.
- **Clearance:** 8.9 to the train; he is thrown toward the lens and stays 7.5 away.
- **Alternate:** if C3 moves the edge catch off 13.30, move the 13.30 aim key to the catch frame (within 13.20–13.40).

### S08b — Dragged (13.40–14.55) · endure · east · M1; SM2 564–566 s

**Information:** he is in real danger; the train's speed is the threat. Low on the car's east side, looking forward along it, with an 80° lens and a constant 4° roll (one of the two rolled shots).

| t | Position (train) | Aim | Lens | Roll | Ease |
|---|---|---|---|---|---|
| 13.40 | (6.2, −4.4, 41.9) | train (3.8, −2.2, 35.0) | 80° | 4° | — |
| 13.95 | — | same | — | — | hold |
| 14.25 | — | `mix`(that point, TG Head), w 0.15 | — | — | smooth |
| 14.55 | (6.0, −4.2, 41.2) | held | 80° | 4° | linear (pos) |

- **DOF:** off.
- **Impulses:** none. The streaming facades carry the speed (Wydkendrixk reference, 7.5–8.5 s).
- **Framing at 14.20:** his hand (0.50, 0.42) at C3's catch (train z 34.4) and head (0.54, 0.43); TG head (0.48, 0.18), feet (0.46, 0.45). Sky is 5 %.
- **Aspect:** every witness stays within NDC |x| ≤ 0.12 at every aspect. At 21:9 the hFOV reaches 126°, which stretches the facades at the edges and suits the speed read.
- **The enemy's entrance:** the roof edge hides TG's head until about 13.68, when C3's target steps east (x 0.3 → 2.0 over 13.60–14.05) and its head rises into the top of the frame (NDC y 0.62–0.65). That gives the brief's silhouette at the top of frame by 14.0 through occlusion, not timing. C8 frame 834 (13.90) catches it at y 0.65.
- **Clearance:** 2.0 to the car side, the cut's tightest train margin; ≥ 4.7 to his trailing legs (C3 hangs him outside the car side, root x ≈ 4.7). G1 adds a still from this lens position (ledger L01-0043).
- **Alternate:** if the G1 still from this lens shows less than 0.6 studs to any car-side detail, move the lens out to x 6.8 and keep the aim.

### S09 — The Vault (14.55–15.95) · follow · east · M6, M1

**Information:** he turns the train's speed into a weapon and gets behind the enemy. C8 requires web V's anchor in frame at 14.70 and 14.75 (ledger L03-0136). The lens therefore starts low (below the roof) and wide, blends 45 % toward anchor V while the line loads, then rises with his arc.

| t | Offset from SM root (train; lag 0.12) | Aim | Lens | Ease |
|---|---|---|---|---|
| 14.55 | (8.0, −3.5, 8.0) | `mix`(SM Torso, TG Head), w 0.25 + `aimBlend` 45 % toward W-V anchor (in 14.55–14.73, out 14.80–15.10) | 78° | — |
| 14.95 | (8.5, 1.0, 7.5) | same | — | smooth |
| 15.20 | — | — | 55° | smooth (lens 14.80–15.20) |
| 15.25 | (8.5, 6.0, 7.2) | — | — | smooth |
| 15.60 | (8.5, 4.0, 7.0) | — | — | smooth |
| 15.95 | (8.0, 3.2, 6.6) | — | 55° | smooth |

- **DOF:** off.
- **Impulses:** {14.75, 0.12, 12} (the stomp's clang); {15.60, 0.15, 10, down} (the landing).
- **Framing:**
  - At 14.70 (frame 882, subtitle): SM torso NDC (0.43, −0.44); anchor V (−0.55, 0.40), using C4's baked anchor at city (−17.9, 86, 59.1).
  - At 15.20: SM head (0.46, 0.41), feet (0.46, 0.81); TG head (0.60, 0.47). TG stays in frame throughout.
  - The landing at 15.60 sits centre-left.
  - At 4:3 the 14.75 anchor reaches NDC x −0.73 and his torso 0.60; both pass.
- **Clearance:** 6.2 to the train; the lens peaks at x 13.1 (section 1.6).
- **Aim step:** max 5.2°/frame, at the anchor blend's ramp. The ramp must not be shortened below 0.18 s.
- **Alternate:** if C4's solved anchor V falls outside the 4:3 frame at 14.70, raise the anchor blend to 0.55.

### S10a — The Yank (15.95–16.80) · connect · east · M6

**Information:** he pulls the enemy into the finishing blow. The brief values are kept, written as a follow of the target so the lens holds 4 → 3 studs in front of it.

| t | Offset from TG root (train axes, lag 0) | Aim | Lens | Ease |
|---|---|---|---|---|
| 15.95 | (8.5, −0.8, −4.0) | midpoint of SM Torso and TG Torso | 48° | — |
| 16.80 | (8.8, −0.6, −3.0) | same | 48° | smooth |

- **DOF:** off.
- **Impulses:** {16.20, 0.15, 10, toward screen-left} (the yank).
- **Framing:**
  - At 16.20 (frame 972): SM head (0.39, 0.45), feet (0.39, 0.89); TG head (0.68, 0.27) in the foreground.
  - At 16.60 (frame 996): torsos at NDC (−0.21, −0.01) and (0.31, 0.02).
  - At 4:3, TG's head is at u 0.74.
- **Clearance:** 4.9 to the roof; 7.8 to the actors.
- **Alternate:** if C3's yank moves TG's head beyond u 0.85 at 4:3, set both x offsets to 9.5 (the lens farther out, same aim).

### S10b — The Finisher (16.80–17.55) · punctuate · east · M6; SM2 567–571.75 s

**Information:** the decisive blow lands exactly when the server applies the damage. Section 4.3 has the design. K is the midpoint of TG's chest witnesses at τ 17.00 ⟂C3, nominal train (0.40, 3.15, 36.55) from C3 §5.7.

| τ | Position = K + offset (train) | Aim | Lens | Ease |
|---|---|---|---|---|
| 16.80 | K + (5.5, −0.6, −4.0) | K | 44° | — |
| 17.00 | K + (3.4, −0.4, −2.4) | K | — | in (u³) |
| 17.15 | recoiling | TG Torso + (0, 0.5, 0), lag 0.08 (train) | — | smooth (aim 17.00–17.15) |
| 17.55 | K + (7.5, 2.0, −6.5) | same | 44° | out (pos 17.00–17.55) |

- **The hold is the hit-stop only.** τ freezes for frames 1020–1022, so lens and aim hold there. From real 17.05 (τ 17.00) the lens recoils with the blow on an `out` ease and the aim hands over to the flying target in 0.15 s. The brief's 4-stud pull-back from τ 17.05 leaves C3's flight (from z 36.0 at 34 studs/s) outside the 4:3 frame at 17.10 (NDC x 1.27).
- **Punch (τ):** {17.00, −0.12, 0.083}. It freezes at full depth through the 3-frame hold and is 95 % gone by 17.25.
- **Impulses (t):** {17.00, 0.55, 8, dir screen-right along the launch}; {17.50, 0.25, 9, down} (the slam).
- **DOF:** focus K, radius 2.0, far 0.15 until 17.05; then the aim target, radius 6, far 0.05.
- **Framing:**
  - At 17.00 (frames 1019–1022): K (0.50, 0.50); TG torso NDC (0.16, 0.17); TG head at the top edge (v 0.01). His soles are on K and his head is out of frame at 4.2 studs. The subject is the contact.
  - At 17.10 (frame 1026): TG torso NDC (0.59, 0.18). At 17.40: TG head (0.66, 0.40). At 17.50 (frame 1050): TG torso NDC (0.19, −0.07) as it slams the nose roof.
  - TG leaves to screen-right (QA-CAM-06: torso x 0.16 at 17.05 and 0.24 at 17.45, near 0.6 at 17.10 before the lens catches up). The flight comes partly toward the lens, so its projected path was checked for left-to-right travel (ledger L01-0054).
  - At 4:3 the flying target reaches NDC x 0.79 at 17.10, the cut's tightest horizontal margin. It passes; do not narrow this lens.
- **Aim step:** max 5.3°/frame, inside the declared 9°.
- **Clearance:** 2.9 to TG's flight; 2.5 to the roof.
- **Alternate:** if the flare or TG's torso covers more than half the frame-1020 still, stop the push at K + (4.2, −0.5, −3.0), 5.2 studs from K.

### S11a — Runaway (17.55–18.25) · consequence · neutral · M2

**Information:** the impact broke something; the train is out of control. The lens rides the nose and the lurch, looking back along the train. It is raised 1.2 studs from the brief because at y 1.2 the lying target and the rising Spider-Man overlapped at screen centre.

| t | Position (train) | Aim (train) | Lens | Ease |
|---|---|---|---|---|
| 17.55–18.25 | (−2.0, 2.4, 6.5) | (0, 2.0, 30.0) | 58° | — |

- **DOF:** off.
- **Impulses:** {17.60, 0.30, 6, down}, plus the car's rigid pitch.
- **Framing at 17.95:** TG chest (0.44, 0.64) in the foreground, lying; SM head (0.51, 0.40), feet (0.51, 0.58) on the Mid car behind. The two bodies are separated vertically and stay within NDC |x| ≤ 0.14 at every aspect.
- **Screen direction:** look-x +0.08, along-track.
- **Clearance:** 2.15 to the nose roof crown.
- **Alternate:** if C3's lying pose overlaps his feet at 17.95, raise the lens to y 3.0.

### S11b — End of the Line (18.25–19.10) · reveal · neutral · M2

**Information:** the track ends; the train will go over. Pitch is −8° as the brief states.

| t | Position (city) | Aim | Lens | Ease |
|---|---|---|---|---|
| 18.25 | (0, 58, −240) | direction yaw 180°, pitch −8° | 54° | — |
| 19.10 | (0, 55, −352) | same | 48° | linear (pos), smooth (lens) |

- **Why linear:** 112 studs in 0.85 s is 2.20 studs/frame. Any ease-out starts at about 4.4 studs/frame and fails QA-CAM-03, as C8 conflict 1 and ledger L02-0151 found. The shot cuts on motion into the static S12a, so no end ease is needed.
- **DOF:** off.
- **Impulses:** none.
- **Framing at 18.90 (frame 1134, subtitle):** the beam end is dead centre (0.50, 0.45–0.49). The stub, the last pylon and the void beneath it sit in the lower half.
- **Clearance:** 7.0 to the beam.
- **Backdrop:** 32 % fill. FarEndS and the far canyon sit in haze beyond the end, which the brief accepts for this reveal.
- **Alternate:** if the G1 still shows the beam end more than 0.05 off centre, aim at the point (0, 48, −400) instead of the fixed direction.

### S12a — The Crossing (19.10–19.90) · establish · east

**Information:** scale and speed; he is going for the front. The lens sits in the south cross street at x 70, which the heightmap confirms is open from x 18 to 120 for z −178 to −194. The train crosses the street mouth left to right.

| t | Position (city) | Aim | Lens | Ease |
|---|---|---|---|---|
| 19.10 | (70, 40, −186) | (0, 55, −190) | 60° | — |
| 19.90 | (70, 40, −186) | (0, 55, −199) | 60° | smooth |

- **DOF:** off.
- **Impulses:** none.
- **Framing:**
  - The mouth shows city z −174 to −198 at x 0.
  - The nose crosses it 19.10–19.45: at 19.20 (0.47, 0.46); at 19.50 (frame 1170) NDC (0.10, 0.05).
  - Spider-Man, running on the Mid car, crosses it 19.55–19.85: at 19.70, head (0.44, 0.40), 7 % of picture height, the small figure.
  - Line of sight was checked against the heightmap.
  - The mouth spans about 20° of a 75–107° picture width, so the crossing reads the same at every aspect.
- **Backdrop:** 94 % hero; the cross street's walls frame the mouth.
- **Alternate:** if the clone check finds the mouth blocked (a sign or awning), move the lens west along the street to x 60 at the same height.

### S12b — To the Front (19.90–20.65) · follow · east

**Information:** he secures the enemy and takes the front.

| t | Offset from SM root (train, lag 0.10) | Aim | Lens |
|---|---|---|---|
| 19.90–20.65 | (10.5, 3.2, 1.5) | SM Torso + (0, 0, −1.0) | 45° |

- **DOF:** off.
- **Impulses:** {20.30, 0.12, 12, down} (the front-edge landing).
- **Framing:**
  - At 20.12 (frame 1207, subtitle): SM head (0.46, 0.40), feet (0.46, 0.88); the pinned target (0.23, 0.84), so the pin shot lands in frame. At 4:3 the target is at u 0.14.
  - At 20.55: SM head (0.44, 0.39); the nose (0.38, 0.25).
- **Steps:** max position step 1.89 studs/frame (the zip); aim step 4.4°.
- **Clearance:** 6.5 to the train.
- **Alternate:** if the pinned target crosses u 0.05 at 4:3 on C3's real pin, set the aim offset to (0, 0, 0).

### S13 — The Stitch (20.65–22.25) · reveal the plan · neutral · M5, M2

**Information:** his plan, a web brake. The classic front-of-train frame: one steady shot while eight strands fan out. M5's alternation is in his arms, not in cutting.

| t | Position (train) | Aim | Lens | Ease |
|---|---|---|---|---|
| 20.65 | (0, Y_SP + 0.5, −9.0) = (0, −2.4, −9.0) | SM Torso | 50° | — |
| 22.25 | (0, Y_SP + 0.3, −8.0) = (0, −2.6, −8.0) | SM Torso | 46° | smooth |

- **DOF:** focus SM Torso, radius 8, far 0.05 (the strands stay sharp).
- **Impulses:** none. A steady frame lets the strain read in the body.
- **Framing at 20.70 and 22.20 (frames 1242, 1332):** torso (0.50, 0.50); hands at NDC x ±0.37 then ±0.45, y 0.15–0.19 (at 4:3, ±0.49 then ±0.61); head (0.50, 0.31).
  - He is framed from the knees up (94 % of picture height).
  - The strands leave the frame toward the top corners; their anchors (y 55–85) are above the frame by design.
  - The pinned target lies hidden behind his head.
  - Run a tangency check: no strand or roof edge on his head line (ledger L04-0021).
- **Fallback stand point:** the same numbers, with Y_SP = 3.5 (the lens is 6.4 studs higher, relative to his chest).
- **Clearance:** 6.8 to the nose (pref); 8.8 (fallback).
- **Alternate:** if the tangency check finds a strand on his head line, move the lens 0.8 studs east.

### S14a — Strain (22.25–23.05) · intensify · neutral · M2

**Information:** it is costing him everything. A close front shot with the only handheld drift in the cut.

| t | Position (train) | Aim | Lens | Drift |
|---|---|---|---|---|
| 22.25–23.05 | (0.6, Y_SP + 0.2, −6.5) = (0.6, −2.7, −6.5) | SM Torso + (−0.6, 0.5, 0) | 44° | amp 0.25°, 0.7 Hz, seed 323 (pitch/yaw only) |

**Why it differs from the brief.** The brief's (0.6, Y_SP − 0.3, −4.5) at 34° puts his head centre on the top edge, and his left arm, flung out at the L1 snap, leaves the frame at 4:3. The new values hold both.

- **DOF:** focus SM Torso, radius 3, far 0.15.
- **Impulses:** {22.90, 0.25, 8, dir toward his left (screen-right)} (the snap).
- **Framing at 22.90–23.00 (frames 1374, 1380):** torso NDC (−0.14, −0.21); left hand (0.57, 0.02), which passes at 4:3 (0.76); head (0.43, 0.37).
- **Clearance:** 4.9 to him; 6.5 to the nose.
- **Alternate:** the brief's (0.6, Y_SP − 0.3, −4.5) at 34°, if the lead accepts losing the flung left hand at 4:3.

### S14b — The Fan (23.05–24.10) · scale · neutral (east-high) · M2

**Information:** the size of what he is holding; still not enough. **Redesigned:** a high rear three-quarter from the east, 40–45 studs above the train, looking south down its length to him at the nose and the end of the line just beyond.

**Why the brief's camera fails.** (14, 64, −372) is abeam the nose at 23.05. It frames only the nose car, puts 38 % fill behind it, and the train passes rather than approaches. The new view shows the whole train, the strands converging on him, the brake sparks under the nose and the stub ahead.

| t | Position (city) | Aim | Lens | Ease |
|---|---|---|---|---|
| 23.05 | (13.0, 100.0, −320.0) | train (0, −2.0, 6.0), lag 0.10 (city) | 50° | — |
| 24.10 | (12.5, 97.0, −328.0) | same | 50° | out2 |

- **DOF:** off.
- **Impulses:** {23.65, 0.10, 10} (the R1 snap).
- **Framing at 23.65–24.00 (frames 1419, 1440):** his torso NDC (0.03, 0.10–0.12); the nose (0.03, 0.15–0.17); the beam end just beyond him (0.53, 0.42); the Mid roof (0.43, 0.88). He is 9 % of picture height, a wide. Everything stays within NDC x 0.04 at every aspect.
- **Strands:** they run from both walls near the lens toward him. A strand thinner than about a pixel at phone size fails (ledger L02-0032); C4 widths are judged on this still.
- **Clearance:** 40 to the train; 4 to the city (east facade line).
- **Backdrop:** 79 % hero, 13 % street, 8 % fill. The fill is distant canyon beyond the end, allowed for a wide shot (brief §4.2).
- **Ending image:** S14b must not upstage S16 (ledger L02-0072). It shows the load, not the stop.
- **Alternate:** the brief's position if the lead prefers it, with the known partial train and 38 % fill.

### S14c — The Stop (24.10–25.25) · culminate · neutral · M2

**Information:** he did it, at the very edge. Brief values are kept, with heights tied to the stand point.

| t | Position (city) | Aim | Lens | Ease |
|---|---|---|---|---|
| 24.10 | (2.0, ROOF_Y + Y_SP − 5.0, −404.0) = (2.0, 49.5, −404.0) | train (0, −4.0, 0) (nose front) | 40° | — |
| 25.10 | — | SM Torso | — | smooth |
| 25.25 | — | — | 44° | smooth (lens over the shot) |

- **DOF:** off.
- **Impulses:** {24.95, 0.30, 7, dir toward the lens (forward surge)}; punch {24.95, −0.03, 0.10}.
- **Framing at 24.95 (frame 1497):** SM head (0.50, 0.35), torso (0.50, 0.49); the nose front NDC (−0.04, −0.42). His silhouette is against 18 % sky. The vertical FOV is fixed, so the nose front holds y −0.42 at every aspect.
- **Clearance:** 5.5 to the stopped nose and 5.35 through the settle surge; 4.0 to the beam end.
- **Fallback stand point:** without the stand-point term the nose front falls out of frame (NDC y −1.50). With the term, the lens rises with him.
- **Alternate:** if the settle surge brings the nose within 4 studs of the lens, move the lens to z −406.

### S15 — The Edge (25.25–26.55) · release · neutral

**Information:** exhausted, safe, wry. **Redesigned** for the screen-direction law and C8's witnesses (his head, the cocoon, the beam end).

**Why the brief's camera fails.** (−5.0, 46.0, −401.5) sits west of the beam looking about 68° east of the track axis, so it fails QA-CAM-06 (C8 conflict 2). It also shows 38–40 % fill and cannot see the roof, where the cocoon forms at 25.60.

**The new view.** The lens stands 16 studs in front of the nose, slightly above the roof line, looking north-north-west at him. It holds the cocoon on the roof behind him, which answers his look back (ledger L02-0137), and the beam's open stub with the void beneath in the lower frame. That void is the drop.

| t | Position (city) | Aim | Lens | Ease |
|---|---|---|---|---|
| 25.25 | (5.0, ROOF_Y + Y_SP + 2.5, −416.0) = (5.0, 57.0, −416.0) | point (0, ROOF_Y + Y_SP − 3.0, −394.0) = (0, 51.5, −394.0) | 50° | — |
| 26.55 | (4.85, 57.0, −415.4) (0.6-stud push) | same | 50° | smooth |

- **DOF:** focus SM Torso, radius 8, far 0.15.
- **Impulses:** none.
- **Framing at 25.60 and 26.10 (frames 1536, 1566, subtitle):** SM head NDC (0.08, 0.33); the cocoon (−0.09, 0.59–0.60), on C3's lying root at train (0, 0.5, 16.0); the beam end (0.09, −0.56–−0.58). As (u, v): head (0.54, 0.29), feet (0.54, 0.63), cocoon (0.45, 0.13), beam end (0.55, 0.86), inside the subtitle limit. At 4:3 the cocoon is at NDC x −0.13 and the beam end 0.12.
- **Clearance:** 16 to him and the train.
- **Backdrop:** 94 % hero; 1 % fill at 16:9, 8 % at 21:9.
- **Alternate:** none on the west side (QA-CAM-06). If C4's cocoon sits higher than nominal, widen the lens to 54°, which moves every witness 9 % toward the centre.

### S16 — Web of Manhattan (26.55–28.50) · crane · neutral

**Information:** the payoff image, the title, the character. Section 4.4 has the design: a modest crane from the front that keeps the fill walls out and keeps him inside the letterbox to the last frame.

| t | Position (city) | Aim | Lens | Ease |
|---|---|---|---|---|
| 26.55 | (0, 58.5, −417.0) = (0, ROOF_Y + Y_SP + 4.0, −417.0) | SM Torso + (0, 1.0, 4.0) | 54° | — |
| 28.50 | (0, 64.0, −419.0) = (0, ROOF_Y + Y_SP + 9.5, −419.0) | SM Torso + (0, 1.0, 6.0) | 56° | out2 (all three) |

- **DOF:** focus distance 60, radius 45, near 0.5, far 0.1. This softens the walls within 15 studs of the lens.
- **Impulses:** none.
- **Framing:**
  - At 27.40 (frame 1644, the salute, subtitle): SM head NDC (0.00, −0.13); the cocoon (0.00, 0.28).
  - At 28.00, the last unfaded frame, where C7 §5.6's cover starts: head (0.50, 0.60), feet (0.50, 0.81), cocoon (0.50, 0.32). He is 28 % of picture height at 21.4 studs.
  - His feet never drop below NDC −0.52 through 28.50, so his whole figure stays inside the letterbox and the action-safe box to the end of the shot. Against the brief's keys C4 measured his head at NDC −0.86 at 27.5 and −1.07 at 28.0, under the bottom bar.
  - Strands fan from his hands to both walls. With C4's §3.3 anchors, S5–S8 and R5 sit inside the picture from 28.00 at 16:9 and 4:3; S3 and S4 (y 82–84) and L5 (y 70) exit the top (open question 5). Each strand's first 12 studs stay inside the safe box at both aspects.
- **Backdrop:** fill 4 % at 16:9 and 0 % at 4:3, inside the brief's 5 %. At 21:9 or 19.5:9 it is 26 % (the side walls beside the lens), softened by the near blur. Sky is 0 %: the avenue recedes north in haze to FarEndN.
- **Clearance:** 17 to the train.
- **Alternate:** the brief's full crane to (0, 90, −432), only if C4's haze hides the fill walls in the frame-1680 still (30 % fill otherwise).
- **Fallback stand point:** open question 3.
- **Exit:** the fade (28.00–28.30) and the restore. The image already shows where he is when control returns.

## 4. The four signature moves

### 4.1 S03: inverted fall and roll-back

- **Orientation:** base = lookAt(lens, aim, (0, 1, 0)) with the aim's pitch capped at 66°. The camera is never near vertical (|dir·up| ≤ 0.914 < 0.985), so the up vector is always world up and there is no singularity.
- **The roll** is applied afterwards about the view axis (`* CFrame.Angles(0, 0, rad(roll))`). It holds at 180° until 3.85, then smootherstep to 0° at 4.20. The roll angle decreases monotonically 180 → 0, never 180 → 360, so the image turns one way only.
- **Peak roll rate** is 1.875 × 180°/0.35 s = 964°/s (16°/frame). It is an authored spin and is not counted by QA-CAM-02, which measures the look direction (1.6°/frame peak here).
- **Why it reads:** he stays near the frame centre as the stable reference while the city is the ceiling, and holds his `SWAN` pose 3.30–3.60 with only wind micro-motion.
- **Payoff:** the train slides in from the inverted top at 3.75, and the right-way-up frame at 4.20 lands with the train below him, the destination.

### 4.2 S06: orbit in slowed time

- **The camera's clock:** the camera moves at full speed while the world runs at 10 % (train 3.6 studs/s, `Slash1` at 0.1×, particles at TimeScale 0.1).
- **The sweep:** 65° of azimuth in 1.00 s plus a 5° settle. It is a partial arc, never a full orbit (`14 Studio Production/Knowledge/Concepts/Shot purpose and spatial continuity.md`), and stays on his east side at least 1.8 studs off the line between the fighters.
- **Reversed from the brief** (35° → 110° there; 30° → 95° here in C7's convention, measured from his back):
  1. **8.00:** behind his east shoulder; his head and, soft beyond it, the fist and the lunging target. The threat is established (C8 frame 481).
  2. **8.15–8.55:** his head turns toward the fist while the lens passes his east profile, so the head-first read is visible in profile.
  3. **8.55–9.00:** the lens reaches the front-east of his face as he leans into the slip.
  4. **9.05:** real time snaps back. The DOF has pulled from his head to the fist (8.90–9.05).
  5. **9.10:** C3's fist sweeps west to east 1.25 studs in front of his face, between his face and the lens (C3 frames 546–549).
- **Why reversed:** the brief's direction ends behind him, so the dodge would read from the back of his head and the fist could not show at 8.02.
- **Reference:** M4 (memory). The orbit around a near-frozen subject, with one occluder (the fist) and a planned exit (the completed slip), follows `01 Cutscenes/Cinematic Atlas/Action cinematography studies/Disorder - using a rotating view without losing the duel behind a cape.md`.

### 4.3 S10b: snap push-in

- **The rule:** frame 1020 is τ = 17.00, the contact and DamageAt. The position segment 16.80 → 17.00 uses ease `in` (u³), so the camera accelerates and arrives at full speed exactly at τ 17.00.
- **The stop:** the hit-stop then freezes τ for frames 1020–1022, so the lens stops dead on the contact with the punch at full depth (−12 %) and the shake firing on real time. That is "the camera snaps to a dramatic angle and holds the contact for an instant" (M6), built from a dolly, a hold and an impulse, not slow motion.
- **No pan during the push:** the path is nearly collinear with K (start and end offsets 1.5° apart), so the push-in itself does not pan. The 5.3°/frame peak comes later, when the aim hands over to the flying target.
- **Two variables, matched:** dolly and punch are separate (ledger L01-0080; `01 Cutscenes/Development Studies/Cinematography/Choosing a dolly move or a field-of-view change.md`). Review once with only the dolly and once with only the punch at matched final size before combining.
- **Effects:** C4's flare at scale 1.45 must not fill this 4.2-stud frame during the hold (ledger L03-0195).
- **Afterwards:** from real 17.05 the lens recoils 5.9 studs on an `out` ease while the aim hands over to the target within 0.15 s, riding its flat flight to the nose slam (17.50) and keeping its exit screen-right.

### 4.4 S16: the crane without the fill

- **Why the brief's crane fails:** (0, 62, −420) → (0, 90, −432) puts 30 % of the 16:9 frame on the low-detail walls south of z −400, against the brief's own ≤ 5 % rule. The edge rays hit |x| = 18 at z ≈ −400 only if the lens stays within about 20 studs of the end at a 54–56° lens.
- **C1's crane** therefore rises 5.5 studs and backs only 2, ending at (0, 64, −419), with the aim locked to his torso. He stays in the lower half (head v 0.60, feet 0.81 at 28.00), the cocoon sits above and behind him (0.32), and the strands spread to both walls. The brief's fixed aim points let the rising lens push him under the bottom bar from about 27.5 (C4); a torso-locked aim cannot.
- **Wider screens:** they still see the walls beside the lens. The near-field blur (DOF near 0.5 inside 15 studs) is the mitigation.
- **Ending image:** chosen before the middle (`01 Cutscenes/Cinematic Atlas/Cutscene direction/Design the ending image before the middle spectacle.md`). It is the stitch's own eight lines, with nothing added for the picture.

## 5. Lens table

hFOV is at 16:9; at 4:3 it is 2·atan(tan(v/2)·1.333). "Subject" is the key subject's height as a share of picture height for a 5-stud standing figure at the measured distance. "Car" is the closest lens-to-train distance over the shot (ledger L01-0043).

| Shot | vFOV start → end | hFOV 16:9 | Key moment / subject / distance | Subject | Pitch range | Car |
|---|---|---|---|---|---|---|
| S01 | 12 → 14 | 21.2 → 24.6 | 1.00 TG 176 | 16 % | −1.4 … −1.8 | 17.6 |
| S02 | 54 | 84.3 | 1.85 SM 14.1 (crouched ≈ 29 %) | 43 % | −60 … −67 | — |
| S03 | 58 → 64 | 89.2 → 96.0 | 3.45 SM 7.9; 4.15 SM 12.3 | 67 %; 41 % | −29 … −64 | 96 |
| S04 | 62–74 → 60 | 104.1 → 91.5 | 4.30 SM 10.6; 4.85 SM 11.8 | 40 %; 35 % | +25 … −14 | 2.2 |
| S05 | 40 → 36 | 65.8 → 60.0 | 7.75 SM 13.8 | 70 % | −7 … 0 | 3.7 |
| S06 | 38 → 34 | 62.9 → 57.1 | 9.10 SM head 3.8 | head close-up | −5 … −13 | 4.6 |
| S07 | 32 → 56 | 54.0 → 86.8 | 10.40 SM 13.7; 11.75 SM 13.3 | 79 %; 44 % | +1 … −8 | 9.3 |
| S08a | 48 | 76.7 | 12.95 SM 12.8; 13.30 hand 9.7 | 55 %; 72 % | +3 … −21 | 8.9 |
| S08b | 80 | 112.3 | 14.20 hand 8.6 | 43 % | +17 … +24 | 2.0 |
| S09 | 78 → 55 | 110.4 → 85.6 | 15.20 SM 12.1 | 50 % | +25 … −18 | 6.2 |
| S10a | 48 | 76.7 | 16.20 SM 14.8 | 48 % | +5 … +10 | 4.9 |
| S10b | 44 (punch −12 %) | 71.4 | 17.00 K 4.2; 17.40 TG 10.6 | contact; 73 % | +6 … −16 | 2.5 |
| S11a | 58 | 89.2 | 17.95 TG 9.8 | 58 % | −1 | 2.15 |
| S11b | 54 → 48 | 84.3 → 76.7 | 19.05 beam end 55 | (13 %) | −8 | 7.0 |
| S12a | 60 | 91.5 | 19.70 SM 73.5 | 7 % | +12 | 66 |
| S12b | 45 | 72.7 | 20.12 SM 13.1 | 58 % | −13 … −22 | 6.5 |
| S13 | 50 → 46 | 79.3 → 74.1 | 21.70 SM 7.7 | 94 % | −3 | 6.8 |
| S14a | 44 | 71.4 | 22.95 SM 6.0 | close-up | +3 | 6.5 |
| S14b | 50 | 79.3 | 23.70 SM 76.4 | 9 % | −45 … −34 | 40 |
| S14c | 40 → 44 | 65.8 → 71.4 | 24.95 SM 8.0 | 98 % | +24 … +43 | 4.3 |
| S15 | 50 | 79.3 | 26.20 SM 17.1 | 39 % | −14 | 16.9 |
| S16 | 54 → 56 | 84.3 → 86.8 | 28.00 SM 21.4 | 28 % | −8 … −18 | 18.5 |

## 6. Backdrop audit

Shares are the fraction of 512 rays cast across the 16:9 picture at the key moment: hero = |x| ≤ 120 and |z| ≤ 400 (detailed blocks), fill = beyond (`Fill*` and FarEnd meshes, approximated as 340-high masses), street, sky. No shot shows a void (ledger L01-0133). Presence is still checked on the viewing client after `Stage:Ready()`.

| Shot | Hero | Fill | Street | Sky | Landmark |
|---|---|---|---|---|---|
| S01 | 12 % | 87 % | 1 % | 0 | far canyon and FarEndN in haze (train in the fill zone; unavoidable) |
| S02 | 64 % | 29 % | 6 % | 0 | the perch edge, the canyon drop, the train below |
| S03 | 92–94 % | 0 | 6–8 % | 0 | the setback, the canyon floor as ceiling, the beam |
| S04 | 85–95 % | 1–5 % | 0–4 % | 0–10 % | the east tower setback (anchor A), then the Mid roof |
| S05 | 100 % | 0 | 0 | 0 | the streaming east-then-west facades |
| S06 | 100 % | 0 | 0 | 0 | west facades, soft |
| S07 | 100 % | 0 | 0 | 0 | west facades; the north crossing gap behind the launch |
| S08a | 100 % | 0 | 0 | 0 | west facades |
| S08b | 94 % | 2 % | 0 | 5 % | the car side, east facades streaming, a strip of sky |
| S09 | 97 % | 0 | 3 % | 0 | the west facade (anchor V) |
| S10a | 100 % | 0 | 0 | 0 | facades north-west |
| S10b | 100 % | 0 | 0 | 0 | facades; the nose at the slam |
| S11a | 95 % | 2 % | 2 % | 0 | the train behind, both walls |
| S11b | 61 % | 32 % | 7 % | 0 | the beam stub, last pylon, FarEndS in haze |
| S12a | 94 % | 6 % | 0 | 0 | the cross street's walls framing the mouth |
| S12b | 100 % | 0 | 0 | 0 | east facades streaming |
| S13 | 95 % | 2 % | 3 % | 0 | both walls (the strands' anchors) |
| S14a | 96 % | 2 % | 2 % | 1 % | the windshield behind him |
| S14b | 79 % | 8 % | 13 % | 0 | the whole train, both walls, the beam's end ahead |
| S14c | 82 % | 0 | 0 | 18 % | the nose overhead, sky |
| S15 | 94 % | 1 % | 5 % | 0 | the nose, the roof with the cocoon, the beam stub |
| S16 | 90 % | 4 % | 6 % | 0 | the train at the stub, both walls, the avenue north |

## 7. Camera data in the spec schema

C7 §2.7 field names, plus the extensions marked ⟂C7 in section 1 (`mid`, `mix`, `toward`, `lead`, `pitchMax`, `frame = "world"`, `toTrain`, directional `aimBlend` ramps, `dir`, `{dist = n}` focus, `"speed"` lens keys). Values that depend on G1, the stand point or solvers are nominal and are regenerated from the formulas in section 3:

- 3.8 = roofHW + 0.3;
- −2.4, −2.6 and −2.7 = Y_SP + 0.5, + 0.3 and + 0.2;
- 49.5, 57.0 and 51.5 = ROOF_Y + Y_SP − 5.0, + 2.5 and − 3.0;
- 58.5 and 64.0 in S16 = ROOF_Y + Y_SP + 4.0 and + 9.5 (fallback: open question 3);
- the S02 positions = P + offsets;
- S10b = K + offsets.

Parsed with StyLua (Luau syntax) before publication (ledger L03-0098).

```lua
return {
	shots = {
		{ id = "S00", t0 = 0.00, t1 = 0.30, rig = "black", side = "neutral" },
		{ id = "S01", t0 = 0.30, t1 = 1.70, rig = "keys", side = "neutral", space = "city",
			pos = { { 0.30, { 2.5, 66.0, 300.0 } }, { 1.70, { 2.5, 65.6, 303.5 }, "linear" } },
			aim = { actor = "target", part = "Torso", lag = 0.08 },
			fov = { { 0.30, 12 }, { 1.70, 14, "smooth" } }, roll = { { 0.30, 0 } } },
		{ id = "S02", t0 = 1.70, t1 = 2.60, rig = "keys", side = "neutral", space = "city",
			pos = { { 1.70, { -20.0, 213.4, 363.4 } }, { 2.60, { -20.4, 213.9, 364.0 }, "smooth" } },
			aim = { keys = {
				{ 1.70, { mix = { { actor = "spider", part = "Head" }, { space = "train", pos = { 0, 0, 11 } } }, w = 0.15 } },
				{ 2.20, { mix = { { actor = "spider", part = "Head" }, { space = "train", pos = { 0, 0, 11 } } }, w = 0.15 }, "hold" },
				{ 2.60, { mix = { { actor = "spider", part = "Torso" }, { space = "train", pos = { 0, 0, 11 } } }, w = 0.12 }, "smooth" } } },
			fov = { { 1.70, 54 } }, roll = { { 1.70, 0 } },
			dof = { { 1.70, focus = { actor = "spider", part = "Head" }, radius = 12, far = 0.06, near = 0 } } },
		{ id = "S03", t0 = 2.60, t1 = 4.20, rig = "follow", side = "neutral", space = "city",
			follow = { actor = "spider", part = "root", frame = "world", lag = 0,
				off = { { 2.60, { 1.8, 4.0, 4.8 } }, { 3.00, { 2.0, 4.6, 4.6 }, "smooth" },
					{ 3.60, { 2.0, 7.6, 5.0 }, "smooth" }, { 4.20, { 2.0, 12.0, 6.2 }, "smooth" } } },
			aim = { actor = "spider", part = "Torso", lead = { window = 0.20, dist = 2.0 } }, pitchMax = 66,
			fov = { { 2.60, 58 }, { 4.20, 64, "smooth" } },
			roll = { { 2.60, 180 }, { 3.85, 180, "hold" }, { 4.20, 0, "smooth" } }, up = { 0, 1, 0 } },
		{ id = "S04", t0 = 4.20, t1 = 5.35, rig = "follow", side = "neutral", space = "city",
			follow = { actor = "spider", part = "root", frame = "world", lag = 0.06,
				off = { { 4.20, { -1.0, -9.0, 9.0 } }, { 4.45, { -0.5, -7.5, 9.5 }, "smooth" },
					{ 4.70, { 0.0, -3.0, 9.0 }, "smooth" }, { 4.95, { 0.4, -1.0, 8.5 }, "smooth" } },
				toTrain = { t0 = 4.95, t1 = 5.20, pos = { 0.4, 3.8, 44.0 }, ease = "smooth" } },
			aim = { actor = "spider", part = "Torso" },
			aimBlend = {
				{ t0 = 4.20, t1 = 4.70, rampIn = 0.25, rampOut = 0.25, to = { web = "A", at = "anchor" }, w = 0.30, mode = "dir" },
				{ t0 = 4.65, t1 = 5.30, rampIn = 0.25, rampOut = 0.25, to = { space = "train", pos = { 0, 0, 30 } }, w = 0.30, mode = "dir" } },
			speedFov = { actor = "spider", vMin = 40, vMax = 90, fovMin = 62, fovMax = 74 },
			fov = { { 4.20, "speed" }, { 5.05, "speed" }, { 5.30, 60, "smooth" } }, roll = { { 4.20, 0 } },
			shake = { { 5.10, 0.25, 9, dir = { 0, -1, 0 } } } },
		{ id = "S05", t0 = 5.35, t1 = 8.00, rig = "orbit", side = "east", space = "train",
			orbit = { center = { mid = { "spider", "target" }, lag = 0.15, y = 0 }, ref = "world",
				keys = { { 5.35, 6.0, 8.55, 4.4 }, { 7.40, 90.0, 13.0, 2.4, "smooth" }, { 8.00, 90.0, 13.0, 2.4, "hold" } } },
			aim = { keys = {
				{ 5.35, { mix = { { actor = "target", part = "Torso" }, { actor = "spider", part = "Torso" } }, w = 0.32 } },
				{ 6.90, { mix = { { actor = "target", part = "Torso" }, { actor = "spider", part = "Torso" } }, w = 0.48 }, "smooth" },
				{ 7.40, { mid = { "spider", "target" }, lag = 0.15, y = 2.4 }, "smooth" } } },
			fov = { { 5.35, 40 }, { 8.00, 36, "smooth" } }, roll = { { 5.35, 0 } } },
		{ id = "S06", t0 = 8.00, t1 = 9.25, rig = "orbit", side = "east", space = "train",
			orbit = { center = { actor = "spider", part = "Head" }, ref = "facing",
				keys = { { 8.00, 30.0, 3.2, 0.3 }, { 9.00, 95.0, 3.6, 0.8, "smooth" }, { 9.25, 100.0, 4.0, 0.6, "smooth" } } },
			aim = { actor = "spider", part = "Head", toward = { actor = "target", witness = "fist_R" }, dist = 0.4 },
			fov = { { 8.00, 38 }, { 9.25, 34, "smooth" } }, roll = { { 8.00, 0 } },
			dof = { { 8.00, focus = { actor = "spider", part = "Head" }, radius = 1.5, far = 0.25, near = 0 },
				{ 8.90, focus = { actor = "spider", part = "Head" }, radius = 1.5, far = 0.25, near = 0, ease = "hold" },
				{ 9.05, focus = { actor = "target", witness = "fist_R" }, radius = 2.0, far = 0.25, near = 0, ease = "smooth" },
				{ 9.25, focus = { actor = "spider", part = "Head" }, radius = 6, far = 0.05, near = 0, ease = "smooth" } } },
		{ id = "S07", t0 = 9.25, t1 = 12.75, rig = "orbit", side = "east", space = "train",
			orbit = { center = { mid = { "spider", "target" }, lag = 0.15, y = 0 }, ref = "world",
				keys = { { 9.25, 90.0, 13.0, 2.5 }, { 10.95, 90.0, 13.0, 2.5, "hold" }, { 11.80, 90.0, 13.4, 4.5, "smooth" },
					{ 12.75, 90.0, 13.4, 4.5, "hold" } } },
			aim = { keys = { { 9.25, { mid = { "spider", "target" }, lag = 0.15, y = 2.3 } },
				{ 10.95, { mid = { "spider", "target" }, lag = 0.15, y = 2.3 }, "hold" },
				{ 11.80, { mid = { "spider", "target" }, lag = 0.15, y = 4.75, dz = -0.6 }, "smooth" },
				{ 12.00, { mid = { "spider", "target" }, lag = 0.15, y = 4.75, dz = -0.6 }, "hold" },
				{ 12.30, { mid = { "spider", "target" }, lag = 0.15, y = 2.6 }, "smooth" } } },
			fov = { { 9.25, 32 }, { 10.95, 32, "hold" }, { 11.80, 56, "smooth" }, { 12.75, 56, "hold" } }, roll = { { 9.25, 0 } },
			shake = { { 9.40, 0.10, 14, dir = { 1, 0, 0 } }, { 9.70, 0.10, 14, dir = { 1, 0, 0 } },
				{ 10.40, 0.30, 9, dir = { 1, 0.2, 0 } }, { 11.25, 0.35, 9, dir = { 0.2, 1, 0 } } },
			punch = { { 10.40, -0.04, 0.06 }, { 11.25, -0.05, 0.07 } } },
		{ id = "S08a", t0 = 12.75, t1 = 13.40, rig = "keys", side = "east", space = "train",
			pos = { { 12.75, { 13.0, 3.8, 33.0 } }, { 13.30, { 12.6, 2.4, 33.6 }, "smooth" }, { 13.40, { 12.6, 2.4, 33.6 }, "hold" } },
			aim = { keys = { { 12.75, { space = "train", pos = { 0.2, 4.2, 32.6 } } },
				{ 12.95, { space = "train", pos = { 0.2, 4.0, 33.4 } }, "smooth" },
				{ 13.30, { space = "train", pos = { 3.5, -0.6, 34.4 } }, "smooth" },
				{ 13.40, { space = "train", pos = { 3.8, -1.0, 34.6 } }, "smooth" } } },
			fov = { { 12.75, 48 } }, roll = { { 12.75, 0 } },
			shake = { { 12.95, 0.35, 9, dir = { 0.3, -1, 0 } } }, punch = { { 12.95, -0.05, 0.07 } } },
		{ id = "S08b", t0 = 13.40, t1 = 14.55, rig = "keys", side = "east", space = "train",
			pos = { { 13.40, { 6.2, -4.4, 41.9 } }, { 14.55, { 6.0, -4.2, 41.2 }, "linear" } },
			aim = { keys = { { 13.40, { space = "train", pos = { 3.8, -2.2, 35.0 } } },
				{ 13.95, { space = "train", pos = { 3.8, -2.2, 35.0 } }, "hold" },
				{ 14.25, { mix = { { space = "train", pos = { 3.8, -2.2, 35.0 } }, { actor = "target", part = "Head" } }, w = 0.15 }, "smooth" } } },
			fov = { { 13.40, 80 } }, roll = { { 13.40, 4 } } },
		{ id = "S09", t0 = 14.55, t1 = 15.95, rig = "follow", side = "east", space = "train",
			follow = { actor = "spider", part = "root", frame = "train", lag = 0.12,
				off = { { 14.55, { 8.0, -3.5, 8.0 } }, { 14.95, { 8.5, 1.0, 7.5 }, "smooth" }, { 15.25, { 8.5, 6.0, 7.2 }, "smooth" },
					{ 15.60, { 8.5, 4.0, 7.0 }, "smooth" }, { 15.95, { 8.0, 3.2, 6.6 }, "smooth" } } },
			aim = { mix = { { actor = "spider", part = "Torso" }, { actor = "target", part = "Head" } }, w = 0.25 },
			aimBlend = { { t0 = 14.55, t1 = 15.10, rampIn = 0.18, rampOut = 0.30, to = { web = "V", at = "anchor" }, w = 0.45, mode = "dir" } },
			fov = { { 14.55, 78 }, { 14.80, 78, "hold" }, { 15.20, 55, "smooth" } }, roll = { { 14.55, 0 } },
			shake = { { 14.75, 0.12, 12 }, { 15.60, 0.15, 10, dir = { 0, -1, 0 } } } },
		{ id = "S10a", t0 = 15.95, t1 = 16.80, rig = "follow", side = "east", space = "train",
			follow = { actor = "target", part = "root", frame = "train", lag = 0,
				off = { { 15.95, { 8.5, -0.8, -4.0 } }, { 16.80, { 8.8, -0.6, -3.0 }, "smooth" } } },
			aim = { mix = { { actor = "spider", part = "Torso" }, { actor = "target", part = "Torso" } }, w = 0.5 },
			fov = { { 15.95, 48 } }, roll = { { 15.95, 0 } },
			shake = { { 16.20, 0.15, 10, dir = { -1, 0, 0 } } } },
		{ id = "S10b", t0 = 16.80, t1 = 17.55, rig = "keys", side = "east", space = "train",
			pos = { base = { mix = { { actor = "target", witness = "chest_L" }, { actor = "target", witness = "chest_R" } }, w = 0.5, at = 17.00 },
				keys = { { 16.80, { 5.5, -0.6, -4.0 } }, { 17.00, { 3.4, -0.4, -2.4 }, "in" }, { 17.55, { 7.5, 2.0, -6.5 }, "out" } } },
			aim = { keys = { { 16.80, { mix = { { actor = "target", witness = "chest_L" }, { actor = "target", witness = "chest_R" } }, w = 0.5, at = 17.00 } },
				{ 17.00, { mix = { { actor = "target", witness = "chest_L" }, { actor = "target", witness = "chest_R" } }, w = 0.5, at = 17.00 }, "hold" },
				{ 17.15, { actor = "target", part = "Torso", off = { 0, 0.5, 0 }, lag = 0.08 }, "smooth" } } },
			fov = { { 16.80, 44 } }, roll = { { 16.80, 0 } },
			dof = { { 16.80, focus = "aim", radius = 2.0, far = 0.15, near = 0 }, { 17.05, focus = "aim", radius = 2.0, far = 0.15, near = 0, ease = "hold" },
				{ 17.20, focus = "aim", radius = 6, far = 0.05, near = 0, ease = "smooth" } },
			shake = { { 17.00, 0.55, 8, dir = { 1, 0.3, 0 } }, { 17.50, 0.25, 9, dir = { 0, -1, 0 } } },
			punch = { { 17.00, -0.12, 0.083 } } },
		{ id = "S11a", t0 = 17.55, t1 = 18.25, rig = "keys", side = "neutral", space = "train",
			pos = { { 17.55, { -2.0, 2.4, 6.5 } } }, aim = { space = "train", pos = { 0, 2.0, 30.0 } },
			fov = { { 17.55, 58 } }, roll = { { 17.55, 0 } }, shake = { { 17.60, 0.30, 6, dir = { 0, -1, 0 } } } },
		{ id = "S11b", t0 = 18.25, t1 = 19.10, rig = "keys", side = "neutral", space = "city",
			pos = { { 18.25, { 0, 58, -240 } }, { 19.10, { 0, 55, -352 }, "linear" } },
			aim = { dir = { yaw = 180, pitch = -8 } },
			fov = { { 18.25, 54 }, { 19.10, 48, "smooth" } }, roll = { { 18.25, 0 } } },
		{ id = "S12a", t0 = 19.10, t1 = 19.90, rig = "keys", side = "east", space = "city",
			pos = { { 19.10, { 70, 40, -186 } } },
			aim = { keys = { { 19.10, { space = "city", pos = { 0, 55, -190 } } }, { 19.90, { space = "city", pos = { 0, 55, -199 } }, "smooth" } } },
			fov = { { 19.10, 60 } }, roll = { { 19.10, 0 } } },
		{ id = "S12b", t0 = 19.90, t1 = 20.65, rig = "follow", side = "east", space = "train",
			follow = { actor = "spider", part = "root", frame = "train", lag = 0.10, off = { { 19.90, { 10.5, 3.2, 1.5 } } } },
			aim = { actor = "spider", part = "Torso", off = { 0, 0, -1.0 } },
			fov = { { 19.90, 45 } }, roll = { { 19.90, 0 } }, shake = { { 20.30, 0.12, 12, dir = { 0, -1, 0 } } } },
		{ id = "S13", t0 = 20.65, t1 = 22.25, rig = "keys", side = "neutral", space = "train",
			pos = { { 20.65, { 0, -2.4, -9.0 } }, { 22.25, { 0, -2.6, -8.0 }, "smooth" } },
			aim = { actor = "spider", part = "Torso" },
			fov = { { 20.65, 50 }, { 22.25, 46, "smooth" } }, roll = { { 20.65, 0 } },
			dof = { { 20.65, focus = "aim", radius = 8, far = 0.05, near = 0 } } },
		{ id = "S14a", t0 = 22.25, t1 = 23.05, rig = "keys", side = "neutral", space = "train",
			pos = { { 22.25, { 0.6, -2.7, -6.5 } } }, aim = { actor = "spider", part = "Torso", off = { -0.6, 0.5, 0 } },
			fov = { { 22.25, 44 } }, roll = { { 22.25, 0 } },
			dof = { { 22.25, focus = "aim", radius = 3, far = 0.15, near = 0 } },
			drift = { amp = 0.25, hz = 0.7, seed = 323 }, shake = { { 22.90, 0.25, 8, dir = { 1, 0.2, 0 } } } },
		{ id = "S14b", t0 = 23.05, t1 = 24.10, rig = "keys", side = "neutral", space = "city",
			pos = { { 23.05, { 13.0, 100.0, -320.0 } }, { 24.10, { 12.5, 97.0, -328.0 }, "out2" } },
			aim = { space = "train", pos = { 0, -2.0, 6.0 }, lag = 0.10 },
			fov = { { 23.05, 50 } }, roll = { { 23.05, 0 } }, shake = { { 23.65, 0.10, 10 } } },
		{ id = "S14c", t0 = 24.10, t1 = 25.25, rig = "keys", side = "neutral", space = "city",
			pos = { { 24.10, { 2.0, 49.5, -404.0 } } },
			aim = { keys = { { 24.10, { space = "train", pos = { 0, -4.0, 0 } } }, { 25.10, { actor = "spider", part = "Torso" }, "smooth" } } },
			fov = { { 24.10, 40 }, { 25.25, 44, "smooth" } }, roll = { { 24.10, 0 } },
			shake = { { 24.95, 0.30, 7, dir = { 0, 0, 1 } } }, punch = { { 24.95, -0.03, 0.10 } } },
		{ id = "S15", t0 = 25.25, t1 = 26.55, rig = "keys", side = "neutral", space = "city",
			pos = { { 25.25, { 5.0, 57.0, -416.0 } }, { 26.55, { 4.85, 57.0, -415.4 }, "smooth" } },
			aim = { space = "city", pos = { 0, 51.5, -394.0 } },
			fov = { { 25.25, 50 } }, roll = { { 25.25, 0 } },
			dof = { { 25.25, focus = { actor = "spider", part = "Torso" }, radius = 8, far = 0.15, near = 0 } } },
		{ id = "S16", t0 = 26.55, t1 = 28.50, rig = "keys", side = "neutral", space = "city",
			pos = { { 26.55, { 0, 58.5, -417.0 } }, { 28.50, { 0, 64.0, -419.0 }, "out2" } },
			aim = { keys = { { 26.55, { actor = "spider", part = "Torso", off = { 0, 1.0, 4.0 } } },
				{ 28.50, { actor = "spider", part = "Torso", off = { 0, 1.0, 6.0 } }, "out2" } } },
			fov = { { 26.55, 54 }, { 28.50, 56, "out2" } }, roll = { { 26.55, 0 } },
			dof = { { 26.55, focus = { dist = 60 }, radius = 45, far = 0.1, near = 0.5 } } },
	},
}
```

## 8. Camera QA mapping

| Test | Shots most at risk | Measurement and what to watch |
|---|---|---|
| QA-CAM-01 cuts | S00→S01 (late fade-up), S10b→S11a (cut at real 17.55 inside the 17.00 catch-up, where τ trails t by ≤ 8 ms) | C8 `cutsMatch` at 60 and 144 Hz. Shot = the one whose [t0, t1) holds t. A one-frame step on either side of a cut is the v319 bleed signature. |
| QA-CAM-02 aim ≤ 6°/frame (S10b ≤ 9) | S10b 5.3 (handover to the flight), S09 5.2 (anchor-V ramp), S12b 4.4, S04 4.3 | Path only, shake excluded. If S09 exceeds, lengthen its 0.18 s ramp. If S10b exceeds on the built flight, lengthen its 0.15 s aim blend. |
| QA-CAM-03 position ≤ 2.5 studs/frame | S04 (follows his solved speed; 2.59 on the nominal path), S11b 2.20 (linear) | City space. S04 fails exactly when the solved swing exceeds 150 studs/s (open question 1). |
| QA-CAM-04 clearance | S08b (2.0 to the car), S04 (2.2 to the roof at landing), S11a (2.15), S10b (2.5 to the roof, 2.9 to the flying target), S06 (≥ 0.5 to the punching arm; C3's fist passes 3.2 from the lens), riding lenses at x ≤ 13.4 (S05, S07, S08a, S09) | 240 Hz swept sphere on C8's stage clones, or the offline 2.5-D heightmap check if the oracle fails. Nothing is queried at runtime; section 3's numbers are baked. |
| QA-CAM-05 framing | S10b frame 1026 (4:3 x 0.79), S09 frames 882/885 (anchor V at 4:3 x −0.73), S15 (beam end at −0.58 against −0.65), S05 frame 396 at 4:3 (head u 0.16) | C8's NDC box at 16:9, 4:3, 21:9 and 19.5:9 with C8's witnesses (C8 §3.2). Every listed frame passed in the planning model at all four aspects for the preferred stand point, on C3's paths. S07 keeps his feet inside the picture but below the action-safe line over 11.25–11.95; feet are not a C8 witness. |
| QA-CAM-06 direction | S11a (lens x −2.0, look-x +0.08), S14b (look-x −0.29), S15 (−0.22), S10b (target torso x 0.16 at 17.05, 0.24 at 17.45) | Look-x ≤ +0.5 from 5.35. The S10b target's torso x at 17.45 > at 17.05; the S12a train left to right. |
| QA-CAM-07 roll | every shot with impulses (reused shake roll ≤ 0.13° at trauma 0.55) | atan2(Right.Y, Up.Y) within ±0.5° except S03 (any) and S08b (4 ± 0.5°). |
| QA-CAM-08 settings | S10b, S07, S08a, S14c (punches), S14a (drift stays) | `CameraShake = false` or ReducedMotion: rendered = path, and punches off. `ReducedFlashes`: offsets × 0.4. |
| QA-CAM-09 (C8) S06 focus | S06 | FocusDistance within ±0.2 of the lens-to-head distance until 8.90, then the fist. |

**Fallback stand point** (Y_SP = +3.5). S13 and S14a pass. S14c, S15 and S16 pass only with the stand-point terms of section 7's notes (lens and aim heights move with Y_SP), and S16 needs open question 3 to show the cocoon. With fixed numbers S15 loses his head and S14c the nose front, so Phase C must regenerate them from the formulas.

## Open questions for the lead

1. **Act I energy.** Falling about 145 studs to the roof at g_c 60 yields about 130 studs/s at roof height, but the landing must match the train within 15 % plus 8 studs/s (brief §4.4.4). That is impossible for a pure pendulum; a line that never lengthens (brief §7.2) cannot absorb energy. *Default:* C2 and the solver add an authored, damped loading phase. S04 stays a follow rig, and if the solved speed exceeds 150 studs/s, QA-CAM-03 is measured relative to him for S04 only.
2. **C7 schema extensions** (section 1): train-space lag, the orbit `mid` centre, the `world` follow frame, directional `aimBlend` and impulse `dir`. *Default:* C7 adopts all five. Without them, city-space lag misplaces train riders by 2.9–5 studs, a fixed z 31.5 centre costs S05 and S07 up to 1.6 studs of framing, S04's anchor leaves the frame, and the shake loses its direction.
3. **Fallback stand point in S16.** With Y_SP = +3.5 the lying cocoon sits directly behind him from any front lens; it clears his head only with the lens at ROOF_Y + Y_SP + 9.0 → + 14.5, where 16:9 fill reaches 10 %. *Default:* use those heights in the fallback and accept the fill. S13–S15 already move with Y_SP.
4. **CameraShake off and ReducedMotion also remove the FOV punches** (C7 keeps them). *Default:* remove. The S14a drift stays, as C8 rules.
5. **Strand anchors in S16** (C4 §3.3). Five of the eight wall anchors are inside the picture from 28.00; S3, S4 and L5 exit the top. *Default:* C8 reads "all eight strands in frame" as each strand's first 12 studs, which pass at 16:9 and 4:3. C4 may lower L5 by 4 studs, inside its own tolerance, to bring a sixth anchor in.
6. **Ultrawide and phone aspect for S16** (26 % fill at 21:9). *Default:* accept, with the near-field blur. The alternative is a horizontal-FOV cap above 16:9, which pushes his feet into the subtitle band.
7. **S01 backdrop.** The fill zone is unavoidable while the train is north of z 400. *Default:* accept it, with C4's haze and the 9° alternate if G1 shows flat walls.
8. **S14b and S15 redesigns.** *Default:* as in this chapter. The brief's positions are documented alternates.
9. **The S03 "sky at the bottom" line.** *Default:* drop it. The train is the Information line.

## Conflicts with the master brief

Items 1–16 are framing changes under brief §11.4; no event, hold, cut or space moves. Item 17 changes method only. Shots S05–S11a are framed on C3's path, not the brief's (C3 §4.1).

1. **S02:** camera beyond the tower edge, high and south, looking north-down; he sits on the right third. The brief's camera cannot see the train.
2. **S03:** follow offset north-east of him instead of P + (−4, +6, +5), which would pass through the tower. "The sky at the bottom" is replaced by the far canyon haze.
3. **S04:** world-frame offset (−1, −9, 9) → (0.4, −1, 8.5), lag 0.06, directional blends, instead of the velocity-frame (0, −3, 9) with lag 0.10, which was inside the west facade.
4. **S05:** starts over the right shoulder, not the left (no west-of-centre camera; Spider-Man screen-left throughout). Ledgers L02-0006 and L04-0067 assumed the left.
5. **S06:** sweep reversed (behind-east → front-east), so the fist is in frame at 8.02 and crosses between his face and the lens at 9.10.
6. **S07:** 13.0 studs at 32° (not 11.5 at 30°) for full bodies above the subtitle band; launch to 56° at 13.4 studs (not 40° at 13.5); the aim returns to the ground at 12.00–12.30 for C3's 12.25 landing.
7. **S08a:** keyed to C3's pounce (hammer at 12.95 from the top of the leap); aim follows him over the edge; lens 48° (not 42°).
8. **S09:** low start (−3.5) and 78° lens with a 45 % blend to anchor V, to meet C8's witness; x offsets 8.0–8.5 so the lens stays at x ≤ 13.4.
9. **S11a:** height 2.4 (not 1.2), separating the two bodies.
10. **S11b (decision on C8 conflict 1):** re-timed, not excepted. The brief's positions and times stay, with a linear push at 2.20 studs/frame instead of the ease-out, which starts near 4.4 studs/frame and fails QA-CAM-03.
11. **S14a:** (0.6, Y_SP + 0.2, −6.5) at 44° (not (0.6, Y_SP − 0.3, −4.5) at 34°).
12. **S14b:** high rear three-quarter (13, 100, −320) → (12.5, 97, −328) instead of (14, 64, −372). The train recedes rather than approaches.
13. **S15 (decision on C6 open item 9 and C8 conflict 2):** moved, not exempted. East-front (5, 57, −416), look-x −0.22, instead of the west-side (−5, 46, −401.5), which looks about 68° east and fails QA-CAM-06. It is eye level (pitch −14°), so C6's "low beside" rung becomes "front, eye level".
14. **S16 (re-framed for C4's finding):** crane (0, 58.5, −417) → (0, 64, −419) with a torso-locked aim, instead of → (0, 90, −432) with fixed aim points, which put him under the bottom bar from about 27.5 with 30 % fill. His feet stay above NDC −0.52 to 28.50; fill is 4 %.
15. **S01's alternate** (east pass-by at z ≈ 380) is geometrically impossible in 0.30–1.70.
16. **S10b:** the lens recoils 5.9 studs from real 17.05 on an `out` ease (not 4 studs from τ 17.05), and the aim hands over in 0.15 s; with C3's K (0.40, 3.15, 36.55) and flight, the brief's pull-back loses the target at 17.10.
17. **Raycasts (brief §4.1 cornices, §4.6 steps 3 and 6, S14b's note):** the brief has cameras raycast the placed city, but its meshes are `CanQuery = false` with box collision. C1 solved every camera clearance and line of sight offline and baked them as fixed values; nothing queries at runtime. Phase C confirms on C8's stage clones and writes any correction back into section 7 (section 1.6).

## Ledger adoptions

To be added in the reconciliation pass (02 §6). 148 ledger entries list C1 under "Applies to". Several were adopted in the body and are cited by id (L01-0043, L01-0076, L01-0084, L01-0088, L01-0089, L01-0152, L02-0006, L02-0032, L02-0061, L02-0067, L02-0071, L02-0072, L02-0077, L02-0081, L02-0137, L02-0151, L03-0098, L03-0136, L03-0146, L03-0161, L03-0195, L04-0021, L04-0093, L05-0041, L05-0165, L06-0045, L06-0053, L06-0210). Two were rejected:

- **L02-0140**, the swan/brace rhyme by matched framing: the rhyme is carried by the pose, and S03's inversion is the brief's M3 design.
- **L04-0006 and L04-0025's** 35° → 110° direction for S06 (section 4.2).

## Reference receipts

| Id | Source | Time / file | Review mode | Taken | Not taken | Limitation |
|---|---|---|---|---|---|---|
| R1-01 | *Spider-Man 2* (2004), elevated-train fight (M1) | — | memory | side tracking with the city streaming behind; the hero hanging off the car side (S05–S10, S08b) | dialogue, shots, music | no footage in the vault |
| R1-02 | *Spider-Man 2* (2004), the train stop (M2) | — | memory | the front-of-train frame of the braced hero and the strand fan (S13, S14a, S16); the stop at the edge (S14c) | dialogue, specific shots | memory only |
| R1-03 | *Into the Spider-Verse* (2018), leap of faith (M3) | — | memory | the inverted city as a ceiling and the roll back as he takes control (S03) | stepped animation, comic overlays (owner 317) | memory only |
| R1-04 | *The Amazing Spider-Man 2* (2014), Times Square slow motion (M4) | — | memory | a full-speed camera moving around a slowed hero (S06) | the slow-motion-heavy pacing (owner 2026-10-13) | memory only |
| R1-05 | *Spider-Man: Homecoming* (2017), ferry (M5) | — | memory | the alternating stitching rhythm, kept inside one steady frame (S13) | cutting per strand | memory only |
| R1-06 | *Spider-Man* (2002), rooftop perch (M7) | — | memory | the hero high on a ledge with the city far below (S02) | specific framing | memory only |
| R1-07 | Marvel's Spider-Man 2 reveal (official upload) | `01 Cutscenes/Cinematic Atlas/Showcase staging studies/Frames/ZRhJT2nmvA4/00120.000s.jpg` | sampled frame | close behind-the-back framing at the moment of the leap (S03's opening proximity) | the HUD | one still |
| R1-08 | same | `…/ZRhJT2nmvA4/00430.000s.jpg`, `00434`, `00435`, `00438`, `00442` | sampled frames | a chase camera behind the swinger, sun ahead, one diagonal line to a solid anchor, destination in view (S04); open space around the arms-wide silhouette (S03) | the green trails, crowded 442 composition | sampled at 1–4 s gaps |
| R1-09 | same | `01 Cutscenes/Cinematic Atlas/Cutscene contact and continuity studies/Frames/spider-rescue-impact/contact-2.jpg`, `contact-3.jpg`, `contact-4.jpg` (frames 564.0–572.75 s) | sampled frames, 0.25 s | a low camera near the surface with the body large (S08b); the web-yank line visible before the launch (S10a); a close camera at the finisher contact, then a short hold and settle (S10b) | the strong Dutch tilt (roll forbidden outside S03 and S08b), electric VFX | quarter-second sampling |
| R1-10 | Marvel Rivals trailer, traced sheets | `04 Characters and Pop Culture/SMASH Roster/Media/Spider 319/ref - Marvel Rivals trailer 18.3-20.8 s swing (traced).jpg` | sampled frames (traced) | a camera below and behind looking up at the swinger with the line rising out of frame (S04); a high view down a street canyon (S03) | the HUD | traced by the 319 author |
| R1-11 | same | `…/ref - Marvel Rivals trailer 14.8-16.9 s combat (traced).jpg` | sampled frames (traced) | a behind-right medium two-shot moving to the side (S05's arc) | the 16.8–16.9 comic colour wipe (owner 317 ban) | traced |
| R1-12 | Owner reference (Wydkendrixk) | `01 Cutscenes/References/cutscene-vfx/frames/wydkendrixk-owner-20261011/contact-1.jpg` (6.0–8.5 s) | sampled frames, 0.5 s | a body crossing the sky with the city below (S03); facades sweeping past for speed (S08b, S12b) | the overlays, smoke over faces | 2 fps sheet |
| R1-13 | v319 previs | `04 Characters and Pop Culture/SMASH Roster/Media/Spider 319/01 shots S1-S5, one row per shot (Blender previs from each shot's camera).png` | inspected stills | the diagnosis only: swing cameras staring up at facades with no destination (teardown defect 5), avoided in S03 and S04 | — | previs, not Play |
