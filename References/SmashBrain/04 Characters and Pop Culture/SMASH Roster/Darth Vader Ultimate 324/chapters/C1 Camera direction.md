---
title: "Darth Vader Ultimate 324 — C1 Camera direction"
tags: [darth-vader, ultimate, cutscene, phase-b, chapter, camera, cinematography, update-324]
date: 2026-10-24
status: phase-b-chapter
implementation: false
---

# C1 Camera direction

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [323 C1 precedent](../../Spider-Man%20Ultimate%20323/chapters/C1%20Camera%20direction.md) · [Battle Beast 324 C1](../../Battle%20Beast%20Ultimate%20324/chapters/C1%20Camera%20direction.md) · [323 05 Build sheet](../../Spider-Man%20Ultimate%20323/05%20Build%20sheet.md) · [323 06 Build log](../../Spider-Man%20Ultimate%20323/06%20Build%20log.md) · [Cinematography library](../../../../01%20Cutscenes/Development%20Studies/Cinematography/INDEX.md)

**Purpose.** This chapter gives every shot of "THE HALLWAY" (S00–S12, with S10 split into S10a and S10b) its complete camera data: rig, clock, keys in real t and τ, aim, lens, roll, depth of field, shake, FOV punch and the CAM-PRESSURE layer. Every shot carries its framing at the key moments inside the 10 % letterbox, a clearance plan against the actual v120 hall parts, its behaviour at 16:9, 4:3, 21:9 and 19.5:9, and an alternate. The two signature frames are solved, not described: the ignition frame (QA-CAM-11, 4.30–4.50) and the clash frame (QA-CAM-10, 14.05), which the S08 slow-motion orbit lands on. Section 7 is the `camera.shots` table, ready to paste; it parses with StyLua (`--syntax Luau`).

**How the numbers were made.** Nothing here touched Studio. Every value comes from an offline planning model in `%LOCALAPPDATA%\Temp\claude\vader324\c1\` (`model.py`, `shots.py`, `analyze.py`, `clash.py`, `emit.py`, plus the `t*.py` probes):

- **The set** is transcribed part by part from `VaderStage120._buildHall` (dumped from the 2026-10-22 place file) into H with the +3 y offset: shell, trough, bevels, kick plates, rails, both pipes, conduits, 22 ribs and rib bevels per side (z −34 … 50 every 4), 22 crossbeams, 19 light panels (z −32 … 40), the 8 lamp housings, the bulkhead pillars and header at z 17.2, the console and its top, the door jambs, lintel, leaves (0.3 crack each side), beacon and door panel, plus crates C1/C2 at the brief's positions. The random greebles are replaced by a conservative slab per wall (inner face |x| = 7.62, y 1.1–9.9). 180 boxes, rotated ones as true oriented boxes.
- **The bodies** follow brief §4.3/§7.1 with the nominal poses in section 1.9 (all ⟂C2/⟂C3).
- **The clock** is brief §8.2 integrated numerically; the model reproduces the brief's τ table (12.94 at 13.00, 13.08 at 13.70, 13.20 at 13.90, 13.35 at 14.05).
- **The camera evaluator** mirrors `SpiderChoreography323.C.Camera` (Hermite position keys with its tangent rule, the eight ease names, keyed aim expressions, orbit columns, roll after `lookAt`) plus the 324 deltas of section 1.2.
- **The checks:** 240 Hz swept clearance (lens point against every box and against actor capsules), 60 Hz aim and position steps, camera-relative screen direction, projection of every witness at four aspects, and a Nelder–Mead solve of the clash frame at five opponent scales.

It is evidence for geometry, not a render. Phase C confirms it on the built stage (section 8).

## 1. Camera grammar for this cut

### 1.1 Space and rigs

- **One static space:** every shot is in **hall space H** (`space = "hall"`), which is O (the stage builds v120's corridor at `O * CFrame.new(0, 3, 0)`, so the floor top is H y 0). `frameOf("hall", τ)` returns O. ⟂C7
- **Rigs** are the composer's own:

| Rig | Lens | Used by |
|---|---|---|
| `black` | Parked on the next shot's first key | S00 |
| `keys` | Hermite through H position keys, each segment eased by the ease named on its end key | S01–S07, S09, S10a, S10b, S11, S12 |
| `orbit` | Fixed H centre + (sin az·r, h, cos az·r); az from +z toward +x; each column eased per key | S08 |

- **No `follow` rig.** S05 uses a keyed dolly at Vader's average pace, so the lens does not inherit the walk's bob; the aim (lag 0.04) does the tracking.
- **Aim targets** are the composer's `{actor, part, lag, off}`, `{space = "hall", pos}`, `{mix = {A, B}, w}` and `{keys}`; actors `"vader"`, `"target"`, `"t1"` … `"t5"`; two new witnesses, `palm_L` and `blade_mid`. ⟂C2 ⟂C7
- **`off` is in part space:** for Vader (facing +z) that is (−x, y, −z) of H, so (0, 0.35, −1.0) is 0.35 up and 1.0 ahead of him; for the opponent (facing −z) it equals H.
- **Held compositions** (ignition, clash, stroke, final image) aim at fixed H points, so body data cannot swing them.

### 1.2 Clocks (brief §8.1, §9.3 items 5–6)

- **Every shot except S11 is `clock = "real"`** (keys on real t clamped into [t0, t1]); before 12.85 τ = t anyway, and S08 needs it: the orbit runs at full speed around bodies at 20 %.
- **S11 is `clock = "tau"`** (keys τ 17.65 → 19.3833): lens, aim and punch freeze with the bodies through the K-05 hold while the shake runs on real t, the owner's "boom boom bam" hit-stop (as 323's S10b and Battle Beast's S05). τ shots clamp to [Tau(t0), Tau(t1)] (Battle Beast C1 §1.2). ⟂C7
- **Bodies are sampled at τ = `C.Tau(t)`;** lags are in τ and only used where rate = 1.
- **The K-01 hold sits inside S08:** every S08 track lands on its 14.05 key with zero velocity and holds through 14.10, so the camera is still for the three held frames by construction.
- **Shake is always real t;** the composer sums the current and previous shot's impulses, so the catch rings into S09 and the stroke into S12.
- **Punch keys are on the shot's clock** (real for S08/S09, τ for S11). ⟂C7

### 1.3 Ease and the stop-at-every-key trap

The ease named on a key shapes the segment that ends there, so `smooth`, `smooth3`, `out` and `out2` on a middle key stop the lens on it; motion that must carry through uses `linear`. The deliberate stops are the clash frame (14.05, `smooth`), the throw's settle (15.35, `out2`), the stroke (τ 18.55, `out2`) and S12's long `out2`. No first segment uses `out` (323's 06 Build log: it starts at three times the average speed); the two `out2` first segments (S10b, S11) start at 0.072 and 0.016 studs per frame.

### 1.4 CAM-PRESSURE (brief §3.5): paths, not shake

CAM-PRESSURE is the camera's share of the aura. It has four parts and none of them is handheld wobble:

| Part | What | Where | Value |
|---|---|---|---|
| Slow push | Each shot with Vader in frame moves 0.4–2.2 studs toward him or lets him walk into a lens that retreats more slowly than he advances | S01, S02, S03, S04, S06, S10a, S10b, S12 | keyed in `pos` |
| FOV narrowing | 2–4 % across his shots | S01 −7.7 %, S02 −3.1 %, S03 −1.9 %, S04 −8 %, S05 −2 %, S06 −3.1 %, S07 −4 %, S10a −3.9 %, S10b −4.1 %, S12 −4 % | keyed in `fov` |
| Drift | A 0.15° two-axis rotation from three summed sines on real t, 0.18 Hz base (one slow sway every 5.6 s, below perception as motion, above it as unease) | S02–S07, S10a, S10b, S12 | `drift = {amp = 0.15, hz = 0.18, seed}` (323 field) |
| Breath dolly | The lens moves toward its aim by a fraction of the lens-to-aim distance, driven by the breath envelope: up over each 1.2 s inhale, down over the 1.6 s exhale | S02–S07, S10a, S10b, S12 | `pressure = {breath = 0.004}` (0.006 in S10a/S10b) |

S01 and S04 narrow more than the brief's 2–4 % on purpose: S01 because it is the slowest push of the cut and he is not yet seen; S04 because the narrowing is how "he grows in frame step by step" while the lens itself holds behind the defenders; S08, S09 and S11 carry no drift or breath because their framing is exact (the clash frame, the throw's pan, the stroke).

**The breath dolly is sub-perceptual by design.** At 0.4 % of a 5–20 stud distance it is 0.02–0.08 studs, and at 0.6 % in S10 it is 0.03–0.1 studs: below any edge's visible shift, but it pulls the frame a hair toward him on every inhale. Its envelope reads C5's breath list (`events.breaths`, real t of each inhale start). The nominal list, used for every number in this chapter, is the brief's rhythm from breath1 at 2.80 (in 1.2 s, out 1.6 s, period 2.8 s) with the brief's two final breaths: **2.80, 5.60, 8.40, 11.20, 14.00, 16.80, 20.60, 22.40**. 19.60 is left out: the hush before 19.30 (QA-AUD-03) and the stroke are the one held breath of the cut, and the camera honours it. ⟂C5

The composer delta (⟂C7), about twelve lines in `C.Camera` after the lens and aim are known and before `lookAt`:

```lua
-- 324 CAM-PRESSURE: breath dolly (path, real t); gated off with shake (brief QA-CAM-08)
local function breathEnv(t)
	local e = 0
	for _, b in Spec.events.breaths or {} do
		if t >= b and t < b + 1.2 then e = max(e, smoothB((t - b) / 1.2))
		elseif t >= b + 1.2 and t < b + 2.8 then e = max(e, 1 - smoothB((t - b - 1.2) / 1.6)) end
	end
	return e
end
if sh.src.pressure and sh.src.pressure.breath and flags.shake ~= false then
	lens = lens + (aim - lens) * (sh.src.pressure.breath * breathEnv(t))
end
```

**Settings.** `CameraShake = false` or `GuiService.ReducedMotionEnabled` removes the shake, the FOV punches, the drift and the breath dolly (brief QA-CAM-08: "shake/punch/drift 0 … pressure push-ins stay: they are paths"). This differs from 323, whose composer kept `drift` as path (323 C8 QA-ACC-03); the brief is newer and wins, so the 323 drift block gains `and flags.shake ~= false`. ReducedFlashes scales shake and punch by 0.4 (323 R-40) and leaves drift and breath. The push-ins and FOV narrowing are keyed paths and always stay. ⟂C7 ⟂C8

### 1.5 Shake, punch and roll

- **Shake** is 323's R-41 variant (`CinematicMath101.shake` with the roll term zeroed and a camera-local `dir`: x screen right, y up, z toward the viewer). trauma = Σ trauma·e^(−decay·(t − tᵢ)), capped at 1. Impulses sit only on declared events: D3's rebound (8.05), the pin (10.55), the push (11.80), the catch (14.05), the throw (14.65), the landing (15.00), four footfalls in S10, and the stroke (19.30). Every decay is ≥ 8 s⁻¹ (footfalls 14), so every impulse is below 0.1 % of full scale within 0.9 s.
- **Direction follows force** ("Camera shock that follows force instead of random noise"): the push and the catch kick screen-right (the force travels +z, which is screen right on every −x lens); the throw kicks right and slightly up; the pin kicks up (the body hits the ceiling); the landing and footfalls kick down; the stroke kicks down and a little right, along the blade's fall.
- **FOV punch:** −3 % at the catch (14.05: "stopped dead", a tightening, not a blow), −6 % at the flick (14.65), −7 % at the stroke (τ 18.55). fov × (1 + amount·e^(−Δ/decay)).
- **Roll.** One authored roll: S08 eases from 0° to **−6.8°** (composer sign, `CFrame.Angles(0, 0, rad(roll))` after `lookAt`) on the orbit and holds through the K-01 hold. It is the clash frame's Dutch angle (section 4.5). Its value changes with the opponent's scale (section 4.5, `clashByScale`). Every other shot holds 0° and must stay within ±0.5° (QA-CAM-07); the shake has no roll term. ⟂C8

### 1.6 Framing coordinates and the letterbox

Framing uses 323's picture coordinates (u, v): u runs 0 → 1 across the full width, v runs 0 → 1 down the letterboxed picture (the middle 80 % of the screen). NDC is x = 2u − 1, y = 0.8 − 1.6v. QA-CAM-05's box (|x| ≤ 0.90, |y| ≤ 0.70) is u ∈ [0.05, 0.95], v ∈ [0.0625, 0.9375]. The letterboxed picture's vertical angle is 2·atan(0.8·tan(vFOV/2)); at vFOV 50 the picture spans 40.9°, not 50°.

**Subtitles.** C5 decides whether a voice line plays (brief §1.2 rule 8). If one plays, the box tightens to v ≤ 0.906 while it shows. The only witnesses below 0.906 at their key frames are feet and the kneeling opponent's torso in S10a/S11, which are not judged. ⟂C5

### 1.7 Aspect

Roblox fixes the vertical FOV, so hFOV = 2·atan(tan(vFOV/2)·aspect): 4:3 loses width; 21:9 and a 19.5:9 phone in landscape gain it. Every key frame was projected at all four aspects (section 3.15 gives the tightest margin per frame). A 4:3 crop is fixed by re-staging deeper or re-aiming, never by widening (323 ledger L01-0076). The corridor is only 16 studs wide, so the 21:9 view of a lateral shot shows more wall, not more void: no aspect exposes an unfinished edge.

### 1.8 Clearance method and the real camera-safe volume

**The law** (QA-CAM-04): a lens sphere 0.6 studs from the set and 0.5 from any actor part.

**The brief's camera-safe volume (x ±7.4, y 0.4–13.4) is not 0.6 from the parts.** Measured against the v120 hall in H:

| Part | Where (H) | What it costs the lens |
|---|---|---|
| Ribs | inner face x ±7.445, y 0–11.8, every 4 z from −34 (±0.3) | lateral lens \|x\| ≤ 6.84 |
| Wall greebles (random) | inner face up to x ±7.62, y 1.1–9.9 | covered by the rib limit |
| Rails / kick plates / conduits | x ±7.7, y 4.2 / 0–1.3 / 1.5 | covered |
| Pipes | x ±7.38 inner, y 10.9–11.7 | \|x\| ≤ 6.78 above y 10.3 |
| Bevels and rib bevels (38°) | reach in to x ±6.1 at y 12–14.2 | \|x\| ≤ 5.5 above y 11.4 |
| Crossbeams | x ±6.2, **y 13.5–14.0** (not 13.25), every rib z | y ≤ 12.9 |
| Ceiling trough | x ±2.7, bottom y 13.65 | y ≤ 13.05 |
| Light panels | x ±2.1, y 13.57–13.69, z −32 … 40 | y ≤ 12.97 |
| Lamp housings | x ±7.7 inner, y 9.8–10.6, at E1–E8 | covered |
| **Bulkhead pillars** | x ±7.1 … 8.0, **z 16.6–17.8**, full height | \|x\| ≤ 6.5 within z 16.0–18.4 |
| **Bulkhead header** | full width, **y 12.9–14.0**, z 16.6–17.8 | y ≤ 12.3 within z 16.0–18.4 |
| **Console + top** | x −8.0 … −6.4, y 0–5.45, z 18.3–21.1 | on −x: x ≥ −5.8 or y ≥ 6.05 within z 17.7–21.7 |
| Door jambs / lintel | z 43.0–44.8; jambs \|x\| ≥ 4.4; lintel y ≥ 10.5 | z ≤ 42.4 |
| Door leaves (jammed, 0.3 crack each) | z 44.0–44.8, y 0–10.6 | z ≤ 43.4 inside the opening |
| Beacon | (0, 9.7–10.5, 42.6–43.2) | irrelevant below y 9 |
| Crate C1 | x −6.5 … −4.1, y 0–2.6, z 30–32 | 0.6 around it |
| Crate C2 | x 4.1 … 6.5, y 0–2.4, z 25–27 | 0.6 around it |

The working volume this chapter uses is therefore **|x| ≤ 6.8 (≤ 6.5 at the bulkhead, ≥ −5.8 beside the console below y 6), y 0.6–12.9 (≤ 12.3 at the bulkhead), z −35 … 42.4**. Every lens in section 3 is at least 1.0 stud from the set; the tightest are S08's clash lens (1.00 from the floor and from the −x bulkhead pillar) and S05's dolly (1.26 from the −x ribs). Section 5 lists all of them.

**Nothing queries the set at runtime.** The hall's parts are `CanQuery = false` (the v120 `part()` builder sets it), and 323's raycast oracle failed against box hulls anyway (06 Build log: QA-CAM-04 "not run, oracle failed"). Every clearance here is baked into section 7. Phase C confirms with QA-CAM-04's swept sphere against the stage's part list read in Edit (the parts are boxes, so the probe can be exact) with this model as the fallback oracle. **When a lens fails**, Phase C slides it along its view axis to the nearest clear point, keeping aim and FOV, writes the new key into section 7 and logs before and after (323 rule, ledger L06-0210). No per-frame solver moves the camera. ⟂C8

**Actor clearance** uses capsules: Vader five spheres of radius 1.05·sV up his column, the opponent's torso, head and feet at radius 1.0·sF, each trooper's torso (1.1) and head (0.7). Minimum lens-to-surface: 1.2 (S11, to T1 kneeling behind C1), then 1.8 (S10a, to the lying opponent's feet). At sF 2.0 S10a fails (0.27) without its scale rule; with it (section 3, S10a) it is 0.94.

### 1.9 Body assumptions the framing rests on (hand-offs)

The nominal bodies are the brief's, made physical where the brief leaves a choice. Each is a ⟂ that reconciliation replaces with C2's and C3's solved data; sections 3 and 4.5 give the re-solve rules.

| Item | Value used (H; τ) | Owner |
|---|---|---|
| Vader root and height | x 0, root y 3·sV, helmet centre root + 1.6·sV, sV = 1 | ⟂C2 ⟂C7 |
| First walk | z 2.0 → 11.5 over τ 6.55–10.05, trapezoid velocity, 2.7 studs/s cruise | ⟂C2 |
| Step to VB | z 11.5 → 13.4 over 10.75–11.25 | ⟂C2 |
| Second walk | z 13.4 → 26.9 over 15.10–18.45 (5 steps, 2.7 studs each) | ⟂C2 |
| Left palm | low (1.0, 2.0, z + 0.2); V_PIN (0.8, 5.6, z + 1.2) from 10.45; V_PUSH (0.5, 3.9, z + 2.4) at 11.80; V_CATCH **(0.7, 3.9, z + 2.0)** from τ 13.35 (real 14.05), rising from τ 13.08 (real 13.70) | ⟂C2 |
| Blade, ignition (V_IGNITE) | hilt (−0.9, 2.2, 2.7), direction (−0.55, −0.45, 0.70) normalised: forward, down and **out to his right** (−x), length 4.0, grows over 4.30–4.48 | ⟂C2 |
| Blade, guard and catch (V_GUARD_HIGH / V_CATCH) | from τ 12.9: hilt (−0.8, 4.3, z + 0.6), direction (0.2, −0.75, 0.63): **a descending diagonal from his right shoulder to the floor between them**, tip at (0.0, 1.3, 16.5) at the catch | ⟂C2 |
| Blade, wind-up and stroke | V_WINDUP hilt (−0.4, 6.2, z − 0.1), blade back over the head and **tilted 20° to his right** (−0.35, 0.5, −0.79); stroke τ 18.43–18.55; V_STROKE_END low across | ⟂C2 |
| Opponent | TG0 (0.6, 3, 39); charge to (0.4, 3, 33.5) by 12.75; ballistic in τ (gCine 60) to **KC (0.3, 3.2, 18.6)** at τ 13.35; torso = root + (0, 0.2, 0) in the leap; head root + (0, 1.0, −0.9); **striking fist cocked at shoulder height, root + (0.5, 1.2, 0.6)**; feet trailing root + (0, −0.9, 2.3) | ⟂C3 |
| KC at other scales | (0.3, 3.2·sF, 18.6 + 1.5·(sF − 1)) | ⟂C3 |
| Throw and after | KC → TL (0.6, 1.0, 30.0) by τ 14.25, skid to 31.0 by 14.60; kneel 15.45–16.15 to root y 2.2; collapse τ 18.62–19.28 to (0.6, 0.9, 31.6) | ⟂C3 |
| Troopers | brief §4.3 positions; T3 lifted 10.30–10.55 to torso (−2.4, 13.15, 15.5), dropped from 12.20; T4/T5 pushed from 11.80 to their wall marks, lying by about 12.6; T2 drops at 8.05 | ⟂C3 |

## 2. Screen direction

### 2.1 The law and how C8 measures it

Brief §4.1 and QA-CAM-06: on every lateral shot Vader travels screen left → right, the defenders' fire and the opponent's charge travel right → left, the throw travels left → right, and no lateral lens sits on the +x half. A lens on the −x side looking +x has screen-right = +z, so his +z advance goes right. The 180° line is the corridor axis x = 0.

Every lens from S03 to S11 is on the −x half (x between −1.20 and −6.30). The only +x lenses are S01 (x 1.95) and S12 (x 2.40), both axis shots the brief allows; S02 (x −1.2) and S10a (x −1.3) are also axis shots and sit on −x anyway.

C1 proposes the Battle Beast measurement (⟂C8): per frame at 60 Hz, for each actor whose root projects inside the picture and whose horizontal speed is ≥ 2 studs/s in τ, s = dot(v_horizontal, camera.RightVector)/|v_horizontal|. A screen-velocity test would fail a camera that tracks its subject; the camera-relative test does not.

| Shot | Tag | Vader s (min) | Opponent s | Note |
|---|---|---|---|---|
| S04 | minusX | +0.20 | — | near-axis behind the defenders, yawed 12° to +x; passes ≥ +0.15 |
| S05 | minusX | **+0.99** | — | the lateral dolly |
| S06 | minusX | not measurable | — | his root is below the frame; he walks away up the frame |
| S07 | minusX | (static) | **−0.41** (max) | the charge, far background, reads right → left |
| S08 | minusX | (static) | **−0.31** (max) | the leap, right → left until the catch |
| S09 | minusX | (static) | **+1.00** | the throw, left → right |
| S10a, S10b | neutral | +0.08, +0.25 | — | axis shots (S10b see conflict 3) |
| S11 | minusX | +0.50 | — | his last step, left → right |

The planning model finds no violating frame. The opponent's sign flips at the throw (14.65): before it they travel right → left (the attacker), after it left → right with his force, which is the brief's own law ("the throw travels left → right").

### 2.2 Overhead map (H; +x to the right, +z up the page; not to scale)

```text
 +z
  ^   z 53  vestibule (lit cold white)
  |   z 44.0-44.8  DOOR LEAVES (0.3 crack each side -> the spill)      jambs |x|>=4.4, lintel y>=10.5
  |   z 42.3  S01 lens (1.95,4.35)->(1.75,4.45,41.6) looks -z, over the opponent's right shoulder [axis]
  |   z 40.4  S12 lens (2.40,1.60)->(2.15,1.70,39.4) looks -z, the final image [axis]
  |   z 39    TG0 opponent (0.6) at the door, facing -z
  |   z 38    E8 lamp (+x)
  |   z 34.4-34.8 S10a lens (-1.2..-1.3, 2.2->4.0) [axis]   S11 lens (-3.9,3.0,34.8)->(-3.8,2.9,34.4) looks -z/+x
  |   z 35.2  S04 lens (-2.3,3.4)->(-2.1,3.3,34.0) looks -z, yawed to +x (behind the defenders)
  |   z 32.8  T1 kneels (-5.3)   [C1 crate x -6.5..-4.1, z 30-32]
  |   z 31    TL rest: opponent down, kneels at 16.20      E7 lamp (-x) z 30
  |   z 29.3  S10b lens end (-2.5,1.3); start (-2.0,1.5,27.2) looks -z [frontal]
  |   z 27.8  T2 kneels (5.2)    [C2 crate x 4.1..6.5, z 25-27]
  |   z 26.9  VS: the stroke
  |   z 26.5/27  T5 / T4 come to rest after the push
  |   z 22    E6 (+x)
  |   z 21 / 19   T5 (-3.0) / T4 (2.6) standing        [CONSOLE x -8..-6.4, y<=5.45, z 18.3-21.1]
  |   z 19.6  S09 lens end (-4.9,2.5); start (-4.4,2.6,17.2) looks +x then +x/+z
  |   z 18.6  KC: the opponent caught (0.3, 3.2)
  |   z 17.2  BULKHEAD (pillars |x|>=7.1, header y>=12.9)
  |   z 16.2  S08 clash lens (-6.18,1.0) looks +x, up 16, roll -6.8   <- orbit end, az 271.8 r 6.39 about (0.2,3,16)
  |   z 15.5  T3 (-2.4): lifted to the ceiling 10.55, falls 12.20
  |   z 14    E5 (-x)
  |   z 13.4  VB: the push, the catch, the throw (Vader)
  |   z 11.5  VA                   S08 orbit start (-3.9,2.1,11.1) az 219.8, behind his right shoulder
  |   z 9.3   S07 lens (-6.3,2.8,9.0)->(-6.25,2.9,9.3) looks +x/+z, wide
  |   z 7.4-12.4  S06 lens (-2.0,2.0,7.4)->(-2.0,2.1,9.6) looks up/+z;  S05 dolly (-6.2,2.4,7.9)->(-6.2,2.45,12.4) looks +x
  |   z 6.0-6.4  S03 lens (-2.4,3.1)->(-2.2,3.2,6.0), 3/4 front on his right (blade) side
  |   z 2     V0: ignition
  |   z 23.6-24.4 (above, on the axis) S02 lens (-1.2,3.0) looks -z down the lane at V0, 31-32 deg
  |   z -36   EndDark
 -z  ---- x = 0 is the line; every lateral lens is LEFT of it (-x); Vader walks +z = screen right -->
```

### 2.3 Why S01, S02, S10a, S10b and S12 are neutral

- **S01 and S02** look down the corridor from the defenders' side. Vader is not yet moving; the information is depth: the dark lane, the lights dying toward us, the ignition at the far end.
- **S10a** looks back from the fallen opponent: he walks at the lens. **S10b** looks at his front as he comes. The brief describes S10b as "low frontal"; it is therefore an along-axis shot (conflict 3). Its lens stays on −x and his s is +0.25, so it never contradicts the law.
- **S12** is the brief's axis final image. It returns to the door end of S01, which makes the cut a circle: the scene ends where the victim began, now looking at the man who walked the whole hall.

### 2.4 Cut audit

No cut falls on a contact. The nearest are S08 → S09 at 14.10 (three frames after K-01, on the last frame of its hold, so the cut lands as τ resumes) and S11 → S12 at 20.20 (54 frames after K-05). Every cut changes the viewer's question ("Cut when the action changes the viewer's question").

| Cut (t, frame) | The outgoing shot asks… | The incoming shot answers… | Bridge |
|---|---|---|---|
| 0.30, 18 | something is coming (sting on black) | they are waiting for it, at a jammed door, in a dying corridor | sound → picture |
| 3.30, 198 | what is breathing in the dark? (breath1 2.80, the last bank died 2.70) | nothing yet: the same lane from closer, black | gaze down the lane (S01's axis continues) |
| 4.90, 294 | what lit the blade? | the man holding it, close, lit from below | the red light (scale jump on a held subject) |
| 6.40, 384 | his head has turned to them (5.60): what will they do? | they fire | eyeline (head turn → the defenders' line) |
| 8.50, 510 | the fire does not stop him: how? | side-on, the blade turns the bolts without breaking stride | action: his walk continues left → right |
| 10.20, 612 | he arrives at VA; what now? | the left hand rises | the hand (gesture first) |
| 11.40, 684 | one is pinned; two are still firing | the push throws them away | geography widens: we now see all three and the door |
| 12.60, 756 | the opponent charges (12.25) | the leap, slowed | action: the charge continues into S08's depth |
| 14.10, 846 | caught: what will he do with them? | the flick, the throw | the held body (same side, same height) |
| 15.60, 936 | they are down at TL; is it over? | they try to rise; he is coming | the victim's point of view |
| 17.40, 1044 | he is coming | he arrives, filling the frame | push-in on the same axis, scale jump |
| 18.40, 1104 | he is here | the stroke | stillness → release |
| 20.20, 1212 | the stroke landed | the corridor, the result, the dark | the door end again (circle) |

## 3. Shots S00–S12

**How to read this section.** Key tables give real t, τ and the 60 fps frame. Positions are H. "V" is Vader, "TG" the opponent. Framing is (u, v) at 16:9 unless an aspect is named; section 3.15 collects the key frames. Every value that rests on section 1.9 is nominal and carries its re-solve rule.

### S00 — Black (0.00–0.30, frames 0–18)

Black with the letterbox in place; the sting at 0.05. `rig = "black"` parks the lens on S01's first key, so a late fade-up (readiness, up to 1.00 s, brief §9.7) reveals S01 already pushing in.

### S01 — Last Light (0.30–3.30, frames 18–198; τ = t) · withhold · neutral · M1, M2

**Information:** we are with the last defenders at a jammed door; they aim into a dark corridor; the corridor dies bank by bank toward us; something breathes.

| Real t | τ | Frame | Lens (H) | Aim (H point) | vFOV | Roll | Ease (pos / aim / fov) |
|---|---|---|---|---|---|---|---|
| 0.30 | 0.30 | 18 | (1.95, 4.35, 42.30) | (0.30, 5.40, 8.0) | 52 | 0 | — |
| 3.30 | 3.30 | 198 | (1.75, 4.45, 41.60) | (0.20, 4.60, 8.0) | 48 | 0 | smooth / smooth / smooth |

- **Composition.** An over-the-shoulder from behind the opponent's right shoulder (they face −z, so their right is +x). Their head sits at (0.29, 0.48) — the left third, eye level — so the victim recognises themself from the first frame. The defenders T3, T5, T4 stand at u 0.39–0.55 in the mid-ground, T1 kneels at the left edge (u 0.03–0.09), T2 at the right third (u 0.67–0.70). The lane runs to a vanishing point at u 0.50, v 0.50–0.53: exactly where V0 is.
- **Why not the brief's y 3.6.** From (1.6, 3.6, 41.6) the opponent's head (y 4.5, 2.6 studs ahead) is 21° above the axis and leaves the picture's top by 1.5 s of the push (model: v −0.11 at 2.90). The victim's own head must read, so the lens rises 0.75 and backs 0.7. It is still low: it is below the defenders' helmets' sightline down the hall.
- **The push.** 0.73 studs in 3.0 s with `smooth` and the FOV 52 → 48: CAM-PRESSURE begins with sound, before he is seen (brief §6).
- **The dying panels.** Section 4.1 gives the bank-by-bank projection.
- **DOF:** focus at a fixed 20 studs (the defenders), radius 16, far 0.10, near 0.20: the opponent's shoulder, 2–3 studs from the lens, softens slightly; the far dark stays readable.
- **Impulses:** none. The panels die in sound and light, not in the camera.
- **Clearance:** 1.68 to the door leaves at 0.30; 1.84 to the opponent's capsule at 3.30 (sF 1).
- **Aspect:** the tightest witness is the opponent's head at 4:3 (0.127 NDC margin at 2.70). At 21:9 the console and E7 come in at the right and left walls.
- **Target scale.** The lens moves with sF: lens += (0.5, 3.0, 0.6)·(sF − 1) (`scaleBy`, both directions). At sF 2.0 the lens is at (2.45, 7.35, 42.9), 1.1 in front of the door leaves and 1.24 from a 2.0-scale back; the head stays at the left third. ⟂C3 ⟂C7
- **Alternate:** if the bank deaths need to be seen as lamps rather than as light on the defenders (C4's look-dev, G1), raise the aim's first key to y 7.2 (pitch +4.8°): panels to z 20 enter the frame; the opponent's head moves to v 0.58.

### S02 — Ignition (3.30–4.90, frames 198–294; τ = t) · reveal · neutral · M1

**Information:** in the black, at the far end of the lane, a red blade ignites and shows a silhouette: mask, shoulders, cape, haze.

| Real t | τ | Frame | Lens (H) | Aim (H point) | vFOV | Ease |
|---|---|---|---|---|---|---|
| 3.30 | 3.30 | 198 | (−1.20, 3.00, 24.40) | (−0.25, 2.30, 2.0) | 32 | — |
| 4.90 | 4.90 | 294 | (−1.12, 2.96, 23.60) | (−0.25, 2.40, 2.0) | 31 | linear |

- **Lens.** On the defenders' line (between T5 at z 21 and T4 at z 19, both just outside the frame at u −0.23 and 1.22), long: 31–32° vertical, 25° of picture. 22 studs to V0. Brief value kept (−1.2, 3.0, 24) and pushed 0.8 studs.
- **T3 is the foreground anchor:** his silhouette at (0.30, 0.43–0.46), a defender between us and the dark. He is the man who will be pinned 6 s later.
- **The ignition frame** (QA-CAM-11) is in section 4.2: the blade's midpoint lands in the centre third.
- **DOF:** focus Vader's torso, radius 6, far 0.10, near 0.30. T3's back and the near haze soften; the silhouette and the blade are sharp.
- **Pressure:** drift 0.15°, breath 0.4 % (breath2 at 5.60 begins after the cut; breath1's exhale 4.00–5.60 is under the ignition: the camera eases back a hair as the blade lights, then the S03 cut).
- **Impulses:** none. The ignition is the loudest clean event so far (C5) and the camera is completely still for it.
- **Clearance:** 2.96 to the floor; 2.08 to T5's capsule.
- **Aspect:** centred subject; the tightest margin is the helmet at 16:9, 0.21. At 4:3 T3 moves to u 0.23.
- **Alternate:** if C2's V_IGNITE points the blade more toward the lens than (−0.55, −0.45, 0.70), the blade foreshortens into a dot; lower the aim to y 2.0 (the frame rises 1.6 %) and ask C2 for the outward yaw (conflict 5).

### S03 — The Mask (4.90–6.40, frames 294–384; τ = t) · intimidate · minusX · M1, M3

**Information:** who it is. The mask, lit from below by the blade, the haze curling off his shoulders; the head turns to the defenders (5.60).

| Real t | τ | Frame | Lens (H) | Aim | vFOV | Ease (pos / aim / fov) |
|---|---|---|---|---|---|---|
| 4.90 | 4.90 | 294 | (−2.40, 3.10, 6.40) | `mix`(V `blade_mid`, V Head), w 0.30 | 36 | — |
| 5.45 | 5.45 | 327 | path | V Head + off (0, −0.15, 0) | path | — / smooth / — |
| 6.40 | 6.40 | 384 | (−2.20, 3.20, 6.00) | V Head + off (0, −0.10, 0) | 35.3 | smooth / linear / linear |

- **3/4 front on the blade side.** He faces +z; his right (blade) side is −x. The lens is 4.6 studs from the helmet, 1.5 below it, on −x and ahead: the blade's light falls on the side of the mask we see. The 0.55 s tilt (4.90 → 5.45) climbs from the hilt (0.55, 0.43 at the cut) to the mask: blade first, then the face, as the brief asks. The helmet holds at (0.50, 0.45) from 5.45 to the cut: headroom over the mask is about 0.4 of the picture, filled with haze rising off him (FX-AURA-HAZE). ⟂C4
- **The head turn (5.60)** turns the mask from 3/4 toward the lens; the camera does not move with it.
- **DOF:** focus Head, radius 2.5, far 0.25, near 0.15. The far corridor softens into red haze.
- **Pressure:** FOV −1.9 %, push 0.46, drift, breath (breath2 5.60–6.80 coincides with the head turn).
- **Clearance:** 3.10 to the floor; 3.52 to his own capsule. The blade's tip at ignition pose is at (−3.1, 0.4, 5.7), 2.8 below the lens: never in front of it.
- **Aspect:** centred; 4:3 keeps the shoulders; 21:9 adds dark wall.
- **Alternate:** if C2's helmet is larger than 1.3 studs (Vader's double at sV 1.25), multiply the lens offset from the helmet by sV.

### S04 — Fire (6.40–8.50, frames 384–510; τ = t) · resist · minusX · M2

**Information:** they open fire; he walks into it; each bolt is turned aside far down the hall; D3 comes back into C2 and T2 drops.

| Real t | τ | Frame | Lens (H) | Aim | vFOV | Ease |
|---|---|---|---|---|---|---|
| 6.40 | 6.40 | 384 | (−2.30, 3.40, 35.20) | `mix`(V Torso lag 0.10, H (5.0, 2.4, 25.0)), w 0.45 | 50 | — |
| 8.50 | 8.50 | 510 | (−2.10, 3.30, 34.00) | same | 46 | linear |

- **Behind the line.** The lens is behind T5 and T4 and 2.7 studs from C1's inner face, looking down the lane but yawed 12° toward +x so that the composition holds three things at once: Vader small at the left third (helmet (0.42, 0.41) → (0.41, 0.39)), T5 and T4 as silhouettes at u 0.31–0.34 and 0.56, and **C2 with T2 behind it at the right edge** (C2's −z top edge at (0.82, 0.58), T2 at (0.97, 0.66)) where D3's rebound lands at 7.90 and T2 drops at 8.05. The Tantive IV sample at 20.156 s (corridor axis, defenders staggered on both sides) is the model.
- **"He grows in frame step by step"** without the lens moving toward him: the dolly is only 1.2 studs; his steps at 6.70, 7.45, 8.20 bring him 5.3 studs closer (z 2.0 → 7.3) and the FOV narrows 8 %. Measured: his figure grows from 22 % to 29 % of picture height while the lens itself moves only 1.2 studs.
- **The bolts** streak away and left toward him (right → left; ⟂C3 bolt table); D3's rebound comes back toward the lens and right, into C2.
- **DOF:** focus Vader, radius 12, far 0.05, near 0.25: the defenders' shoulders soften; he and the deflection flares (at 26–33 studs) are sharp.
- **Impulses:** {8.05, 0.08, decay 14, dir (1, 0, 0)}: the rebound's spark kick, felt rather than seen.
- **Clearance:** 2.91 to C1; 2.49 to T1's capsule (T1 kneels behind the lens, out of frame).
- **Aspect:** at 4:3 C2's edge leaves the frame (u 1.01); the rebound still reads by its sparks crossing toward the right edge. That is a 4:3 loss the shot accepts rather than widening (L01-0076). At 21:9 C2 and T2 are fully in.
- **Alternate:** if C3 moves T2 forward of C2 or C4 needs the K-02 sparks visible at 4:3, raise the mix weight to 0.55 (Vader moves to u 0.36 at 16:9, C2's edge to u 0.76).

### S05 — Unbroken Stride (8.50–10.20, frames 510–612; τ = t) · resist, side-on · minusX · M3, M4

**Information:** side-on, the walk does not break; two short wrist-led blade moves (D4 9.15, D5 9.55) turn bolts aside; the strobes sweep across him.

| Real t | τ | Frame | Lens (H) | Aim | vFOV | Ease |
|---|---|---|---|---|---|---|
| 8.50 | 8.50 | 510 | (−6.20, 2.40, 7.90) | V Torso, lag 0.04, off (0, 0.35, −1.0) | 50 | — |
| 10.20 | 10.20 | 612 | (−6.20, 2.45, 12.40) | same | 49 | linear |

- **The dolly.** 4.5 studs in 1.7 s (2.65 studs/s), his average pace. A keyed dolly, not a follow on his root: the lens is smooth while his root bobs. 6.2 studs off his right side at waist height. The `off` puts the aim 1 stud ahead of him (+z), so he holds the left of centre (helmet u 0.416) with lead room on the right where the bolts come from.
- **Size:** a medium-wide (helmet at v 0.23, knees at the bottom edge): his torso, both arms, the blade and the bolts' last 4 studs fit. Wrist-led deflections are small (C2), so the shot is wide enough to read them by the blade's angle, not by the arm.
- **Screen direction:** s = +0.99; bolts arrive right → left.
- **The strobes** E2 (x +7.86, z −10) and E4 (+7.86, 6) are on the far wall behind him: each pulse rims his silhouette from behind (section 6).
- **DOF:** focus torso, radius 4, far 0.15. The far wall's panels soften.
- **Clearance:** 1.26 to the −x ribs (z 10 at 9.17), the tightest lateral lens of the cut. 3.83 to T3's capsule ahead.
- **Aspect:** the tightest margin is his helmet at 16:9 (0.17). 4:3 keeps him whole (u 0.39).
- **Alternate:** if C2's walk runs ahead of 2.7 studs/s by more than 10 %, scale the dolly's end z to his τ 10.20 root + 1.0 (keep the lead room).

### S06 — The Pin (10.20–11.40, frames 612–684; τ = t) · demonstrate power · minusX · M4

**Information:** a small gesture, a large consequence: his left hand rises; T3 is torn upward and slammed into the ceiling (10.55); he walks on beneath.

| Real t | τ | Frame | Lens (H) | Aim | vFOV | Ease (pos / aim / fov) |
|---|---|---|---|---|---|---|
| 10.20 | 10.20 | 612 | (−2.00, 2.00, 7.40) | `mix`(V Head, H (−2.4, 6.0, 15.5)), w 0.40 | 64 | — |
| 10.62 | 10.62 | 637 | path | `mix`(V Head, T3 Torso), w 0.55 | path | — / smooth / — |
| 11.40 | 11.40 | 684 | (−2.00, 2.10, 9.60) | `mix`(V Head, T3 Torso), w 0.36 | 62 | linear / smooth / linear |

- **Low behind his right shoulder, looking up.** The brief says "behind Vader's left shoulder"; his left is +x, which would put a lens on the forbidden half, and T3 stands on −x (x −2.4). The lens is therefore behind his **right** shoulder on −x (conflict 1). His raised left hand reads past his helmet; the camera looks the way his hand points.
- **The tilt.** At 10.20 the frame holds his helmet (0.38, 0.44) and T3 standing ahead (0.61, 0.88). The aim key at 10.62 pitches up to 52°: the body leaves the floor (10.30), the frame follows it up, and at the pin (10.55) T3's torso is at (0.55, 0.41) against the ceiling, with Vader's helmet and raised palm at the bottom-left (0.33, 0.80 / 0.79). Gesture and consequence share one picture (Disorder 349.250: the gesturer's head and shoulder in the corner, the threat overhead).
- **He walks on beneath.** His step at 10.95 carries him 1.9 studs forward; the lens dollies 2.2 so the helmet holds at v 0.80–0.86 and T3 drifts up to v 0.29.
- **K-03 geometry (⟂C3).** T3's back cannot be at y 14 at x −2.4: the trough's bottom is 13.65 there, the crossbeams fill y 13.5–14 at z 14 and 18, and the header fills y 12.9–14 at z 16.6–17.8. The free slot is z 14.3–16.6 under the trough (conflict 6).
- **DOF:** off. An up-angle needs the hand and the ceiling both sharp.
- **Impulses:** {10.55, 0.18, decay 9, dir (0, 1, 0)}: the slam into the ceiling kicks up.
- **Clearance:** 2.01 to the floor; 2.61 to his capsule at 10.81 (his step toward the lens's line).
- **Aspect:** the tightest is the helmet at 16:9 (0.137 at 10.55). At 4:3 T3 is at u 0.56.
- **Alternate:** if C3 pins T3 nearer the bulkhead (z ≥ 16.0), lower the 10.62 mix to 0.50 so the header stays above the frame's top.

### S07 — The Push (11.40–12.60, frames 684–756; τ = t) · demonstrate power, then the turn · minusX · M4

**Information:** two still fire; a palm thrust (11.80) throws both away down the hall; far behind them, the last fighter breaks from the door and charges (12.25). The question changes from "can they stop him?" to "who is coming at him?".

| Real t | τ | Frame | Lens (H) | Aim (H point) | vFOV | Ease |
|---|---|---|---|---|---|---|
| 11.40 | 11.40 | 684 | (−6.30, 2.80, 9.00) | (0.6, 3.4, 20.0) | 50 | — |
| 12.60 | 12.60 | 756 | (−6.25, 2.90, 9.30) | (0.4, 3.5, 20.0) | 48 | linear / smooth / linear |

- **Why not the brief's lens near (−6.6, 2.6, 13).** Abeam of VB the lens sees Vader at 6.6 studs and the push's landing marks (T4 (4.6, 27), T5 (−5.0, 26.5)) and the door (z 39) at 51°–83° of yaw from him: a 90° lens at least, and a fish-eyed corridor. Backing 4 studs along the wall to z 9.0 turns the same content into a 3/4 rear-lateral wide at 48–50°: Vader at the left third, the two defenders in the centre, the door and the charge at the right third, all at a natural perspective (conflict 2). The lens is on −x, so the push sends the bodies left → right, with his force.
- **Framing:** at the push (11.80) his helmet (0.24, 0.22), the thrusting palm (0.36, 0.41) projecting ahead of his chest, T4 (0.39, 0.55), T5 (0.68, 0.54), the opponent at the door (0.71, 0.55). At 12.25 T4 and T5 have flown to (0.49, 0.65) and (0.81, 0.67) and the opponent breaks toward us from the right third, right → left (s ≤ −0.41). Gesture, consequence and the next threat are in one frame: no insert is needed.
- **The palm must read from −x (⟂C2).** Seen from his right, V_PUSH's left palm is on the far side of his body; it reads only if it projects at least 1.2 studs ahead of his chest plane (the nominal 2.4 does). The push's distortion wave (C4) travels +z away from him, screen right.
- **T3's drop (12.20)** is behind his silhouette from this lens and softened by the DOF (focus on Vader); S08's first frames show T3 already down. ⟂C3
- **Impulses:** {11.80, 0.22, decay 9, dir (1, 0, 0)}: screen-right, the wave's direction.
- **Clearance:** 1.27 to the −x rib at z 10; 6.19 to the nearest actor.
- **Aspect:** at 4:3 his helmet is at u 0.112 at 12.55 (0.062 NDC margin): the lens is kept nearly static so he does not drift out; at 21:9 E5 (z 14) and the console enter at the left wall.
- **Alternate:** if C3's T4/T5 flights end beyond z 28, move the 12.60 aim to (0.6, 3.5, 21.0).

### S08 — The Clash (12.60–14.10, frames 756–846; τ 12.60–13.35) · the iconic image · minusX · clock real · M1, M4

**Information:** the opponent leaps; time slows; the camera circles from behind Vader's shoulder to his side while the leap hangs; a raised palm stops them dead one blade-length away (K-01, 14.05).

| Real t | τ | Frame | Orbit about H (0.2, 3.0, 16.0), ref world: az / r / h | Lens (H) | Aim | vFOV | Roll | Ease |
|---|---|---|---|---|---|---|---|---|
| 12.60 | 12.6000 | 756 | 219.8° / 6.40 / −0.90 | (−3.90, 2.10, 11.08) | `mix`(V Head, TG Torso), w 0.30 | 60 | 0 | — |
| 13.00 | 12.9400 | 780 | path (226.7°) | (−4.46, 1.95, 11.61) | path | 59.0 | −0.9 | — |
| 13.50 | 13.0400 | 810 | path (257.2°) | (−6.03, 1.31, 14.58) | path | 54.6 | −4.9 | — |
| 13.80 | 13.1125 | 828 | path | path | `mix`(V Head, TG Torso), w 0.32 | path | path | — / linear / — |
| 14.05 | 13.3500 | 843 | **271.8° / 6.387 / −2.00** | **(−6.18, 1.00, 16.20)** | **H (3.394, 3.776, 15.461)** | **52.5** | **−6.8** | smooth (all) |
| 14.10 | 13.3500 | 846 | held | held | held | 52.5 | −6.8 | linear (hold) |

- **The move.** A 52° arc (brief: about 50°) on real t with `smooth`, from over Vader's right shoulder (az 219.8°: behind and to his −x side, looking +z past him at the leap) to his flank (az 271.8°), dropping 1.1 studs as it goes (lens y 2.1 → 1.0) so the last third looks up. The arc's speed peaks at 0.13 studs and 1.1° of azimuth per frame around 13.33, in the middle of the slow window, and lands at zero velocity on 14.05. The opponent covers only 3.5 studs of the leap in the 0.70 s of full slow (13.00–13.70), so the camera visibly outruns time: 323's S06 principle (full-speed camera around a slowed hero), here ending on a composition rather than passing through one.
- **Why behind-then-side.** No lens inside a 16-stud corridor holds Vader (z 13.4) and the leap's first half (z 33.5 → 25) side-on: the yaw spread exceeds 80°. Starting over his shoulder puts both on one depth line (helmet (0.22, 0.26), opponent (0.67, 0.65) at 13.00); as the opponent closes, the arc opens the lateral view and arrives side-on at 14.05. The cape never hides the duel (Disorder 329.125's failure): it is a dark mass at the left edge early, and behind him from about 13.40.
- **The aim** holds a 0.30–0.32 mix from his helmet toward the opponent's torso through the slow window, then hands over to the fixed clash point in the last 0.25 s (`smooth`): 2.55°/frame at worst (13.90).
- **The roll** eases from 0 to −6.8° over the arc. It is the authored Dutch angle that puts a same-height opponent in the upper-right third (section 4.5).
- **The clash frame** is section 4.5.
- **DOF:** focus the opponent's torso (radius 6, far 0.15, near 0.1) through the leap; at 14.05 it racks to Vader's palm (`palm_L`, radius 5, far 0.2, near 0.1, `smooth`). Both bodies are inside the band at the clash.
- **Impulses at the catch:** shake {14.05, 0.30, decay 10, dir (1, 0, 0)}: the stopping force pushes screen right, from the palm toward the opponent; punch {14.05, −0.03, 0.08}: a tightening. The dark ring and the ColorCorrection pulse are C4's; the camera's response is small because the image is the event ("Compose the impact in screen space before adding shock").
- **Clearance:** 1.00 to the floor and to the −x bulkhead pillar (z 16.6) at 14.05; 2.65 to the falling T3's capsule at 13.56.
- **Aspect:** see section 4.5. During the transit, 4:3 loses the opponent's torso at the right edge for 13.42–13.62 (head and fist stay in); this is reported, not judged.
- **Target scale:** `clashByScale` (section 4.5). ⟂C3 ⟂C7
- **Alternate:** if C2/C3's solved witnesses at τ 13.35 differ from section 1.9 by more than 0.6 studs, re-run `clash.py` with the solved witnesses; keep the lens, re-solve yaw, pitch, roll and FOV; write the 14.05/14.10 keys and the scale table; log before and after.

### S09 — Thrown (14.10–15.60, frames 846–936; τ 13.35–14.85) · consequence · minusX · M4

**Information:** the opponent hangs, straining; a flick of the palm (14.65) flings them down the hall; they hit the floor at TL (15.00) and skid to rest (15.35).

| Real t | τ | Frame | Lens (H) | Aim | vFOV | Ease (pos / aim / fov) |
|---|---|---|---|---|---|---|
| 14.10 | 13.35 | 846 | (−4.40, 2.60, 17.20) | `mix`(V `palm_L`, TG Torso), w 0.62 | 44 | — |
| 14.65 | 13.90 | 879 | (−4.40, 2.70, 17.40) | `mix`(V `palm_L`, TG Torso), w 0.66 | 44 | linear / linear / — |
| 15.00 | 14.25 | 900 | path | TG Torso, lag 0.05 | path | — / smooth3 / — |
| 15.35 | 14.60 | 921 | (−4.90, 2.50, 19.60) | H (0.6, 1.4, 30.6) | 50 | out2 / smooth / smooth |
| 15.60 | 14.85 | 936 | (−4.95, 2.45, 19.75) | H (0.4, 2.0, 29.0) | 50 | linear / smooth / — |

- **Closer, at their height.** The lens is 4.9 studs from the suspended opponent, at y 2.6 (their torso is at 3.4): a level, closer variation of the clash side. Their straining body and Vader's palm (0.22, 0.41) share the frame; his helmet is just off the left edge. The image is the hold: the hand and the body it holds.
- **The throw.** At 14.65 the aim switches from the held mix to the flying torso with a 0.05 s lag; the pan peaks at **6.4°/frame at 14.667**, inside QA-CAM-02's 9°/frame allowance for S09 at the hit, and the lens dollies 2.2 studs along the flight. The opponent crosses left → right (s +1.00) and lands at frame centre (0.51, 0.56) at 15.00 with T2 and T4 lying in the background (0.26, 0.55 / 0.23, 0.59): the defenders already beaten, the last one joining them.
- **The settle:** the skid ends on a fixed point beside TL (15.35) with the FOV opened to 50; the last 0.25 s lifts the aim toward the hall he will come from.
- **Impulses:** shake {14.65, 0.28, decay 9, dir (1, 0.15, 0)} (the flick, screen right and up), {15.00, 0.20, decay 10, dir (0, −1, 0)} (the floor); punch {14.65, −0.06, 0.09}. The 14.05 impulse's tail from S08 is still 0.6 % of its peak at 14.10.
- **DOF:** focus the opponent's torso, radius 5, far 0.15: the far door softens.
- **Clearance:** 1.65 to the console at 15.60 (the lens is beside it at z 19.75, x −4.95; the console's inner face is x −6.4); 2.0 to T3 lying.
- **Aspect:** the tightest is the palm at 4:3 at 14.40 (0.076). At 21:9 the console and the bulkhead pillar fill the left edge.
- **Alternate:** if C3's flight is faster than 0.35 s, raise the 15.00 lag to 0.08 (the pan stays under 9°/frame).

### S10a — Inevitable, from the floor (15.60–17.40, frames 936–1044; τ 14.85–16.65) · dread · neutral · M1, M3

**Information:** the opponent tries to rise; down the hall, out of the strobing haze, he walks toward us, breathing.

| Real t | τ | Frame | Lens (H) | Aim | vFOV | Ease (pos / aim / fov) |
|---|---|---|---|---|---|---|
| 15.60 | 14.85 | 936 | (−1.20, 2.20, 34.40) | `mix`(V Head, TG Head), w 0.22 | 38 | — |
| 16.90 | 16.15 | 1014 | (−1.30, 3.90, 34.60) | path | path | smooth / — / — |
| 17.40 | 16.65 | 1044 | (−1.30, 4.00, 34.40) | `mix`(V Head, TG Head), w 0.12 | 36.5 | linear / linear / linear |

- **Over the fallen opponent, rising with them.** The lens starts low behind TL (they lie below the frame: we see the hall and him), and cranes up 1.7 studs while they rise to one knee (16.20–16.90), so their head enters at the bottom right and settles at (0.83, 0.66): an over-the-shoulder that grows out of the floor. Vader holds the centre, helmet (0.49, 0.48 → 0.49), walking at the lens from z 14 to 22.9. 38 → 36.5° and two footfall impulses: his approach is the motion; the camera only rises.
- **Split point (C1's decision):** 17.40, once the opponent is up and he is 11.5 studs away; S10b takes the last two steps.
- **Pressure:** FOV −3.9 %, drift, breath 0.6 % (breath 16.80–18.00 runs across the cut: the inhale starts in S10a, the exhale in S10b, so the sound and the camera carry one breath over the edit).
- **Impulses:** footfalls {16.05, 0.05, decay 14, dir (0, −1, 0)}, {16.80, 0.06, 14, (0, −1, 0)}: weight, not shake.
- **DOF:** focus his helmet, radius 6, far 0.10, near 0.35: the opponent's head and shoulder in the foreground soften.
- **Clearance:** 2.21 to the floor; 1.8 to the lying opponent's capsule (sF 1).
- **Aspect:** the tightest is the opponent's head at 4:3 (0.010 at 16.90): their head touches the right edge of the box at 4:3. Accepted: it is a foreground OTS shape, not a judged witness after 16.90 at 4:3 (C8's window).
- **Target scale:** lens += (0, 0.9, 1.6)·(sF − 1). Without it a lying 2.0-scale opponent's feet reach the lens (0.27 clearance); with it, 0.94. ⟂C3 ⟂C7
- **Alternate:** if C3's kneel is facing −z but displaced to x ≥ 1.2, mirror nothing; move both keys +0.5 in x (still −x).

### S10b — Inevitable, arriving (17.40–18.40, frames 1044–1104; τ 16.65–17.65) · dread at its peak · neutral

**Information:** he arrives: the helmet grows over us; nothing hurries him.

| Real t | τ | Frame | Lens (H) | Aim | vFOV | Ease (pos / aim / fov) |
|---|---|---|---|---|---|---|
| 17.40 | 16.65 | 1044 | (−2.00, 1.50, 27.20) | V Head, lag 0.03, off (0, −0.9, 0) | 54 | — |
| 18.40 | 17.65 | 1104 | (−2.50, 1.30, 29.30) | V Head, lag 0.03, off (0, −0.6, 0) | 51.8 | out2 / linear / linear |

- **Low frontal, retreating slower than he advances.** The lens backs 2.17 studs while he walks 4.0 (z 22.9 → 26.9): his helmet distance closes from 5.7 to 4.8 and the pitch rises from 16° to 24°. The helmet holds at (0.50, 0.38) the whole shot: a stable focal shape (the dossier) while the frame tightens around it. This is CAM-PRESSURE at its strongest: −4.1 % FOV, the lens yielding ground, breath 0.6 %, two footfalls ({17.55, 0.07}, {18.30, 0.09}, decay 14, down).
- **Framing:** helmet to mid-thigh; the blade trails low at his right (hilt (0.44, 0.72)); E1–E5 pulse behind him at both walls (section 6).
- **DOF:** focus the helmet, radius 3, far 0.20: the hall behind him goes to red blur.
- **Clearance:** 1.31 to the floor (y 1.3); 2.06 to T5 lying at (−5.0, 26.5).
- **Aspect:** centred; the tightest margin is 0.255.
- **Alternate:** if C2's second walk ends short of z 26.5 at τ 17.65, shift both keys by the same Δz.

### S11 — The Stroke (18.40–20.20, frames 1104–1212; τ 17.65–19.3833) · the result · minusX · clock τ

**Information:** the opponent raises a guard; he lifts the blade two-handed overhead (a held, readable wind-up), and the stroke falls in 7 frames onto the guard and chest (K-05 = DamageAt 19.30); they collapse.

| Real t | τ | Frame | Lens (H) | Aim (H point) | vFOV | Ease |
|---|---|---|---|---|---|---|
| 18.40 | 17.65 | 1104 | (−3.90, 3.00, 34.80) | (0.3, 3.6, 27.6) | 60 | — |
| 19.18 | 18.43 | 1151 | path | (0.3, 3.9, 27.4) | 60 | — / linear |
| 19.30 (hold to 19.3667) | 18.55 | 1158–1162 | (−3.80, 2.90, 34.40) | (0.3, 3.3, 27.8) | 60 (punch −7 %) | out2 / out2 |
| 20.20 | 19.3833 | 1212 | (−3.90, 3.00, 34.70) | (0.3, 2.9, 28.0) | 60 | smooth / smooth |

- **Why this lens.** A medium-wide that holds both full bodies and the blade overhead needs about 9 studs of distance and a 60° lens; abeam on −x the wall allows 6.8, and the console blocks z 18.3–21.1 (conflict 4). The lens therefore stands behind the kneeling opponent's right shoulder on −x (3.9 studs off the axis, 8.6 studs from Vader): Vader 3/4 frontal at the centre, the opponent's head and guard at the right third, their back to us. The law holds: Vader is left of them on screen and his last step reads left → right (s +0.50).
- **The wind-up reads.** At 19.10 the hilt is above his helmet (0.45, 0.22) and the tip back over his head (0.33, 0.10), inside the box (0.038 margin at 16:9). This depends on C2 tilting V_WINDUP's blade about 20° to his right; straight back, it foreshortens to a stub from this lens (section 1.9; conflict 5).
- **The stroke** is section 4.6: the τ clock holds the frame through the hit-stop while the shake runs on real t.
- **Impulses:** shake {19.30, 0.55, decay 8, dir (0.35, −0.94, 0)}: down and slightly right, along the blade's fall; punch τ {18.55, −0.07, 0.083}. The aim drops 0.6 in the out2 into the hit and 0.4 more over the collapse, so the frame settles with them. QA-CAM-02: 1.05°/frame at worst.
- **The collapse** (19.37–20.10) leaves their torso at v 0.91 at 19.90: they go down out of the frame's lower right while he stays (helmet (0.45, 0.30)).
- **DOF:** focus the aim point (beside him), radius 6, far 0.12: both bodies sharp.
- **Clearance:** 2.44 to C1; 1.2 to T1 (kneeling behind C1, out of frame left-behind). If C3 keeps T1 up at (−5.3, 32.8), the lens stays clear; if T1 is moved within 1.5 of (−3.9, 34.8), move S11's lens +0.6 in x.
- **Aspect:** the tightest is the tip at the wind-up at 16:9 (0.038) and the blade tip at 4:3 at the hit (0.139). At 21:9 T1 and C1 enter at the left edge.
- **Alternate:** if C2 cannot tilt the wind-up, lift every lens key 0.8 and pitch the aim 3° down (the tip's foreshortening shrinks by a third) or accept the stub.

### S12 — The Hallway (20.20–25.00, frames 1212–1500; τ 19.3833–24.1833) · the final image · neutral · M1

**Information:** what happened, as one image: he stands over the fallen opponent in the strobing red haze; the defenders lie at the sides; the blade goes out; the dark comes back.

| Real t | τ | Frame | Lens (H) | Aim (H point) | vFOV | Ease |
|---|---|---|---|---|---|---|
| 20.20 | 19.3833 | 1212 | (2.40, 1.60, 40.40) | (0.30, 3.20, 26.4) | 50 | — |
| 25.00 | 24.1833 | 1500 | (2.15, 1.70, 39.40) | (0.25, 3.40, 26.6) | 48 | out2 (all) |

- **Low and wide from near the door** (brief value kept): the same end of the hall the victim stood at in S01. 13.6 studs from him, 1.6 high, looking 6.7° up: the corridor's ribs converge on him; he stands at the centre (helmet (0.48, 0.36)); the opponent lies across the foreground under him (0.47, 0.78), their body over his feet's line (the victor over the fallen, without showing anything but a shape); T5 lies at the left (0.28, 0.74), T2 and T4 at the right behind C2 (0.75, 0.74).
- **The strobes behind him.** E1 (z −18) sits directly behind his torso (0.48, 0.48), E3 (z −2) beside his helmet (0.44, 0.40), E2/E4/E5 alternate at the walls (0.67, 0.44 / 0.70, 0.32 / 0.36, 0.25): every pulse outlines his silhouette from behind, and the last pulse (23.60) is the last image of him. The Tantive IV samples at 77.743 and 83.502 s (a dark figure centred in a haze-filled corridor, bodies at both sides) are the reference frame.
- **The move.** A 1.03-stud push and 4 % narrowing on a 4.8 s `out2`: the lens is still moving under the cover (24.30 → black 24.60), so control returns from a camera that was never frozen. Breath dolly on 20.60 and 22.40; drift.
- **DOF:** focus his torso, radius 7, far 0.15, near 0.10: the haze beyond him softens, the opponent in front stays readable.
- **Impulses:** none. The stroke's 19.30 impulse is below 0.01 % by 20.20.
- **Clearance:** 1.60 to the floor; 2.6 to the door panel; 5.13 to the opponent.
- **Aspect:** the tightest is his feet at 16:9 (0.062 at 23.60). 4:3 and wider keep the symmetric corridor.
- **Exit:** cover 24.30 → black 24.60 → restore under black → fade up to gameplay by 25.00 (brief §8.3); the player returns to the arena, so the black hand-off is the honest one.
- **Alternate:** if C3's collapse puts the opponent at z ≥ 32, their body covers his knees from this lens; raise both keys 0.5.

### 3.15 Framing at the key frames (16:9 picture coordinates)

"Min" is the tightest margin of the listed witnesses to QA-CAM-05's box across 16:9, 4:3, 21:9 and 19.5:9 (NDC-equivalent picture units; negative = outside), with the witness and aspect that sets it.

| Real t | Frame | τ | Shot | Witnesses (u, v) | Min |
|---|---|---|---|---|---|
| 0.90 | 54 | 0.9000 | S01 | TG head (0.294, 0.482); T3 (0.434, 0.602); T5 (0.394, 0.619); T4 (0.544, 0.613) | 0.175 TG head 4:3 |
| 2.70 | 162 | 2.7000 | S01 | TG head (0.258, 0.479); T5 (0.385, 0.605); T4 (0.552, 0.598) | 0.127 TG head 4:3 |
| 4.30 | 258 | 4.3000 | S02 | V helmet (0.511, 0.272); hilt (0.471, 0.519) | 0.210 |
| 4.48 | 269 | 4.4800 | S02 | V helmet (0.512, 0.271); hilt (0.470, 0.521); tip (0.350, 0.755); **blade mid (0.415, 0.629)**; T3 (0.304, 0.430) | 0.182 tip |
| 5.60 | 336 | 5.6000 | S03 | V helmet (0.500, 0.447) (hilt below the frame by design) | — |
| 6.95 | 417 | 6.9500 | S04 | V helmet (0.419, 0.408); T5 (0.339, 0.499); T4 (0.560, 0.492) | 0.235 |
| 7.90 | 474 | 7.9000 | S04 | V helmet (0.409, 0.395); C2 −z top edge (0.818, 0.583); T2 (0.968, 0.661) | C2/T2 cut at 4:3 (accepted) |
| 9.15 | 549 | 9.1500 | S05 | V helmet (0.416, 0.236); torso (0.413, 0.574); hilt (0.465, 0.734) | 0.173 helmet |
| 10.55 | 633 | 10.5500 | S06 | V helmet (0.334, 0.800); palm (0.329, 0.785); T3 (0.545, 0.410) | 0.137 helmet |
| 11.80 | 708 | 11.8000 | S07 | V helmet (0.236, 0.220); palm (0.356, 0.406); T4 (0.394, 0.545); T5 (0.684, 0.543); TG (0.713, 0.554) | 0.079 helmet 4:3 |
| 12.25 | 735 | 12.2500 | S07 | V helmet (0.218, 0.219); T4 (0.489, 0.647); T5 (0.807, 0.673); TG (0.713, 0.561) | 0.074 helmet 4:3 |
| 13.00 | 780 | 12.9400 | S08 | V helmet (0.221, 0.256); TG torso (0.674, 0.652); TG head (0.662, 0.590) | 0.078 helmet 4:3 |
| 13.50 | 810 | 13.0400 | S08 | V helmet (0.164, 0.462); TG torso (0.871, 0.542); TG head (0.828, 0.458) | −0.044 TG torso 4:3 (transit, reported) |
| **14.05** | **843** | **13.3500** | **S08** | **V helmet (0.300, 0.251); palm (0.472, 0.360); TG torso (0.739, 0.330); TG head (0.649, 0.221); fist (0.757, 0.191); hilt (0.321, 0.213); tip (0.591, 0.778); blade mid (0.453, 0.490)** | **0.108 fist 4:3** |
| 14.40 | 864 | 13.6500 | S09 | palm (0.220, 0.414); TG torso (0.667, 0.552); TG head (0.536, 0.300) | 0.076 palm 4:3 |
| 15.00 | 900 | 14.2500 | S09 | TG torso (0.510, 0.556); T2 (0.260, 0.549); T4 (0.231, 0.594) | 0.091 T4 4:3 |
| 16.90 | 1014 | 16.1500 | S10a | V helmet (0.487, 0.493); TG head (0.830, 0.664) | 0.010 TG head 4:3 |
| 17.90 | 1074 | 17.1500 | S10b | V helmet (0.503, 0.381); torso (0.503, 0.629) | 0.308 |
| 18.38 | 1103 | 17.6300 | S10b | V helmet (0.505, 0.385); torso (0.505, 0.682) | 0.255 |
| 19.10 | 1146 | 18.3500 | S11 | V helmet (0.468, 0.414); hilt (0.446, 0.215); tip (0.332, 0.100); TG head (0.678, 0.468) | 0.038 tip |
| **19.30** | **1158** | **18.5500** | **S11** | **V helmet (0.458, 0.338); hilt (0.479, 0.438); blade mid (0.575, 0.538); tip (0.733, 0.702); TG torso (0.683, 0.703); TG head (0.665, 0.396)** | **0.139 tip 4:3** |
| 19.90 | 1194 | 19.0833 | S11 | V helmet (0.454, 0.299); TG head (0.604, 0.826); TG torso (0.709, 0.907) | 0.030 TG torso |
| 21.00 | 1260 | 20.1833 | S12 | V helmet (0.484, 0.363); feet (0.484, 0.831); TG (0.468, 0.779); T2 (0.752, 0.738); T5 (0.276, 0.740) | 0.107 feet |
| 23.60 | 1416 | 22.7833 | S12 | V helmet (0.486, 0.366); feet (0.485, 0.875); TG (0.468, 0.825) | 0.062 feet |

## 4. The signature moves in depth

### 4.1 S01: the panels dying toward the lens

The light panels sit at z −32 … 40 every 4 (19 of them), y 13.63, 2.1 either side of the axis. C4 owns the bank programme; the nominal split used here is five banks of 4/4/4/4/3 panels from the far end: bank 1 (z −32 … −20) at 1.10, bank 2 (−16 … −4) at 1.50, bank 3 (0 … 12) at 1.90, bank 4 (16 … 28) at 2.30, bank 5 (32 … 40) at 2.70. ⟂C4

Projected from S01's lens (picture v; the frame's top edge is v 0.0625):

| Bank (time) | Panels (z) | Distance from the lens | v at its death | In frame? |
|---|---|---|---|---|
| 1 (1.10) | −32 … −20 | 62–74 | 0.37–0.34 | yes, at the vanishing point, just above the far dark where he stands |
| 2 (1.50) | −16 … −4 | 46–58 | 0.32–0.27 | yes |
| 3 (1.90) | 0 … 12 | 30–42 | 0.23–0.11 | yes, climbing the frame |
| 4 (2.30) | 16 … 28 | 14–26 | z 16 at 0.02; the rest above the frame | the first panel only |
| 5 (2.70) | 32 … 40 | 2–10 | above the frame | no |

So the dying reads in image and in light: banks 1–3 are a line of dark climbing the picture from the vanishing point (1.10–1.90); banks 4–5 die above the frame and read as their light leaving the defenders' helmets and the victim's shoulder (each SurfaceLight has range 18), the last at 2.70. Red strobes take over at 2.50 and breath1 (2.80) is heard in a frame lit only red. C4 should keep v120's 0.25 s flicker before each death so the in-frame banks read as events. ⟂C4

### 4.2 S02: the ignition frame (QA-CAM-11)

**What QA-CAM-11 demands (4.30–4.50):** the blade's screen position in the centre third; its brightness the frame's maximum.

**The geometry.** The lens is on the defenders' line, 21.8 studs from V0 at a 31.4° lens (25.1° of picture): Vader's full figure is about half the picture height, centred (helmet (0.51, 0.27), feet (0.51, 0.77)). The blade grows from the hilt (0.47, 0.52) over 4.30–4.48. Its midpoint travels from (0.47, 0.52) to **(0.415, 0.629)** and stays there: u 0.333–0.667 and v 0.333–0.667 throughout the window, with the tip at (0.35, 0.76) at full length.

**Why the blade must point out to his right.** Straight down-forward (the brief's V_IGNITE) the blade runs down his own centre line toward this lens: in the model its midpoint lands at (0.44, 0.73), outside the centre third, and the blade hides against his legs. Yawed about 40° to his right (−x) it draws a clear diagonal down-left of his body with its midpoint inside the centre third. ⟂C2 (conflict 5)

**Brightness:** nothing else bright is in this frame (EndDark beyond him, the door spill behind the lens, E1–E3 above the top edge), so C4's blade is the maximum by construction. ⟂C4

**Proposed probe (⟂C8):** for every frame 258–270 at 16:9 and 4:3, project `blade_mid` and assert 1/3 ≤ u ≤ 2/3 and 1/3 ≤ v ≤ 2/3; then C4's luminance check on the still.

### 4.3 S03, S05 and S06: the mask, the stride, the up-angle

**S03** is the cut's only face. The lens is on his blade side, 1.5 studs below the helmet: the blade is the key light from below, so the mask's lower planes catch red and its upper planes fall into black, with C4's strobe rim on the edge. The tilt starts on the light source (`blade_mid`) and ends on what it lights; the head turn at 5.60 happens in a still frame (the dossier's "framing instead of extra movement"). At 3/4 the dome and the helmet's flare read against the haze; frontal, black on black would lose the edge.

**S05** keeps his pace: a faster dolly would make him look slow, a static lens would let him walk out; a smooth dolly at his average pace makes him the constant and the hall the thing that moves. D4 and D5 fall inside one framing. **S06** inverts the scale: the ceiling becomes the subject and he is a helmet and a hand at the bottom of the frame, so the gesture-to-consequence line runs up the picture. The pin is the first time the camera looks up; S08 is the second, and lower.

### 4.5 S08: the slow-motion orbit and the clash frame (QA-CAM-10)

**What QA-CAM-10 demands (14.05):** the opponent's torso in the upper-right third; Vader's palm and helmet in the left half; the blade visible between them; nothing occluding the palm.

**Why it needs a solve.** At the catch the opponent's torso (y 3.4) is lower than Vader's helmet (y 4.6), 5.2 studs ahead of him. A level lens would put them side by side at the same height. Three things lift the opponent into the upper third: (1) a low lens (y 1.0) looking up 16°, slightly nearer the opponent than Vader (7.3 vs 7.7 studs to the witnesses), so perspective raises them; (2) an authored roll of −6.8°, which lifts the right of the picture; (3) the opponent's own pose: the leap pitches their torso forward and up.

**The solve** (`clash.py`): Nelder–Mead over lens position, yaw, pitch, roll and vFOV toward torso (0.75, 0.24), helmet (0.30, 0.45), palm (0.44, 0.42) and `blade_mid` (0.47, 0.62), penalising witnesses outside the box, the strict thirds, the blade within 0.06 of the palm on screen, set clearance < 1.0, witnesses nearer than 2.0, a +x lens, a lens above y 3.0 or pitched below 5°, and a lens ahead of z 16.2; 24 restarts. Result: lens **(−6.184, 1.000, 16.201)**, yaw 94.4°, pitch **16.1°**, roll **−6.81°**, vFOV **52.47**; the fixed aim (10 studs along the look) is **H (3.394, 3.776, 15.461)**.

| Measure at 14.05 (sF 1) | 16:9 | 4:3 | 21:9 | 19.5:9 |
|---|---|---|---|---|
| Opponent torso | (0.739, 0.330) | (0.819, 0.329) | (0.682, 0.329) | (0.696, 0.329) |
| Opponent head / fist | (0.649, 0.221) / (0.757, 0.191) | (0.699, 0.221) / (0.843, 0.191) | (0.614, 0.221) / (0.696, 0.191) | — |
| Vader helmet | (0.300, 0.251) | (0.233, 0.251) | (0.348, 0.251) | (0.336, 0.251) |
| Palm | (0.472, 0.360) | (0.462, 0.360) | (0.478, 0.360) | (0.477, 0.360) |
| Blade hilt → tip | (0.321, 0.213) → (0.591, 0.778) | | | |
| Palm to blade (screen) | 0.073 | | | |
| Opponent feet | (0.977, 0.465): the trailing legs leave the right edge | (1.136): out | (0.863) | (0.891) |

The composition: Vader lower-left (his helmet on the left third, the palm reaching to just left of centre), the opponent suspended upper-right, the blade a red diagonal from above his right shoulder down through the centre to the floor between them, passing 0.073 below-left of the palm and never across it, its light falling on the floor under the suspended body. The trailing legs crop at the right edge at 16:9: the torso, head and fist are the information; the cut legs add to the sense of a body flung at him and stopped.

**How the orbit arrives.** The orbit's last key is this lens (az 271.8°, r 6.387, h −2.0 about (0.2, 3.0, 16.0)); the aim's last key is this point; FOV and roll land on these values, all with `smooth`, all at 14.05. During the K-01 hold the camera is exactly still on the solved frame.

**The QA-CAM-10 probe (proposed to C8):** at 16:9 and 4:3, frames 843–845: torso u ≥ 2/3 and v ≤ 1/3 (16:9: 0.739/0.330; 4:3: 0.819/0.329); helmet and palm u < 0.5; `blade_mid` inside the triangle helmet–palm–torso expanded by 0.1, and the hilt-to-tip segment at least 0.04 from the palm on screen; no Vader or blade part between the lens and `palm_L` (ray test against the actors' parts). 21:9 and 19.5:9 are reported, not judged: the torso sits at u 0.68–0.70 there, inside the band but with no margin. ⟂C8

**Target scale (`clashByScale`).** The lens path is fixed; the 14.05/14.10 aim, roll and FOV are taken from this table by sF (linear between rows, clamped to the ends; above 2.0 the 2.0 row is used and the result reported, 323's known limit). Each row was re-solved with the lens fixed and C3's assumed KC(sF) = (0.3, 3.2·sF, 18.6 + 1.5·(sF − 1)). ⟂C3 ⟂C7

| sF | Aim (H) | Roll | vFOV | Opponent torso (16:9) | Helmet | Palm |
|---|---|---|---|---|---|---|
| 0.8 | (3.512, 3.113, 14.968) | −9.85 | 52.36 | (0.750, 0.327) | (0.312, 0.182) | (0.488, 0.265) |
| 1.0 | (3.394, 3.776, 15.461) | −6.80 | 52.50 | (0.739, 0.330) | (0.300, 0.251) | (0.472, 0.360) |
| 1.3 | (3.220, 4.402, 16.165) | −3.35 | 53.20 | (0.718, 0.297) | (0.273, 0.303) | (0.440, 0.443) |
| 1.6 | (3.043, 4.828, 16.666) | −1.11 | 54.75 | (0.704, 0.251) | (0.256, 0.334) | (0.416, 0.493) |
| 2.0 | (2.809, 5.287, 17.065) | +1.47 | 58.89 | (0.691, 0.215) | (0.256, 0.369) | (0.401, 0.537) |

A larger opponent is higher, so less roll is needed and the lens widens instead. At 2.0 the head reaches v 0.043 (cropped 0.02 at the top; reported).

**Re-solve rule.** If C2/C3's witnesses at τ 13.35 move more than 0.6 studs from section 1.9, re-run `clash.py` with them (lens fixed, then lens free if the residual exceeds 0.02), rewrite the 14.05/14.10 keys and the scale table, log before and after.

### 4.6 S11: the stroke

The wind-up (0.73 s) plays in a still frame; the aim creeps up 0.3 with the raised blade, then drops 0.6 into the hit on `out2`, so the camera leans into the stroke for its last 7 frames. At 8.6 studs and 60° the arc crosses about 0.4 of the picture: readable in 7 frames. At 19.30 hands, blade and chest form one diagonal with nothing between the lens and the contact. On the τ clock the lens, aim and −7 % punch hold through frames 1158–1161 while the real-t shake jolts the frozen image: the hit-stop. This lens faces the opponent's back, so it is the view in which a blade exiting the far side would show: C8 still-frames 19.27–19.40 here (QA-ANI-12, QA-VFX-07).

### 4.7 S12: the final image and the deactivation into black

Designed first and earned by everything before it: S01 looked from the door into a dark hall full of defenders; S12 looks from the same door at the same hall, the defenders down at its sides, the victim at our feet, and him where they aimed. It is symmetric, still and 4.8 s long, and only light changes inside it: the breaths (20.60, 22.40), the blade going out (22.80–22.95), the last strobe outlining him from behind (23.60, E1 and E3). The cover at 24.30 falls on a frame that is already nearly black, and the lens is still moving under it.

## 5. Lens table

vFOV is Roblox's vertical field of view; hFOV is at 16:9; "Picture" is the letterboxed vertical angle. Subject distances are lens to witness at the key moment (sV = sF = 1). Steps are the planning model's 60 Hz maxima (path only, shake excluded); clearances are the 240 Hz swept minima.

| Shot | vFOV | hFOV 16:9 | Picture | Key subject, distance | Pitch | Aim °/frame | Pos studs/frame | Set clearance | Actor clearance |
|---|---|---|---|---|---|---|---|---|---|
| S01 | 52 → 48 | 81.9 → 76.7 | 42.6 → 39.2 | TG head 3.4; V0 40 | +1.7 … +0.3 | 0.02 | 0.008 | 1.68 door leaf | 1.84 TG |
| S02 | 32 → 31 | 54.0 → 52.5 | 25.8 → 25.0 | V 21.8 | −1.6 | 0.00 | 0.011 | 2.96 floor | 2.08 T5 |
| S03 | 36 → 35.3 | 60.0 → 59.0 | 29.1 → 28.6 | helmet 4.6 | −14.7 … +15.8 | 1.89 | 0.010 | 3.10 floor | 3.52 V |
| S04 | 50 → 46 | 79.3 → 74.1 | 40.9 → 37.5 | V 33 → 27 | −1.7 | 0.02 | 0.012 | 2.91 C1 | 2.49 T1 |
| S05 | 50 → 49 | 79.3 → 78.0 | 40.9 → 40.1 | V 6.3 | +8.5 | 0.40 | 0.044 | 1.26 rib | 3.83 T3 |
| S06 | 64 → 62 | 96.0 → 93.8 | 53.1 → 51.3 | helmet 5.0; T3 11 | +28 … +52 | 3.54 | 0.031 | 2.01 floor | 2.61 V |
| S07 | 50 → 48 | 79.3 → 76.7 | 40.9 → 39.2 | V 7.7; door 30 | +2.6 | 0.01 | 0.006 | 1.27 rib | 6.19 |
| S08 | 60 → 52.5 | 91.5 → 82.5 | 49.6 → 43.1 | helmet 7.7, TG 7.3 (clash) | +12 … +31; 16.1 at the clash | 2.55 | 0.127 | 1.00 floor / pillar | 2.65 T3 |
| S09 | 44 → 50 | 71.4 → 79.3 | 35.8 → 40.9 | TG 4.9 → 11.5 | +11 … −5 | 6.42 (throw; 9 allowed) | 0.105 | 1.65 console | 2.00 T3 |
| S10a | 38 → 36.5 | 62.9 → 60.8 | 30.8 → 29.6 | V 20 → 11.5 | +5 … +2 | 0.83 | 0.049 | 2.21 floor | 1.80 TG (0.94 at sF 2 with the rule) |
| S10b | 54 → 51.8 | 84.3 → 81.6 | 44.4 → 42.5 | helmet 5.7 → 4.8 | +16 … +24 | 0.38 | 0.070 | 1.31 floor | 2.06 T5 |
| S11 | 60 | 91.5 | 49.6 | V 8.6, TG 4.9 | +7 … −1 | 1.05 | 0.018 | 2.44 C1 | 1.20 T1 |
| S12 | 50 → 48 | 79.3 → 76.7 | 40.9 → 39.2 | V 13.6 | +6.7 … +7.4 | 0.01 | 0.007 | 1.60 floor | 5.13 TG |

The lens language: long and still where he is withheld or revealed (S02 at 31°, S10a at 37°), medium for the walk (S04, S05, S07 at 46–50°), wide only where the space itself carries the beat (S06's up-angle at 62–64°, S08's orbit and S11's stroke at 52–60°, inside 8 studs of the subject in a 16-stud corridor). No shot is wider than 64°: a wider lens would bend the ribs and turn the hall into a tube, which is the failure v264 had with its glow, not with its lens.

## 6. Backdrop audit

What sits behind each silhouette, from the model's projections of the lamps (E1–E8 at y 10.2, alternating walls, z −18 … 38), the door spill (z 44, x 0, the 0.6 crack) and the blade. Light values are C4's; this table says which source the composition puts behind whom. ⟂C4

| Shot (t) | Behind Vader | Behind the opponent | Behind the defenders | Notes |
|---|---|---|---|---|
| S01 (2.70) | the far dark at the vanishing point (V0 at (0.50, 0.50)) | — (foreground, lit from behind by the door spill, which is behind the lens: the spill rims the opponent's shoulder and the defenders' backs) | E1–E6 pulsing at both walls from 2.50 (E5 (0.31, 0.22), E6 (0.73, 0.10), E3 (0.39, 0.33)) | the only cold light in the cut is on the defenders' backs here |
| S02 (4.40) | EndDark and haze; E1 (0.30, 0.05) and E2 (0.73, −0.04) at the top edge only | — | T3's back, lit by nothing | the blade is the frame's only source |
| S03 (5.60) | haze, lit red by the blade; the far wall's E2/E4 as soft points | — | — | strobe rim on the helmet's edge (FX-AURA-RIM) |
| S04 (7.90) | the dark end; the bolts' heads and the deflection flares | — | the defenders against the muzzle flashes; the door spill is behind the lens | silhouettes against fire, as the Tantive IV 37.432 s sample |
| S05 (9.30) | the +x wall: E4 (0.28, −0.03) at the top edge, E6 (0.90, 0.04) ahead | — | — | strobe sweeps across his front from E4/E6 and his back from E3/E5 |
| S06 (10.55) | the ceiling: trough and crossbeams, the dead panels; E5 (x −7.86, z 14) beside T3 | — | T3 against the ceiling, lit from below by the blade | blade and E5 are the only sources near the pin |
| S07 (11.80) | the −x wall near him; the hall toward the door | the door spill behind the opponent at (0.71, 0.55): **the charge starts as a silhouette against the cold crack** | E6/E7 and the spill behind T4/T5 | the one cold backlight behind the opponent |
| S08 (14.05) | E4 (z 6, +x wall) at (0.17, 0.23), just left of his helmet, and the hall's dark end | E6 (z 22) at (0.73, 0.02) above their back; the ceiling | — | the blade's light from below on both: the clash frame's key light |
| S09 (15.00) | — | the far hall toward the door: E7, E8 and the spill (v120 `spill` SpotLight points down the hall from the door) | T2, T4 lying in the spill's pool | the opponent lands in the only cold light |
| S10a (16.90) | the dark end with E1 (0.32, 0.34), E2 (0.59, 0.31), E3 (0.27, 0.24), E4 (0.69, 0.17) alternating behind him | — | T3 lying at (0.38, 0.84) | he walks out of a corridor of red pulses |
| S10b (18.20) | E1–E5 at both walls: E2 (0.43, 0.70) and E4 (0.52, 0.55) right behind his torso and helmet | — | — | each pulse rims the mask from behind |
| S11 (19.10) | E4 (0.43, 0.37) directly behind his helmet; E2 (0.36, 0.45) | the hall behind Vader | — | the stroke's silhouette is cut out by E4 |
| S12 (23.60) | **E1 behind his torso (0.48, 0.48), E3 beside his helmet (0.44, 0.40)**; E2/E4/E5 at the walls | — (foreground, lit by the strobes' spill on the floor) | T5, T2, T4 in the dark at the sides | the last strobe (23.60) outlines him; then nothing |

Two consequences for C4. (1) **The door spill is behind the lens in S01, S04 and S12**, so its cold light falls on the victim's and defenders' backs and on the floor toward Vader, never into the lens; it backlights the opponent in S07 and S09 from in front of the lens. (2) **E3 and E4 are the final image's and the stroke's rim lights**: if C4's failure programme kills a lamp "near him", it must not kill E1, E3 or E4 in 19.00–23.70. ⟂C4

## 7. Camera data in the spec schema (`VaderData324.camera`)

Field names follow the 323 composer (`compileCamera`, `C.Camera`, `lensPos`, `target`, `shake`, `drift`) with the 324 deltas (⟂C7):

- `space = "hall"` (`frameOf("hall") = O`);
- `clock = "real" | "tau"`; τ shots are clamped to [Tau(t0), Tau(t1)]; S11's keys are τ (17.65 → 19.3833), every other shot's are real t; shake times are always real t;
- `side = "minusX" | "neutral"` (QA-CAM-06 bookkeeping);
- `pressure = { breath = k }` (section 1.4) and `drift` gated off with shake (brief QA-CAM-08);
- witnesses `palm_L` and `blade_mid` on actor `"vader"` (C2 defines; C7 evaluates `blade_mid` from the hilt CFrame and the `blade` track);
- extras as aim targets (`{ actor = "t3", part = "Torso" }`);
- `scaleBy = { by = "target", lens = {dx, dy, dz} }`: every position key += lens·(sF − 1) (S01, S10a);
- `clashByScale`: S08's 14.05/14.10 aim, roll and FOV by sF (linear between rows, clamped);
- punch on the shot's clock.

`Spec.events.breaths` (C5's inhale starts, real t) feeds the breath dolly. Every position is H; actor names are `"vader"`, `"target"`, `"t1"` … `"t5"`; `off` is in part space. Cut frames (QA-CAM-01): 0, 18, 198, 294, 384, 510, 612, 684, 756, 846, 936, 1044, 1104, 1212; the end is frame 1500.

The block was emitted from the planning model's data (`emit.py`) and parses with StyLua (`stylua --syntax Luau --check` reports formatting only).

```lua
return {
	shots = {
		{ id = "S00", t0 = 0.00, t1 = 0.30, rig = "black", side = "neutral" },
		{ id = "S01", t0 = 0.30, t1 = 3.30, rig = "keys", side = "neutral", space = "hall", clock = "real",
			pos = { { 0.3, { 1.95, 4.35, 42.3 } }, { 3.3, { 1.75, 4.45, 41.6 }, "smooth" } },
			aim = { keys = {
				{ 0.3, { space = "hall", pos = { 0.3, 5.4, 8 } } },
				{ 3.3, { space = "hall", pos = { 0.2, 4.6, 8 } }, "smooth" } } },
			fov = { { 0.3, 52 }, { 3.3, 48, "smooth" } }, roll = { { 0.3, 0 } },
			dof = { { 0.3, focus = { dist = 20 }, radius = 16, far = 0.1, near = 0.2 } },
			scaleBy = { by = "target", lens = { 0.5, 3.0, 0.6 } } },
		{ id = "S02", t0 = 3.30, t1 = 4.90, rig = "keys", side = "neutral", space = "hall", clock = "real",
			pos = { { 3.3, { -1.2, 3, 24.4 } }, { 4.9, { -1.12, 2.96, 23.6 }, "linear" } },
			aim = { keys = {
				{ 3.3, { space = "hall", pos = { -0.25, 2.3, 2 } } },
				{ 4.9, { space = "hall", pos = { -0.25, 2.4, 2 } }, "linear" } } },
			fov = { { 3.3, 32 }, { 4.9, 31, "linear" } }, roll = { { 3.3, 0 } },
			pressure = { breath = 0.004 },
			dof = { { 3.3, focus = { actor = "vader", part = "Torso" }, radius = 6, far = 0.1, near = 0.3 } },
			drift = { amp = 0.15, hz = 0.18, seed = 3241 } },
		{ id = "S03", t0 = 4.90, t1 = 6.40, rig = "keys", side = "minusX", space = "hall", clock = "real",
			pos = { { 4.9, { -2.4, 3.1, 6.4 } }, { 6.4, { -2.2, 3.2, 6 }, "smooth" } },
			aim = { keys = {
				{ 4.9, { mix = { { actor = "vader", witness = "blade_mid" }, { actor = "vader", part = "Head" } }, w = 0.3 } },
				{ 5.45, { actor = "vader", part = "Head", off = { 0, -0.15, 0 } }, "smooth" },
				{ 6.4, { actor = "vader", part = "Head", off = { 0, -0.1, 0 } }, "linear" } } },
			fov = { { 4.9, 36 }, { 6.4, 35.3, "linear" } }, roll = { { 4.9, 0 } },
			pressure = { breath = 0.004 },
			dof = { { 4.9, focus = { actor = "vader", part = "Head" }, radius = 2.5, far = 0.25, near = 0.15 } },
			drift = { amp = 0.15, hz = 0.18, seed = 3242 } },
		{ id = "S04", t0 = 6.40, t1 = 8.50, rig = "keys", side = "minusX", space = "hall", clock = "real",
			pos = { { 6.4, { -2.3, 3.4, 35.2 } }, { 8.5, { -2.1, 3.3, 34 }, "linear" } },
			aim = { keys = {
				{ 6.4, { mix = { { actor = "vader", part = "Torso", lag = 0.1 }, { space = "hall", pos = { 5, 2.4, 25 } } }, w = 0.45 } },
				{ 8.5, { mix = { { actor = "vader", part = "Torso", lag = 0.1 }, { space = "hall", pos = { 5, 2.4, 25 } } }, w = 0.45 }, "linear" } } },
			fov = { { 6.4, 50 }, { 8.5, 46, "linear" } }, roll = { { 6.4, 0 } },
			pressure = { breath = 0.004 },
			dof = { { 6.4, focus = { actor = "vader", part = "Torso" }, radius = 12, far = 0.05, near = 0.25 } },
			drift = { amp = 0.15, hz = 0.18, seed = 3243 },
			shake = { { 8.05, 0.08, 14, dir = { 1, 0, 0 } } } },
		{ id = "S05", t0 = 8.50, t1 = 10.20, rig = "keys", side = "minusX", space = "hall", clock = "real",
			pos = { { 8.5, { -6.2, 2.4, 7.9 } }, { 10.2, { -6.2, 2.45, 12.4 }, "linear" } },
			aim = { keys = {
				{ 8.5, { actor = "vader", part = "Torso", lag = 0.04, off = { 0, 0.35, -1 } } },
				{ 10.2, { actor = "vader", part = "Torso", lag = 0.04, off = { 0, 0.35, -1 } }, "linear" } } },
			fov = { { 8.5, 50 }, { 10.2, 49, "linear" } }, roll = { { 8.5, 0 } },
			pressure = { breath = 0.004 },
			dof = { { 8.5, focus = { actor = "vader", part = "Torso" }, radius = 4, far = 0.15, near = 0 } },
			drift = { amp = 0.15, hz = 0.18, seed = 3244 } },
		{ id = "S06", t0 = 10.20, t1 = 11.40, rig = "keys", side = "minusX", space = "hall", clock = "real",
			pos = { { 10.2, { -2, 2, 7.4 } }, { 11.4, { -2, 2.1, 9.6 }, "linear" } },
			aim = { keys = {
				{ 10.2, { mix = { { actor = "vader", part = "Head" }, { space = "hall", pos = { -2.4, 6, 15.5 } } }, w = 0.4 } },
				{ 10.62, { mix = { { actor = "vader", part = "Head" }, { actor = "t3", part = "Torso" } }, w = 0.55 }, "smooth" },
				{ 11.4, { mix = { { actor = "vader", part = "Head" }, { actor = "t3", part = "Torso" } }, w = 0.36 }, "smooth" } } },
			fov = { { 10.2, 64 }, { 11.4, 62, "linear" } }, roll = { { 10.2, 0 } },
			pressure = { breath = 0.004 },
			drift = { amp = 0.15, hz = 0.18, seed = 3245 },
			shake = { { 10.55, 0.18, 9, dir = { 0, 1, 0 } } } },
		{ id = "S07", t0 = 11.40, t1 = 12.60, rig = "keys", side = "minusX", space = "hall", clock = "real",
			pos = { { 11.4, { -6.3, 2.8, 9 } }, { 12.6, { -6.25, 2.9, 9.3 }, "linear" } },
			aim = { keys = {
				{ 11.4, { space = "hall", pos = { 0.6, 3.4, 20 } } },
				{ 12.6, { space = "hall", pos = { 0.4, 3.5, 20 } }, "smooth" } } },
			fov = { { 11.4, 50 }, { 12.6, 48, "linear" } }, roll = { { 11.4, 0 } },
			pressure = { breath = 0.004 },
			dof = { { 11.4, focus = { actor = "vader", part = "Torso" }, radius = 6, far = 0.12, near = 0 } },
			drift = { amp = 0.15, hz = 0.18, seed = 3246 },
			shake = { { 11.8, 0.22, 9, dir = { 1, 0, 0 } } } },
		{ id = "S08", t0 = 12.60, t1 = 14.10, rig = "orbit", side = "minusX", space = "hall", clock = "real",
			orbit = { center = { space = "hall", pos = { 0.2, 3, 16 } }, ref = "world",
				keys = { { 12.6, 219.8, 6.4, -0.9 }, { 14.05, 271.8, 6.387, -2, "smooth" }, { 14.1, 271.8, 6.387, -2, "linear" } } },
			aim = { keys = {
				{ 12.6, { mix = { { actor = "vader", part = "Head" }, { actor = "target", part = "Torso" } }, w = 0.3 } },
				{ 13.8, { mix = { { actor = "vader", part = "Head" }, { actor = "target", part = "Torso" } }, w = 0.32 }, "linear" },
				{ 14.05, { space = "hall", pos = { 3.394, 3.776, 15.461 } }, "smooth" },
				{ 14.1, { space = "hall", pos = { 3.394, 3.776, 15.461 } }, "linear" } } },
			fov = { { 12.6, 60 }, { 14.05, 52.5, "smooth" }, { 14.1, 52.5, "linear" } }, roll = { { 12.6, 0 }, { 14.05, -6.8, "smooth" }, { 14.1, -6.8, "linear" } },
			dof = { { 12.6, focus = { actor = "target", part = "Torso" }, radius = 6, far = 0.15, near = 0.1 },
				{ 14.05, focus = { actor = "vader", witness = "palm_L" }, radius = 5, far = 0.2, near = 0.1, ease = "smooth" } },
			shake = { { 14.05, 0.3, 10, dir = { 1, 0, 0 } } },
			punch = { { 14.05, -0.03, 0.08 } },
			clashByScale = { at = { 14.05, 14.1 },
				{ 0.8, aim = { 3.512, 3.113, 14.968 }, roll = -9.85, fov = 52.36 },
				{ 1.0, aim = { 3.394, 3.776, 15.461 }, roll = -6.8, fov = 52.5 },
				{ 1.3, aim = { 3.22, 4.402, 16.165 }, roll = -3.35, fov = 53.2 },
				{ 1.6, aim = { 3.043, 4.828, 16.666 }, roll = -1.11, fov = 54.75 },
				{ 2.0, aim = { 2.809, 5.287, 17.065 }, roll = 1.47, fov = 58.89 } } },
		{ id = "S09", t0 = 14.10, t1 = 15.60, rig = "keys", side = "minusX", space = "hall", clock = "real",
			pos = { { 14.1, { -4.4, 2.6, 17.2 } }, { 14.65, { -4.4, 2.7, 17.4 }, "linear" }, { 15.35, { -4.9, 2.5, 19.6 }, "out2" }, { 15.6, { -4.95, 2.45, 19.75 }, "linear" } },
			aim = { keys = {
				{ 14.1, { mix = { { actor = "vader", witness = "palm_L" }, { actor = "target", part = "Torso" } }, w = 0.62 } },
				{ 14.65, { mix = { { actor = "vader", witness = "palm_L" }, { actor = "target", part = "Torso" } }, w = 0.66 }, "linear" },
				{ 15, { actor = "target", part = "Torso", lag = 0.05 }, "smooth3" },
				{ 15.35, { space = "hall", pos = { 0.6, 1.4, 30.6 } }, "smooth" },
				{ 15.6, { space = "hall", pos = { 0.4, 2, 29 } }, "smooth" } } },
			fov = { { 14.1, 44 }, { 14.65, 44 }, { 15.35, 50, "smooth" }, { 15.6, 50 } }, roll = { { 14.1, 0 } },
			dof = { { 14.1, focus = { actor = "target", part = "Torso" }, radius = 5, far = 0.15, near = 0 } },
			shake = { { 14.65, 0.28, 9, dir = { 1, 0.15, 0 } }, { 15.0, 0.2, 10, dir = { 0, -1, 0 } } },
			punch = { { 14.65, -0.06, 0.09 } } },
		{ id = "S10a", t0 = 15.60, t1 = 17.40, rig = "keys", side = "neutral", space = "hall", clock = "real",
			pos = { { 15.6, { -1.2, 2.2, 34.4 } }, { 16.9, { -1.3, 3.9, 34.6 }, "smooth" }, { 17.4, { -1.3, 4, 34.4 }, "linear" } },
			aim = { keys = {
				{ 15.6, { mix = { { actor = "vader", part = "Head" }, { actor = "target", part = "Head" } }, w = 0.22 } },
				{ 17.4, { mix = { { actor = "vader", part = "Head" }, { actor = "target", part = "Head" } }, w = 0.12 }, "linear" } } },
			fov = { { 15.6, 38 }, { 17.4, 36.5, "linear" } }, roll = { { 15.6, 0 } },
			pressure = { breath = 0.006 },
			dof = { { 15.6, focus = { actor = "vader", part = "Head" }, radius = 6, far = 0.1, near = 0.35 } },
			drift = { amp = 0.15, hz = 0.18, seed = 3247 },
			shake = { { 16.05, 0.05, 14, dir = { 0, -1, 0 } }, { 16.8, 0.06, 14, dir = { 0, -1, 0 } } },
			scaleBy = { by = "target", lens = { 0, 0.9, 1.6 } } },
		{ id = "S10b", t0 = 17.40, t1 = 18.40, rig = "keys", side = "neutral", space = "hall", clock = "real",
			pos = { { 17.4, { -2, 1.5, 27.2 } }, { 18.4, { -2.5, 1.3, 29.3 }, "out2" } },
			aim = { keys = {
				{ 17.4, { actor = "vader", part = "Head", lag = 0.03, off = { 0, -0.9, 0 } } },
				{ 18.4, { actor = "vader", part = "Head", lag = 0.03, off = { 0, -0.6, 0 } }, "linear" } } },
			fov = { { 17.4, 54 }, { 18.4, 51.8, "linear" } }, roll = { { 17.4, 0 } },
			pressure = { breath = 0.006 },
			dof = { { 17.4, focus = { actor = "vader", part = "Head" }, radius = 3, far = 0.2, near = 0 } },
			drift = { amp = 0.15, hz = 0.18, seed = 3248 },
			shake = { { 17.55, 0.07, 14, dir = { 0, -1, 0 } }, { 18.3, 0.09, 14, dir = { 0, -1, 0 } } } },
		{ id = "S11", t0 = 18.40, t1 = 20.20, rig = "keys", side = "minusX", space = "hall", clock = "tau",
			pos = { { 17.65, { -3.9, 3, 34.8 } }, { 18.55, { -3.8, 2.9, 34.4 }, "out2" }, { 19.3833, { -3.9, 3, 34.7 }, "smooth" } },
			aim = { keys = {
				{ 17.65, { space = "hall", pos = { 0.3, 3.6, 27.6 } } },
				{ 18.43, { space = "hall", pos = { 0.3, 3.9, 27.4 } }, "linear" },
				{ 18.55, { space = "hall", pos = { 0.3, 3.3, 27.8 } }, "out2" },
				{ 19.3833, { space = "hall", pos = { 0.3, 2.9, 28 } }, "smooth" } } },
			fov = { { 17.65, 60 }, { 19.3833, 60 } }, roll = { { 17.65, 0 } },
			dof = { { 17.65, focus = "aim", radius = 6, far = 0.12, near = 0 } },
			shake = { { 19.3, 0.55, 8, dir = { 0.35, -0.94, 0 } } },
			punch = { { 18.55, -0.07, 0.083 } } },
		{ id = "S12", t0 = 20.20, t1 = 25.00, rig = "keys", side = "neutral", space = "hall", clock = "real",
			pos = { { 20.2, { 2.4, 1.6, 40.4 } }, { 25, { 2.15, 1.7, 39.4 }, "out2" } },
			aim = { keys = {
				{ 20.2, { space = "hall", pos = { 0.3, 3.2, 26.4 } } },
				{ 25, { space = "hall", pos = { 0.25, 3.4, 26.6 } }, "out2" } } },
			fov = { { 20.2, 50 }, { 25, 48, "out2" } }, roll = { { 20.2, 0 } },
			pressure = { breath = 0.004 },
			dof = { { 20.2, focus = { actor = "vader", part = "Torso" }, radius = 7, far = 0.15, near = 0.1 } },
			drift = { amp = 0.15, hz = 0.18, seed = 3249 } },
	},
}
```

## 8. Camera QA risk map

| Test | Shots most at risk | Measure and what to watch |
|---|---|---|
| QA-CAM-01 cuts | S08 → S09 (14.10, last frame of the K-01 hold); S10b → S11 (18.40, into a τ shot) | Shot = the one whose [t0, t1) holds real t. A τ shot clamped to [t0, t1] instead of [Tau(t0), Tau(t1)] freezes S11 on its first key (τ 17.65 < t 18.40): that is the signature of a missing C7 change. |
| QA-CAM-02 aim ≤ 6°/frame (S09 and S11 ≤ 9 at the hits) | S09 6.42 at 14.667 (the throw), S06 3.54 (the tilt to the pin), S08 2.55 (the hand-over to the clash point) | Path only. If C3's flight is faster, S09's lag goes to 0.08 (section 3). |
| QA-CAM-03 position ≤ 2.5 studs/frame | S08 0.127 (the arc), S09 0.105 | Comfortably inside. |
| QA-CAM-04 clearance | S08 (1.00 to the floor and the −x bulkhead pillar), S11 (1.20 to T1), S05 (1.26 to the ribs), S07 (1.27), S10b (1.31), S10a (0.27 at sF 2 without `scaleBy`) | Swept sphere against the stage's part list (all boxes, exact) plus the actors' parts; this model is the fallback oracle. Re-check S11 after C3 fixes T1, S10a/S12 after C3 fixes the lying poses, S06 after C3 fixes T3's pinned position. |
| QA-CAM-05 framing | S10a (TG head 0.010 at 4:3), S11 (tip 0.038 at the wind-up), S12 (feet 0.062), S07 (helmet 0.074 at 4:3), S08 transit (TG torso out at 4:3, 13.42–13.62) | C8's box at four aspects. Witness windows: S01 TG head; S02 V helmet, blade; S03 V helmet from 5.45; S04 V helmet, T4, T5 (C2/T2 at 16:9 only); S05 V helmet, torso; S06 V helmet, palm, T3 from 10.55; S07 V helmet, palm, TG torso; S08 V helmet and TG torso, TG judged at 4:3 only from 13.80; S09 palm to 14.65, TG torso; S10a V helmet, TG head from 16.90 (16:9); S10b V helmet; S11 V helmet, TG head, blade; S12 V helmet, TG. |
| QA-CAM-06 direction | S04 (s +0.20, the tightest), S07/S08 (the charge and leap) | Section 2.1's camera-relative test; the opponent's sign flips at 14.65. |
| QA-CAM-07 roll | S08 (declared, 0 → −6.8° at sF 1; −9.85 … +1.47 by scale) | Every other shot ±0.5°; the shake has no roll term. |
| QA-CAM-08 settings | S08, S09, S11 (shake and punches); every shot with drift or breath | CameraShake off or ReducedMotion: shake, punch, drift and breath all 0 (the push-ins and FOV narrowing stay). ReducedFlashes: shake and punch × 0.4. |
| QA-CAM-10 clash | S08 frames 843–845 at 16:9 and 4:3 | Section 4.5's probe. Most likely failure: C2's V_CATCH blade or C3's KC moved without the re-solve. Second: the blade crossing the palm on screen. |
| QA-CAM-11 ignition | S02 frames 258–270 | Section 4.2's probe. Most likely failure: C2's V_IGNITE pointing into the lens. |
| QA-FPS-01 | S08 (real-t arc over τ bodies), S11 (τ keys) | Sampling, not integration: the same t gives the same lens at 30/60/144 Hz and irregular dt. |
| QA-VIS | stills at 1.90 (panels), 4.48 (ignition), 5.60 (mask), 6.95/7.30/7.90/9.15/9.55 (deflections), 10.55 (pin), 11.80 (push), 14.05 (clash), 14.80 (throw), 17.90 (the walk), 19.30 (stroke), 23.60 (final) | From the shot cameras, beside the receipts below. |

## Hand-offs (⟂) in one place

| To | What C1 needs or assumes | Where |
|---|---|---|
| ⟂C2 | Walk timings and roots of 1.9; witnesses `palm_L` and `blade_mid`; **V_IGNITE blade yawed ~40° out to his right** (−0.55, −0.45, 0.70); **V_CATCH blade as a descending diagonal from right-shoulder height to the floor between them**, ≥ 0.04 of picture from the palm on S08's screen; V_PUSH palm ≥ 1.2 ahead of his chest plane; **V_WINDUP blade tilted ~20° to his right**; helmet size (S03 scales with sV) | 1.9, S02, S03, S07, S08, S11, 4.2, 4.5 |
| ⟂C3 | KC and its scale rule (0.3, 3.2·sF, 18.6 + 1.5(sF − 1)); the leap's fist cocked at shoulder height; T3's pin in the free slot z 14.3–16.6 under the trough (y 13.65); T1's state in S11; lying and kneeling extents for S10a/S11/S12; the bolt table's screen direction in S04/S05 | 1.9, S06, S08, S10a, S11, S12 |
| ⟂C4 | Panel banks 4/4/4/4/3 and a visible flicker on each death; E1, E3, E4 kept alive 19.00–23.70; the door spill as the cold backlight of S07/S09; FX-AURA-HAZE above the mask in S03; the blade as S02's brightest source; the clash's dark ring around the palm, clear of the palm itself | 4.1, 4.2, 6, S03, S08 |
| ⟂C5 | `events.breaths` (inhale starts) = 2.80, 5.60, 8.40, 11.20, 14.00, 16.80, 20.60, 22.40 (no 19.60: the held breath of the stroke); the cut list for the mix (section 2.4); no subtitle reframing needed | 1.4, 2.4 |
| ⟂C7 | `space = "hall"`; `clock` and the τ clamp; punch on the shot clock; `pressure.breath`; drift gated by shake; `scaleBy`; `clashByScale`; `side`; witnesses; extras as aim targets | 1.1, 1.2, 1.4, 7 |
| ⟂C8 | QA-CAM-06 camera-relative measurement with the 14.65 flip; QA-CAM-10 and -11 probes; witness windows; the planning model as clearance oracle; the S11 still-frame check for the blade's far side | 2.1, 4.2, 4.5, 8 |

## Conflicts and open questions for the lead

1. **S06 "behind Vader's left shoulder".** He faces +z, so his left is +x: that lens would be lateral-ish on the forbidden half, and T3 stands on −x. *Default:* low behind his **right** shoulder on −x (section 3, S06); his raised left hand still reads past the helmet.
2. **S07's lens near (−6.6, 2.6, 13).** Abeam of VB the shot needs a 90° lens to hold him, the pushed defenders and the door. *Default:* (−6.3, 2.8, 9.0), a 3/4 rear-lateral wide at 48–50° with the same content.
3. **Axis shots beyond the brief's list (S01, S02, S10a, S12).** S10b is frontal by the brief's own description; S04 looks down the lane from behind the defenders. *Default:* S10b tagged `neutral` (lens on −x, s +0.25); S04 tagged `minusX` (yawed 12°, s +0.20 ≥ 0.15).
4. **S11 "from the −x side, medium-wide".** A lateral lens cannot hold both full bodies and the overhead wind-up: the wall is 6.8 away and the console blocks z 18.3–21.1. *Default:* the 3/4 front lens behind the kneeling opponent's right shoulder on −x (−3.9, 3.0, 34.8); the law holds.
5. **Blade poses the camera depends on (C2).** V_IGNITE "down-forward" points into S02's lens; V_CATCH "blade held back across" cannot be "a red diagonal between them" (QA-CAM-10); V_WINDUP straight back foreshortens in S11. *Default:* the three poses of section 1.9 (ignition yawed out to his right, catch as a descending diagonal between them, wind-up tilted to his right).
6. **K-03 "T3's back on the ceiling (y 14)".** At x −2.4 the ceiling is the trough (13.65); crossbeams fill y 13.5–14 at z 14 and 18; the bulkhead header fills y 12.9–14 at z 16.6–17.8. *Default:* T3's back at 13.65 under the trough, body across x, inside z 14.3–16.6 (⟂C3).
7. **The brief's camera-safe volume (x ±7.4, y ≤ 13.4)** is not 0.6 from the ribs (7.445), pipes, bevels (to 6.1 above y 12), crossbeams (bottom 13.5, not 13.25), the bulkhead header (12.9) or the console. *Default:* section 1.8's working volume.
8. **Drift under ReducedMotion.** 323's composer keeps `drift` as a path; brief QA-CAM-08 sets drift to 0. *Default:* the brief (drift and the breath dolly gated with shake; C7 changes one line).
9. **Breath list and the stroke.** The rhythm from 2.80 would place an inhale at 19.60, inside the stroke's aftermath. *Default:* the camera's breath list omits 19.60 and uses the brief's 20.60 and 22.40 (C5 decides the audio; the camera reads whatever C5 publishes).
10. **S01's lens and the last two panel banks.** Holding the victim's head in frame (lens y 4.35, not 3.6) leaves banks 4–5 above the picture. *Default:* keep the head; banks 4–5 read as light leaving the foreground; the alternate (aim +4.8° pitch) brings panels to z 20 into frame if look-dev asks.

## Reference receipts

| Id | Source | File / time | Review mode | Taken | Not taken | Limitation |
|---|---|---|---|---|---|---|
| R1-01 | *Rogue One* hallway (M1) | — (no file in the vault) | memory / description | the dark corridor and door, red emergency light, sound before image, the ignition as the reveal, the unbroken walk into fire, the ceiling pin, the push, a final strike: the structure of S01–S12 | the film's shot order and framings, any on-screen killing | no frames viewed; nothing here claims a film framing |
| R1-02 | Tantive IV corridor, fan-posted excerpt (M2) | `90 Research Archive/Campaigns/Intensive Research 2026-10-15/Evidence/zg7mHDRg5WY-s7-overview-sheet.jpg` (2.879, 20.156, 37.432, 77.743, 83.502 s) | sampled frames (16 stills) | 2.879: low over-the-shoulder behind a kneeling defender looking down the lane (S01); 20.156: the corridor axis with defenders staggered both sides (S04); 37.432: from behind the defenders, firing (S04); 77.743/83.502: a dark figure centred in a hazy corridor with bodies at both sides (S12) | the bright white set, the graphic falls | sampled; no continuous viewing, no audio |
| R1-03 | same | `…/zg7mHDRg5WY-s7-corridor-entry-sheet.jpg` (28–43 s) | sampled frames (1 s) | 33 s and 38 s: narrow red bolts crossing the lane between staggered defenders (S04/S05 bolt readability against the hall); 43 s: from behind the attackers toward the defenders (S12's door-end view, reversed) | the pink smoke fill that hides the bodies | as above |
| R1-04 | SWTOR "Disorder" (M4) | `01 Cutscenes/Cinematic Atlas/Action cinematography studies/Frames/00349.250s.jpg` | one still | behind the gesturer's head and shoulder, looking up at the threatened ceiling, the raised hand in the corner (S06) | the source's ceiling machinery | one still |
| R1-05 | same | `…/Frames/00348.000s.jpg` | one still | the raised hand as the frame's first element, the head turned toward the threat (S03's head turn, S06's hand) | — | one still |
| R1-06 | same | `…/Frames/00329.125s.jpg` | one still | the failure: a cape filling the centre and hiding the duel (S08's arc keeps the cape at the edge, then behind him) | the multicolour blades | one still |
| R1-07 | same | `…/Frames/00356.500s.jpg` | one still | the change of power as one wide: the standing figure, the beaten one below at the side (S12) | the slab | one still |
| R1-08 | Owner reference, Wydkendrixk (M6) | `01 Cutscenes/References/cutscene-vfx/frames/wydkendrixk-owner-20261011/detail-sheet-3.jpg` (10.0–14.9 s) | sampled frames, 8 fps | 13.0–13.9: a low lens under a face looking up at a threat above (S10b's low frontal); 12.5–12.75: a body passing the lens into black (avoided: no shot lets a body cross the lens) | overlays, the smoke that hides the actors | sampled; audio not reviewed |
| R1-09 | Vader research dossier (M3) | `04 Characters and Pop Culture/Quality Expansion/Characters/Darth Vader.md` | document | the helmet as a stable focal shape (S10b holds it fixed in frame); small head turn before action (S03); vertical edges and open space toward the opponent (S07, S11); a silhouette must keep reflected light (S03 at 3/4) | — | text only |
| R1-10 | Stormtrooper corridor study (M2) | `90 Research Archive/Campaigns/Intensive Research 2026-10-15/Studies/Stormtrooper corridor staging and blaster readability.md` | document | a stable corridor with oriented actors beats an unmotivated orbit (S01, S02, S04 are still or nearly still); narrow bolts read against contrast | — | text |
| R1-11 | v264 set preview (M5) | `Blender/Vader264/out/previews/corridor.png` | inspected still | an axis view down a dark corridor with a lit frame at the end reads as depth; the floor grating and side pillars carry the convergence (S02, S12) | the reactor set itself | an offline render of a different set |
| R1-12 | v264 camera plan (M5) | `Blender/Vader264/anim/va_camera.py` | code reading | what v264 did: 36 shots in 40 s, mostly near-static two-shots fitted to subjects, a mask push with 4° roll; taken: the mask close as a slow push (S03, S10b); not taken: the cut rate | the cut density | code, not playback |
| R1-13 | v120 camera (M1 lineage) | `VaderChoreography120.C.Camera` (place file 2026-10-22) | code reading | long lenses (20–44°) and the "line" shot down the corridor from the door, the ignition from the defenders' line, the mask from below on a long lens (S01, S02, S03 lineage) | v120's handheld noise on every shot (CAM-PRESSURE is never handheld) | code, not playback |
| R1-14 | 323 and Battle Beast 324 precedents | `04 Characters and Pop Culture/SMASH Roster/Spider-Man Ultimate 323/chapters/C1 Camera direction.md`, `05 Build sheet.md`, `06 Build log.md`; `04 Characters and Pop Culture/SMASH Roster/Battle Beast Ultimate 324/chapters/C1 Camera direction.md`; `Pending323/spider323/src/SpiderChoreography323.lua`, `src/data/camera.lua` | document and code reading | the rig vocabulary, eases and tangent rule, the τ-frozen hit shot, the real-t orbit around slowed bodies landing on a solved composition, the R-41 shake, the failed raycast oracle, the `out`-first-segment lesson, the τ-clamp lesson | train/arena spaces | 323 built in Edit, not Play-verified |

## Ledger adoptions

To be filled in reconciliation (04).