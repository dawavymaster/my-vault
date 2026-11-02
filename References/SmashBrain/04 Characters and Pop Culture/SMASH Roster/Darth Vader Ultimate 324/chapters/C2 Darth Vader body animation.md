---
title: "Darth Vader Ultimate 324 — C2 Darth Vader body animation"
tags: [darth-vader, ultimate, cutscene, phase-b, chapter, animation, r6, update-324]
date: 2026-10-24
status: phase-b-chapter
implementation: false
---

# C2 — Darth Vader body animation

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · C1 Camera direction · C3 Opponent, defenders and contact · C4 VFX, lighting and the aura · C5 Audio, breath and voice · C7 Technical implementation and data · C8 QA and acceptance · precedents [323 C2](../../Spider-Man%20Ultimate%20323/chapters/C2%20Spider-Man%20body%20animation.md) and [Battle Beast 324 C2](../../Battle%20Beast%20Ultimate%20324/chapters/C2%20Battle%20Beast%20body%20animation.md) · [R6 crouches and kicks owner standard](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)

This chapter specifies Darth Vader's whole performance in "THE HALLWAY", from the black at 0.00 to the end cover at 25.00 real (τ 0–24.1833), as data the 323 composer copy can run. It covers:

- one root segment of 43 keys in the static hall space H;
- 16 body layers, including the breath layer;
- 30 plants, 7 looks, 3 hand constraints and the K-05 strike constraint;
- 60 poses, the blade track and a new seventh pose channel, the **wrist**, which gives a rigid R6 arm a way to turn the hilt.

The beats are the dark stand, the ignition, the reveal, the first walk with five deflections, the pin, the step, the push, the set step, the guard and the Force catch, the hold and the flick, the second walk, the two-handed wind-up, the 7-frame stroke, the recovery, the final stance and the deactivation.

Every number came out of an offline FK model of the R6 rig and a Python port of the composer's layer, root and blend arithmetic. Nothing has been seen on a dressed double.

## 0. Basis, evidence and limits

- **No Studio.** Game facts come from:
  - the recovery save `Archive/SmashUniverse_AutoRecovery_20261022_2145.rbxl`, read with `rbxl.py` (Python `-I`, scratch `%LOCALAPPDATA%\Temp\claude\vader324\c2`);
  - the staged 323 sources (`Pending323/spider323/src/SpiderChoreography323.lua`, `data/spider.lua`, `data/poses.lua`, `data/SpiderData323.lua`);
  - the Vader v264 folder (`Blender/Vader264/anim/va_anim.py`, `anim/previs/fluid_before.json`, `fluid_after19.json`, `out/DV264_FX_manifest.json`, `CONTRACT.md`).
- **Read from the save:**
  - `ServerScriptService.DarthVader` `V.Equip`: his costume, helmet dome and skirt, the legacy part-built `VaderSaber` welded to the right arm, and the armour plates;
  - `Costume089.PrepareCape` and `CapePhysics089`: his continuous mesh cape, hinged on a `CapeSpring089` Motor6D with the `HeavyCape100` attribute and driven by root displacement for `Hero == "DarthVader"`;
  - `BlenderClips178.DarthVader` (his "aura walk", kept by `LocomotionMotion178` `KEEP310`);
  - `StarterPlayer.StarterCharacter`, for the R6 Motor6Ds.
- **Computed** (scratch scripts):
  - `fk.py`, `fk2.py`, `fk3.py`: R6 FK identical to the composer (`part = torso · T(pivot) · J · K`), plus the hilt, the blade, the wrist, the helmet, the cape and the clearance measures;
  - `two.py`, `opt.py` and the `stroke*`, `wind*`, `fix*` scripts: pose solves, including the two-handed grip;
  - `gen.py`: the whole performance as data. The §10 data is emitted from it by `emit.py`;
  - `evalc.py`: a port of `Lay.apply`, `Seg.keysAt` and `buildTangents`, with the wrist channel;
  - `check.py`: every real frame 0–25.00 through the τ map, measuring joint steps, blade clearance from his own body, helmet and cape, tip height, two-hand reach and hilt penetration;
  - `check2.py`: the deflection points, K-05, the catch, the pin and push aims, and the plant reach;
  - `tl.py`: the brief §8.2 τ map. It reproduces 12.94 / 13.08 / 13.20 / 13.35 / 18.55 / 24.1833 exactly.
- **Not done.**
  - Constraints were not simulated; I measured the correction each one must make.
  - Nothing was rendered.
  - The opponent and trooper witnesses are C3's nominal guesses. Where I needed one I used the brief's nominal value and marked it ⟂C3.
  - The save predates 2026-10-22 22:00. Another agent is upgrading Vader's kit now, so his costume and cape must be re-read at G1 (⟂C7).

Vault guidance applied throughout:
- [02 Plan support before moving the root](../../../../02%20R6%20Animation/R6%20Production/Mechanics/02%20Plan%20support%20before%20moving%20the%20root.md): footfalls were planned first and the root follows them.
- [Separating body motion from travel distance](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Separating%20body%20motion%20from%20travel%20distance.md).
- [Hand and weapon ownership](../../../../14%20Studio%20Production/Knowledge/Concepts/Hand%20and%20weapon%20ownership.md) and the Maul contact study's rule: every hand has a stated state (gripping, releasing, free) over an interval.

## 1. The rig, the convention and his scale

### 1.1 Measured rig and costume

`StarterCharacter` is the classic R6:

| Joint | C0 position | C1 position |
|---|---|---|
| Neck | (0, 1, 0) | (0, −0.5, 0) |
| Right Shoulder | (1, 0.5, 0) | (−0.5, 0.5, 0) |
| Left Shoulder | (−1, 0.5, 0) | (0.5, 0.5, 0) |
| Right Hip | (1, −1, 0) | (0.5, 1, 0) |
| Left Hip | (−1, −1, 0) | (−0.5, 1, 0) |

- The arm pivot to the palm is 1.581; the hip pivot to the sole centre is 2.062; to the heel or toe edge it is 2.121.
- Standing, the HRP is 3.0·sV above the soles.

His costume (`V.Equip`) matters for clearance:

| Piece | Offset | Size | What it means |
|---|---|---|---|
| HelmetDome | head (0, 0.27, 0) | ball 2.16 × 1.45 × 1.9 | The helmet reaches y 5.5 at standing |
| HelmetSkirt | head (0, −0.4, 0.08) | 2.18 × 0.7 × 1.7 | Flares over the shoulders |
| Continuous cape | hinge `CapeSpring089` at torso (0, 0.85, 0.70); hangs from (0, −0.63, 0.72) | about 3.1 wide, to about 0.45 above the floor | Lies behind the back |

The cape clearance volume I use is torso-space x ±1.55, y −2.55 … 0.85, z 0.5 … 1.6.

### 1.2 Sign table (his own frame: facing local −z; torso-space degrees, brief §9.5, verified by FK)

| Joint | +X | +Y | +Z |
|---|---|---|---|
| Root | leans back (chest up) | turns to his own left | leans to his left |
| Neck | chin up | head turns left | head tilts left |
| Right | arm forward/up (90 horizontal, 180 up) | twist (applied before X: `CFrame.Angles` = Rx·Ry·Rz) | arm out to his right |
| Left | arm forward/up | twist | arm across his body (−Z raises it out to his left) |
| RLeg / LLeg | leg forward | (unused) | RLeg out / LLeg in (owner cap 20° in crouches) |
| **Wrist** (new) | hilt pitch in the fist: + tilts the blade away from the forearm line | hilt yaw in the fist | — |

**Facing +z.** Every root key has yaw 180, so local −z maps to H +z.

- His **right is H −x** and his left is H +x. A lateral lens on the −x half (brief §4.1) therefore always sees his right side: the sword side.
- On screen he travels left to right.

**Worked example 1 (the ready blade, `V_WALK_LOW`, root (0, 3, z)).**
- Right (23, −15, 16), wrist 0. The hilt sits at (−1.86, 2.2, z + 0.15): beside his right hip, slightly forward.
- The blade runs forward-down-out, at elevation −27° and 25° to his right. The tip is at (−3.4, 0.45, z + 3.7), about 0.3–0.45 above the floor.
- The blade keeps 1.45 from the right leg and 1.6 from the cape.

**Worked example 2 (`V_PIN`, at VA (0, 3, 11.9)).**
- Left (160.3, 0, 34.1) points the left arm axis at T3's ceiling point (−2.4, 13.6, 15.5) with 0.0° error.
- The palm is at (0.52, 4.92, 12.5), above his helmet line on the left, reaching across toward his right-front.
- Root (2, −6, 0) lifts the chest 2° and turns him 6° toward T3. The arm stays 13° in front of vertical, so it never enters the cape's shoulder attachment (dossier rule).

### 1.3 His scale sV (⟂C7)

- **Nominal sV = 1.0** (brief §9.6; the save shows a stock R6 Vader). G1 measures his double.
- **Rule:**
  - all actor-relative quantities scale by sV: root heights (3.0·sV), stance half-width (0.55·sV), poses' translations, the hilt and blade lengths, and witness offsets;
  - H anchor points do not scale: VA, the opponent's K-05 witness, T3.
- **Strides are solved, not scaled** (§5.3):
  - walk 1 step L1 = 2.10·sV; V0 = VA − 4·L1;
  - the B4 step SB = 2.0·sV;
  - walk 2 step L2 = (VS_z − (VA + SB·sV − 0.16·sV)) / 5.6, with VS = guard witness − contact reach (4.94·sV forward, 0.86·sV lateral).
- **Worked values:**

| sV | V0 z | L1 | VS z | L2 | Peak hip pitch at double support |
|---|---|---|---|---|---|
| 1.00 | 3.50 | 2.10 | 25.26 | 2.06 | 31.7° (walk 1), 30.9° (walk 2) |
| 1.25 | 1.40 | 2.63 | 24.03 | 1.76 | 31.7° (walk 1), 20.6° (walk 2) |

  Every value stays inside the brief's F tolerances except VS (conflict 2).
- **Default if G1 measures sV ≠ 1:** Phase C reruns `gen.py` with `SV` set (the 323 `gen_data.py` practice) rather than adding runtime scaling to the composer.

### 1.4 Clocks

Body data is τ.

- Up to real 12.85, τ = t.
- After 14.10, τ = t − 0.75; after 19.3667, τ = t − 0.8167.
- Inside the slow window I give both columns, using the brief §8.2 smootherstep integral (`tl.py`).

Keys are on the 60 fps grid, or at the τ of a real frame written to four decimals (`snapT` handles both). Examples: palm arrival real 14.0167 = τ 13.3167; the flick peak real 14.6167 = τ 13.8667. The last key, 24.1833, snaps to 1451/60.

## 2. Clip inventory

| Clip | Status | Why |
|---|---|---|
| `BlenderClips178.DarthVader/Walk` (period 1.2 s, meta `family "vader"`, `profile "sword"`) | **receipt, not played** | His own game walk, decoded from the 84-byte rows: Root X +1.5 (upright), yaw ±1.4°, roll ±2.5°, hips ±21°, swing lift 0.15, right arm fixed out (Z 15) "holding the sword", left arm −3…15, neck −3.5 (chin down). The composer has no `BlenderClips178` branch (⟂C7 would have to add one), and the cut's cadence (0.75 s a step) and strides (2.06–2.10) differ from its 0.6 s steps. Its identity numbers are copied into the keyed walk: upright torso, ±1.5° yaw and ±1.2–1.5° roll, a fixed sword arm, small left-arm swing, a 0.35 swing tuck. |
| `LocoPack322/Walk` | no | The owner's 2026-10-21 pack is the default walk, but `LocomotionMotion178` explicitly keeps Vader's own aura walk (`KEEP310 = {vader = true}`). His cinematic walk follows his identity, not the pack. |
| `LocoPack322/Run`, `Run2` | no | He never runs. |
| `HitPack323`, `MovePack323`, `TacPack323` | no | Opponent and troopers (C3). |
| v264 `caster_*` data | no | v264's animation is not reused (plan §0.2). Its lessons are in §9. |

All of Vader's motion is keyed. That is the right tool here: the cut has one walk tempo, every step lands on a brief event, and the blade layers must sit on a body whose every frame is known.

## 3. The pose library

The full table is §10.1. There are 60 poses: every §7.4 Vader anchor plus intermediates and helper stances, all with the `V_` prefix. Grounded stances were checked by FK against their plants (§7). The arm poses that carry the blade were solved against the blade direction, the hilt position, the two-hand reach and the body, helmet and cape clearance.

### 3.1 Identity rules applied to every pose

From the [Vader research dossier](../../../Quality%20Expansion/Characters/Darth%20Vader.md), read in full:

- **Vertically organised body.** Root X stays within −16 … +4 except in the stroke follow-through, and Root Z never exceeds ±2 outside the walk roll.
- **Stable helmet.** Neck motion carries attention in small steps: the largest authored neck change is the head turn (−15 → −4 pitch, −8 → +7 yaw over 0.55 s). The looks have rootShare 0, so the torso never chases the eyes.
- **Economical gestures.** The deflections are arm and wrist only, with ≤ 5° of torso support. The pin, the push, the catch and the flick are each one arm.
- **Heavy weight transfer.** Footfalls dip the root 0.05. The push and the stroke drop it 0.20. The stroke rides a stamp step.
- **No flourishes.** No spins, no twirls, no blade circles.
- **"A small hand movement precedes the object response."** Every gesture peaks at least 2 frames before the thing it moves (§5).

### 3.2 Poses by beat

| Pose | Used (τ) | Description | Receipt |
|---|---|---|---|
| `V_DARK_STAND` | 0–4.05 | Weight centred, torso 2° forward, chin 5° down, hands low; the unlit hilt hangs in the right fist (Right 8, 0, 10) | dossier; M1 memory |
| `V_IGNITE_PRE`, `V_IGNITE`, `V_IGNITE_KICK` | 4.05–4.45 | The fist rises and comes forward 24° (anticipation), the thumb press; then the forearm forward, hilt low, blade down-forward −15° and 18° to his right. The 3° "kick" is the ignition's recoil, settling in 0.12 s | brief §7.4; M1 memory |
| `V_HEAD_LOW`, `V_HEAD_TURN` | 4.75–6.15 | The helmet lowers 15° and turns 8° right (looking down the blade into the dark), then lifts and turns 7° left toward T4/T5 from 5.60 | dossier: "small head turns carry attention" |
| `V_WALK_LOW` | 6.25–12.55 | Ready guard (§1.2 example 1) | brief §7.4 (see conflict 6 on "tip trailing") |
| `V_WALK_STAND`, `V_WALK_SHIFT`, `V_WALK_LF/RF`, `V_WALK_LPASS/RPASS`, `V_WALK_CLOSE` | walks | Contact stances at ±26–27° hips, passing stances with the swing thigh at +8–10° and tucked 0.35, Root yaw ±1.5 and roll ±1.2–1.5, left arm swing −5 … +10 | `BlenderClips178.DarthVader/Walk` (decoded) |
| `V_DEFLECT_ACROSS / HIGH / BACK / LOW` (+ `_GIVE`) | 6.85–9.95 | Four blade positions, each reached in 6 frames, plus a 2-frame "give" (3–4° along the bolt) | §4.4 |
| `V_PIN_START`, `V_PIN`, `V_PIN_CLOSE` | 10.05–11.40 | Left hand from the hip to up-forward-across at T3; the 7° "closing" flick is the gesture peak | §1.2 example 2; M4 Disorder gesture study (via C6) |
| `V_PUSH_WIND`, `V_PUSH`, `V_PUSH_FOLLOW`, `V_PUSH_RELEASE` | 11.40–12.55 | Hand drawn in at the belly (Left 40, 0, 35) with the torso loaded 8° left; a 5-frame thrust to shoulder height (Left 100.8, 0, 18.9; Root −6, −10: weight forward, twist 10° ≤ 25°); a 5° follow-through; the hand opens and lowers | brief §7.4 |
| `V_B4_STEP_PASS/LAND`, `V_B4_PUSH_STANCE`, `V_B4_SET_PASS`, `V_B4_SET` | 10.55–12.45 | The step to VB, the lunge-push stance (rear leg back 36° on its toe, front 22°, root 2.80), the set step to a short square stance | owner tucked-leg image (stance shape) |
| `V_GUARD_HIGH` | 12.95–13.95 | Blade raised in front of his right shoulder: Right (100, 0, 0), wrist 15. The blade is 66° up, 4° right; hilt (−1.65, 3.7, +1.36), tip (−1.8, 7.5, +3.0) | brief §7.4; the clash frame |
| `V_CATCH_ROOT`, `V_CATCH` | 12.95–13.70 | Square stance, torso 6° right (left shoulder forward), left palm forward at shoulder height toward KC: Left (98.5, 0, 20.3), palm (0.78, 3.62, 15.10) | brief §3.2 |
| `V_FLICK_TURN`, `V_FLICK`, `V_FLICK_FOLLOW` | 13.70–13.95 | The palm turns 35° (forearm twist), then flicks up-forward 14° in 2 frames; 4° follow-through | brief §7.4 |
| `V_WALK_LOW2` | 14.45–17.55 | Second-walk blade: low at his right, tip forward-out near the floor (Right 13.3, 0, 9.1, wrist −2, −23; tip y 0.35) | same as `V_FINAL` |
| `V_RECOVER` | 17.70, 19.57 | Blade raised forward-right one-handed (elevation 50°): the "lift" before the wind-up, and the return after the stroke | — |
| `V_WINDUP_RISE`, `V_WINDUP` | 17.85–18.4333 | Both hands on the hilt in front of the right side of the helmet; the blade up and back over the right shoulder (§4.5) | brief §7.4 (adapted, conflict 4); v264 `a2_duel_pro.png` |
| `V_STROKE_MID`, `V_STROKE_CONTACT` | 18.4833, 18.55 | Mid-stroke (blade forward-up 47°) and K-05 (blade forward-down 22°, 15° to his left, torso 10° left and 6° forward) | §4.6 |
| `V_STROKE_END`, `V_STROKE_SETTLE` | 18.6167–19.20 | Follow-through low across to his left, tip 0.3–0.8 above the floor, root 2.68 (knees "bent" by the tuck), torso 16–20° left and 12–16° forward | brief §7.4 |
| `V_LIFT_A`, `V_LIFT`, `V_RECOVER_MID` | 19.2667–19.45 | The left hand releases; the blade lifts forward and swings back to his right without the pommel crossing the belly (§4.6) | — |
| `V_FINAL`, `V_DEACT_PRESS` | 19.90–24.18 | Chest up (Root +1), head level, blade low at his right with the tip near the floor; the thumb press is 3° | brief §7.4 |
| `V_STROKE_PASS`, `V_STROKE_STANCE`, `V_GATHER(_PASS)`, `V_FINAL_STANCE`, `V_FINAL_PASS` | 17.75–24.18 | Legs of the gather, the stamp and the recovery step | §5.7 |
| `V_BREATH_IN` | additive | Root +1.2, Neck −0.9 (the helmet stays level), shoulders +0.6 | §6 |

## 4. The blade

### 4.1 The hilt and the grip

- **The prop.** Our director supplies its own hilt; the costume `VaderSaber` is hidden by the `CinematicActors104` 310 filter. I author against the geometry of `Vader264Assets.FX.DV264_Hilt`, an existing solid prop (manifest: length 2.4, grip at its origin, emitter at local −Z 1.15, pommel at +Z 1.25, a `left_hand` mark at +Z 0.95).
- **Why it fits.** A two-handed R6 grip needs the two 1-stud fists about 0.95 apart. The costume hilt (1.15 long) cannot take two hands, and `BlenderAssetLibrary086.Vader_SaberHilt` has unknown offsets (⟂C7 G1 may choose it and give its offsets; the formulas below take any values).
- **The grip transform (C2 owns it).**
  - `hilt = RightArm.CFrame · CFrame.new(0, −1, 0)·sV · CFrame.Angles(rad(−45), 0, 0) · Wrist(τ)`.
  - `Wrist(τ) = CFrame.Angles(rad(p), 0, 0) · CFrame.Angles(0, rad(y), 0)`.
  - The grip origin is the centre of the fist's end face.
  - The −45° base angle is v264's proven `SG` (in-hand error 0.0013 in `fluid_after19.json`). With the wrist at zero, the blade runs 45° off the forearm toward the knuckles.
- **Blade and hilt dimensions (sV = 1).** Blade along hilt −Z from 1.15 (emitter) to 1.15 + 3.0 = 4.15 (tip). Left-grip point at hilt +Z 0.95; pommel at +Z 1.25.
  - 3.0 is my length (v264 used 2.8; the costume blade is 5.5): the blade is 60 % of his height. It is long enough to read as the main shape in the clash frame, and short enough that every pose in §3 clears the floor, the helmet and the cape.
  - C4 builds the Beams on this segment and may not lengthen it without re-running §7.

### 4.2 The wrist: a seventh pose channel (⟂C7)

R6 has no wrist, so with a fixed grip every blade change would need a whole-arm swing. The brief asks for "wrist/forearm layers".

The hilt, however, is our own welded prop. Animating its weld C0 by two angles is a real wrist: on a cube fist it reads as the hand turning the hilt.

Specification for C7:
- Poses may carry `Wrist = {p, y}` in degrees.
- Any keys layer whose mask contains `"Right"` (or `"full"`, `"upper"`, `"arms"`) also blends `Wrist`, with the same weight, ease and quaternion slerp as a joint.
- Absent means {0, 0}.
- `C.Blade(τ)` returns the hilt CFrame with the wrist applied. The director writes the weld C0 from it, and the composer's witnesses `{ blade = u }` (a blade point at fraction u, 0 = emitter, 1 = tip) and `{ blade = "lgrip" }` use it.
- Implementation size: an eighth accumulator slot in `Lay.apply` and one CFrame in the director's update.

Measured range: |p| ≤ 50, |y| ≤ 50 everywhere, 23.1°/frame worst step (D5 recovery). The wrist moves the blade a lot for very little body: that is the "economical" Vader the dossier asks for.

### 4.3 The `blade` track

| τ | Real | on (0–1 length) | Ease | Event |
|---|---|---|---|---|
| 0 | 0 | 0 | — | hilt in hand, unlit |
| 4.30 | 4.30 | 0 | hold | **ignite** (L) |
| 4.48 | 4.48 | 1 | out | grown in 0.18 s, fast then settling |
| 21.9833 | 22.80 | 1 | hold | **deactivate** (L) |
| 22.1333 | 22.95 | 0 | in | retracted in 0.15 s, accelerating into the hilt |

- `hand = "Right"` throughout. He never changes hands and never throws the blade.
- The left hand is on the hilt only from τ 17.82 to 19.20 (real 18.57–20.02), as a `hand` constraint aimed at `{ blade = "lgrip" }`.
- The ignition anticipation: the fist rises 4.05–4.2167, settles into `V_IGNITE` at 4.2833, then the thumb press. The blade starts growing at 4.30 at its final angle, so the growing blade is a straight line extending from a still emitter. The 3° kick at 4.3333 is the only hand motion while it grows.
- At 4.39 the blade is 87 % grown (tip (−2.78, 1.36, 7.66) at V0 z 3.5). At 4.48 the tip is at (−2.84, 1.27, 8.05), 1.3 above the floor and 4.5 ahead.
- C1's QA-CAM-11 frame (4.30–4.50) gets a blade from (−2.1, 2.0, 5.2) to (−2.8, 1.3, 8.0) in H. ⟂C1 to centre it.

### 4.4 Guard angles per beat

| Beat (τ) | Blade state | Elevation / azimuth (az + = his left) |
|---|---|---|
| B2 4.48–6.25 | `V_IGNITE`, low forward-right | −15° / −18° |
| B3 6.25–12.55 | `V_WALK_LOW`, low guard | −27° / −25° |
| D1 6.95 across | chest-high, across to his left | +10° / +62° |
| D2 7.30, D5 9.55 high | diagonal up-left in front of the face | +51° / +52° |
| D3 7.90 back | rising backhand, up-left | +31° / +63° |
| D4 9.15 low | down-left across the thighs | −26° / +56° |
| B5 12.95–13.95 | `V_GUARD_HIGH`, upright in front of the right shoulder | +66° / −4° |
| B6 14.45–17.55 | `V_WALK_LOW2`, low at his right, tip near the floor | −26° / −33° |
| B7 18.10–18.4333 | wind-up, up and back over the right shoulder | +50° / −120° |
| K-05 18.55 | forward-down, slightly left | −22° / +15° |
| 18.6167–19.20 | follow-through, low across to his left | −36° / +57° |
| 19.90–22.13 | `V_FINAL`, low at his right | −26° / −33° |

### 4.5 Blade versus his own body, helmet and cape (QA-ANI-12)

Measured on every real frame while `on` > 0.01 (blade segment emitter → tip, with the 3.0 length × on):

| Against | Minimum clearance | At (real) |
|---|---|---|
| Torso | 1.32 | 9.18 (D4) |
| Right leg | 1.13 | 9.18 |
| Left leg | 1.40 | 9.40 |
| Left arm (one-handed frames only) | 0.57 | 20.10 (the release) |
| Helmet (dome ellipsoid + skirt box) | **0.53** | 18.65 (the wind-up top) |
| Cape volume | **1.84** | 18.30 |
| Floor (tip y) | 0.08 | 11.83 (the push dip, root 2.80) |

The blade never enters his body, helmet or cape.

**The R6 problem behind the wind-up.**
- A two-handed grip on R6 is confined to a lens about 0.6 wide around his centre line, because both palms must stay within 1.58 of shoulder pivots 2 studs apart.
- Hands therefore reach about y 4.9 at most, and the helmet dome reaches y 5.5 over x ±1.09.
- So the hands cannot go above the head, and a blade "back over the head" would pass through the helmet.
- The wind-up instead puts both hands in front of the right side of the helmet (hilt (−0.74, 4.90, +0.53)) with the blade up and back over the **right shoulder**. The blade passes the helmet's right edge with 0.53 to spare and the cape top with 1.8 (conflict 4).

**The hilt itself (grip to pommel, the part outside the fists).**
- It stays out of the torso except:
  - one stroke frame (real 19.267, 0.28 deep) and 2 more at 0.12–0.13, where both fists sweep past the belly armour at 23°/frame;
  - 13 follow-through frames at 0.06–0.08, with the left fist resting on the belt;
  - 2 frames at the release (20.117–20.133, 0.16 and 0.12).
- These are hand-on-hilt contacts, not the blade. Conflict 8 asks C8 to treat the two-handed window as a declared hand contact.
- The release path was re-ordered for this: the arm lifts first with the wrist held, then the wrist turns (`V_LIFT_A` → `V_LIFT`). The naive path drove the pommel 0.32 into the belly.

### 4.6 The cape (costume kept; ⟂C7)

- The double's cape is the continuous mesh hinged on `CapeSpring089` (`HeavyCape100`). `CapePhysics089` registers every Humanoid model added to workspace and, for `Hero == "DarthVader"`, drives the cape from root displacement as well as velocity. So if the double keeps its motor and attributes, his walk swings the cape back on its own. G1 confirms (⟂C7).
- **Posing that clears the attachment** (dossier): no arm goes behind vertical (largest Left X 167° at the pin flick, largest Right X 144.8° at the wind-up), and every raised arm stays in front of the hinge.
- Measured against a rigid cape, the rear leg at toe-off reaches 0.35 into the cape's lowest 1.3 studs (worst real 18.567, the gather step). A swinging cape removes this.
- **Fallback if the spring does not run on the double:** the director sets the hinge C0 pitch each frame to `capePitch = clamp(4.5°·|v_root,xz| + kick, 0, 24°)`, smoothed with 0.25 s, plus decaying kicks:
  - +8° at τ 11.80 (push), 0.5 s;
  - +6° at 13.35 (catch ring), 0.6 s;
  - +10° at 18.55 (stroke), 0.4 s;
  - +5° at each walk-2 footfall, 0.3 s.

  This is presentation only. At walk speed (2.8 studs/s) it gives 12.6°, enough to clear the toe-off leg.

## 5. Beat-by-beat performance

Coordinates are H (floor y 0; Vader faces +z). Times are real t with τ in brackets where they differ.

### 5.1 Footfalls and plants (K-07)

Every footfall below is a brief event, a declared C2 event, or both. Plant witnesses and handovers:

- **Heel plant** (`heel_*`, y 0) from heel strike until the hip passes over the foot.
- **Toe plant** (`toe_*`) from then until lift.
- **Flat sole plant** for the standing stances.
- **Handover rule.** Handovers happen where the leg is vertical, so heel, sole and toe witnesses are simultaneously on the floor. They are hard (blendOut 0 → blendIn 0, the 323 pass-2 lesson). Landings blend in over 1 frame and lifts blend out over 2.
- **Final stance.** The final stance hands over to sole plants at y 0.083, the sole-centre height of a leg pitched 9.6°, so the lowest edge touches.

| Footfall | Real (τ) | Foot | Sole centre (x, z) | Plant windows (τ) | Event |
|---|---|---|---|---|---|
| start | 0 | both | (±0.55, 3.50) | R sole 0–6.10, toe 6.10–6.90; L sole 0–6.15 | V0 = VA − 4·L1 |
| 1 | 6.70 | L | (0.55, 5.60) | heel 6.70–7.0583, toe –7.65 | steps (brief) |
| 2 | 7.45 | R | (−0.55, 7.70) | heel 7.45–7.8083, toe –8.40 | steps |
| 3 | 8.20 | L | (0.55, 9.80) | heel 8.20–8.5583, toe –9.15 | steps |
| 4 | 8.95 | R | (−0.55, 11.90) | heel 8.95–10.05, toe 10.05–12.25 | steps |
| 5 | 9.70 | L | (0.55, 11.90) closing | heel 9.70–10.05, sole –10.55 | steps; root stops at VA 11.90 by 10.05 |
| 6 | 10.95 | L | (0.55, 13.90) | heel 10.95–14.175, toe –14.75 | step (brief) |
| 7 | 12.45 | R | (−0.55, 12.90) set step | toe 12.45–14.10 | **stepSet** (new, C2; ⟂C5 soft footstep) |
| 8 | 15.30 (14.55) | R | (−0.56, 15.96) | heel –14.9083, toe –15.50 | steps (brief) |
| 9 | 16.05 (15.30) | L | (0.48, 18.01) | heel –15.6583, toe –16.25 | steps |
| 10 | 16.80 (16.05) | R | (−0.71, 20.07) | heel –16.4083, toe –17.00 | steps |
| 11 | 17.55 (16.80) | L | (0.32, 22.13) | heel –17.1583, toe –17.75 | steps |
| 12 | 18.30 (17.55) | R | (−0.81, 24.19) | heel 17.55–18.25 | steps |
| 13 | 18.85 (18.10) | L | (0.29, 23.79) gather | toe 18.10–19.40 | **gather** (new) |
| 14 | **19.30 (18.55)** | R | (−0.81, 26.24) stamp | heel 18.55–19.95, sole –24.18 | **stamp = K-05** (new) |
| 15 | 20.47 (19.6533) | L | (0.29, 25.57) recovery | toe –19.95, sole –24.18 | **recoverStep** (new) |

- **Durations.** Every plant lasts at least 0.30 s (18 frames) against the brief's 3-frame minimum. There are no slides.
- **Reach.** The 30 windows were checked against the layered pose at 12 samples each (`check2.py`).
  - Heel phases fit with 0.04–0.13 of tuck (reads as a knee bend; the B4 front foot tucks 0.34).
  - Toe-off phases end 0.08–0.22 beyond leg length, so the composer's foot lock (`rootReach`, cap 1.0·sV, eased over 0.15 s) lowers the root by at most 0.22. This is the heavy settle the 323 build log calls "a knee bend, not a drop".
  - No window needs a slide.

### 5.2 B0–B2: the dark, the ignition, the mask (0.00–6.40)

- **Root and pose.** The root holds at V0 (0, 3.0, 3.5) to 6.10. `V_DARK_STAND` holds under the breath layer (§6), with the first breath at 2.80. There is no other motion: in the dark, stillness and breathing are the threat, and nothing visible jitters.
- **Ignition** (brief L 4.30, 0.18 s):

| Phase | Real (= τ) | Frames | Motion |
|---|---|---|---|
| Anticipation | 4.05–4.2167 | 10 | Right fist lifts and comes forward 14°, wrist −6 (`V_IGNITE_PRE`, smooth) |
| Set | 4.2167–4.2833 | 4 | Into `V_IGNITE` (out): forearm forward, blade line fixed, Root turns 3° left to open the right side |
| Ignite | 4.30–4.48 | 11 | Blade grows (track); the fist kicks 3° (4.3333) and settles by 4.45 |
| Hold | 4.48–6.00 | — | `V_IGNITE` + breath; head layer below |

- **Head.**
  - The helmet lowers 4.30–4.75 to `V_HEAD_LOW` (−15 pitch, −8 yaw): he looks down his own blade into the hall. It holds through S03's tilt from the blade to the mask.
  - At **5.60** (headTurn) the helmet lifts and turns 7° to his left over 0.55 s (smooth) to `V_HEAD_TURN`, toward the standing defenders T4/T5.
  - The look constraint then takes over at 6.15, with lead 4, maxYaw 30 and rootShare 0. This is the dossier's "small head turn precedes the action": the first step lifts at 6.15, right after the turn ends.

### 5.3 B3: the walk and the five deflections (6.40–10.20)

**Root.** One keys run (Hermite), real = τ:

| τ | z | y | Note |
|---|---|---|---|
| 6.10 | 3.50 | 3.00 | weight shift onto the right foot (Root Z −2 in the pose) |
| 6.70 | 4.55 | 2.95 | footfall 1, `in2` start (accelerates from rest) |
| 7.075 / 7.45 | 5.65 / 6.65 | 3.00 / 2.95 | passing / footfall 2 |
| 7.825 / 8.20 | 7.75 / 8.75 | 3.00 / 2.95 | |
| 8.575 / 8.95 | 9.85 / 10.85 | 3.00 / 2.95 | |
| 9.40 / 9.70 | 11.62 / 11.84 | 2.99 / 2.97 | decelerating into the closing step |
| 10.05 | 11.90 (VA) | 3.00 | stop (`out`) |

- Steady speed is 2.8 studs/s.
- The y alternation (2.95 at footfall, 3.00 at passing) is the heavy 0.05 footfall dip. The Hermite clamp at height extrema keeps it free of overshoot.
- The legs follow the walk layer (Root, Left, legs). Plants own the stance legs; contact keys sit within 1–6° of the plant solutions, so plant blend edges cannot pop.

**Deflections: a mask {Right} layer (+wrist) on top of the ready guard, plus a ≤ 5° Root-yaw additive.** The walk layer never sees them: the stride is unbroken by construction.

| | Anticipation (frames) | Contact (= brief) | Give | Recovery | Pose | Torso support |
|---|---|---|---|---|---|---|
| D1 | 6.85–6.95 (6, smooth3) | **6.95** | 6.95–6.9833 (2) | holds across to 7.20 | ACROSS | +4° left |
| D2 | 7.20–7.30 (6) | **7.30** | to 7.3333 | 7.3333–7.60 (16) to ready | HIGH | −2° |
| D3 | 7.80–7.90 (6) | **7.90** | to 7.9333 | to 8.25 (19) | BACK | +5° |
| D4 | 9.05–9.15 (6) | **9.15** | to 9.1833 | holds LOW to 9.45 | LOW | +3° |
| D5 | 9.45–9.55 (6) | **9.55** | to 9.5833 | to 9.95 (22) to low guard | HIGH | −3° |

- Every deflection is 6 frames of wrist-and-forearm, inside the owner's 4–8 frame strike window, with smooth3 arrival. The worst right-arm step is 18.6°/frame.
- The blade arrives **at rest** in the bolt's line one frame before the bolt does, and the bolt pushes it 3–4° (the give). He places the blade; he does not swat. This is economy as a visible decision.
- D1→D2 runs straight from one blade position to the next (0.35 s apart) without returning to the ready guard.

**Deflection points (⟂C3: bolt targets; C3 owns the bolts).**
- The DP is the blade point where the blade crosses his sagittal plane (x = root x), or u 0.45 where it does not cross.
- Values below are at the nominal root, sV = 1, layered pose, before the breath additive (≤ 0.05).
- I recommend C3 set each `bolts[i].deflect = { blade = u }` and let the composer resolve the point at compile, so the bolt meets the blade exactly whatever the final root (⟂C7). The listed points are the nominal values for the ≤ 0.15 tolerance.

| D | τ | Root z | Blade emitter → tip | u | DP (H) | DP ahead of root | Blade velocity before contact (studs/s) | Suggested outgoing |
|---|---|---|---|---|---|---|---|---|
| D1 | 6.95 | 5.28 | (−0.20, 3.08, 7.31) → (2.38, 3.62, 8.73) | 0.45 | (0.96, 3.32, 7.95) | 2.67 | (+16, +4, −10) moving to his left | up-left into the +x wall |
| D2 | 7.30 | 6.25 | (−0.44, 3.66, 8.10) → (1.05, 5.98, 9.27) | 0.29 | (0.00, 4.34, 8.44) | 2.20 | rising | up into the ceiling |
| D3 | 7.90 | 7.95 | (−0.29, 3.49, 9.88) → (2.05, 5.10, 10.83) | 0.12 | (0.00, 3.69, 9.99) | 2.04 | (+10, +6, −6) sweeping left and up | **back to C2's top edge (5.3, 2.4, 25.0): K-02 at 8.05** |
| D4 | 9.15 | 11.25 | (−0.16, 2.09, 13.17) → (2.22, 0.87, 14.51) | 0.45 | (0.91, 1.54, 13.77) | 2.52 | to his left | down-left into the floor |
| D5 | 9.55 | 11.75 | (−0.51, 3.67, 13.59) → (0.90, 6.03, 14.80) | 0.36 | (0.00, 4.52, 14.03) | 2.27 | rising from low | up-right into the −x wall |

- D3's rebound runs from (0, 3.69, 9.99) to (5.3, 2.4, 25.0): 15.9 studs in 0.15 s, so about 106 studs/s (C3/C4 choose the bolt speed).
- The deflecting blade is on his left of centre for D1/D4, so the outgoing bolts there leave toward +x. The −x camera side (S05) sees each flare framed by his body and blade, not hidden behind him.

### 5.4 B4: the pin, the step, the push, the release (10.20–12.60)

**The pin** (mask {Root, Left}; T3 owned by C3):

| Phase | Real (= τ) | Detail |
|---|---|---|
| Anticipation | 10.05–10.2667 (pinRaise 10.30 ± 0.05) | Hand turns up and comes forward from the hip (`V_PIN_START`, Left 45, 0, 12) |
| Action | 10.2667–10.40 (8 frames, smooth3) | Arm to `V_PIN` (160.3, 0, 34.1), palm at T3's ceiling point; aim error 3.6° |
| **Gesture peak** | **10.4333** | `V_PIN_CLOSE`: a 7° upward "closing" flick (2 frames) |
| Response | ≥ 10.4667 | T3 leaves the floor (C3); back on the ceiling at **10.55** (K-03, L) |
| Hold | 10.55–11.40 | Hand steady (aim 2.9–3.4°), helmet up at T3 (look 10.25–11.05) while he steps forward beneath |

- The `hand` row (Left at `t3.chest`, 10.3667–11.45) lets the palm track C3's actual T3 path at any staging.
- Cause, then response: the hand stops (10.40), closes (10.4333), and the body flies 2 frames later.

**The step to VB.**
- The left foot lifts at 10.55, after the pin lands (never two actions in a blink), and lands at **10.95** at (0.55, 13.90).
- The root travels 11.90 → 13.15 (in2 then out), dropping to 2.85 into the lunge-push stance: rear (right) leg 36° back on its toe, front leg 22°.

**The push** (pushWind 11.55, push L 11.80):

| Phase | Real (= τ) | Frames | Detail |
|---|---|---|---|
| Wind | 11.40–11.55 | 9 | The hand leaves the pin and comes in to the belly (`V_PUSH_WIND`); torso loads 8° left; root eases back 0.10 |
| Tension hold | 11.55–11.7167 | 10 | Still: the audience reads the load |
| **Thrust** | 11.7167–**11.80** | 5 (smooth3) | Palm to shoulder height (`V_PUSH`); torso 6° forward, 10° right (twist 10 + 8 = 18° ≤ 25°); root forward 0.25 and down 0.06; palm at (0.71, 3.38, 15.07) |
| Response | ≥ 11.8333 | — | T4/T5 launch (C3); walls 12.05/12.10 |
| Follow | 11.80–11.85 | 3 | 5° more reach; then held to 12.0667 |
| **Release** | 12.0667–12.1333 | 4 | The hand opens and lowers (`V_PUSH_RELEASE`); **T3 drops at 12.20** (≥ 2 frames later), his attention gone (conflict 3) |

- The worst left-arm step in the thrust is 24.9°/frame (11.4833 real, in the wind). This is the small cause.
- The large effect (two bodies across the hall) is C3's and C4's.

**The set step.** The right foot lifts at 12.25 and lands at **12.45** at (−0.55, 12.90). The root rises to VB (0, 3.0, 13.40) by 12.70, giving a short square stance (feet 1.0 apart in z) for the clash. "Turns square to the charge" is this step plus Root yaw back to −6.

### 5.5 B5: the guard and the Force catch (12.60–14.10; slow motion 12.85–13.90)

| Phase | Real | τ | Detail |
|---|---|---|---|
| Blade rises | 12.55–13.13 | 12.55–12.95 | `V_WALK_LOW` → `V_GUARD_HIGH` (smooth, 85° of arm in 0.4 τ). In slow motion this is the "red light slides across" moment: the rising blade lights the charging opponent from below |
| Guard held | 13.13–13.70 | 12.95–13.08 | Blade upright; helmet tracks the leaping opponent (look at `target.head`, lead 3) |
| **Palm rises** | 13.70–**14.0167** | 13.08–**13.3167** | Left (3, 0, −7) → `V_CATCH` (98.5, 0, 20.3), `out` ease (decelerating arrival reads as "stop"); worst 20°/τ-frame, well under QA-ANI-19 |
| **K-01** | **14.05** | **13.35** | Opponent frozen at KC (C3), 2 frames after the palm stops. Hold 3: τ frozen |

**The clash frame (14.05; ⟂C1 composes, QA-CAM-10).**
- Vader root (0, 3, 13.40); palm (0.78, 3.62, 15.10), 3.56 from KC's root.
- Blade hilt (−1.65, 3.7, 14.76), tip (−1.79, 7.46, 16.44): upright, 66°, on his right side.
- From a −x lens the blade is the nearer red diagonal from his shoulder up toward the space before the opponent. In screen space (z, y) it passes 1.11 from the palm, never across it ("nothing occluding the palm").
- The blade is 4.2 from KC's root, so it cannot touch the opponent at any scale ≤ 2.0.
- ⟂C3: the opponent's cocked fist must stay ≥ 2.0 from the palm point (0.78, 3.62, 15.10), i.e. their fist z ≥ 16.9 at KC's height. It must stay ≥ 1.0 from the blade segment above.

### 5.6 B6: the hold, the flick, the second walk (14.10–18.40)

| Phase | Real | τ | Detail |
|---|---|---|---|
| Hold | 14.10–14.45 | 13.35–13.70 | Palm steady; noise layer on Left, amp 0.6°, 3 Hz, the brief's ≤ 2° effort tremor. Nothing else moves |
| Turn | 14.45–14.5833 | 13.70–13.8333 | Forearm twists 35° (palm turning), smooth |
| **Flick peak** | **14.6167** | **13.8667** | 2 frames up-forward 14° (`V_FLICK`), Root 1° more forward |
| Throw | **14.65** (L) | 13.90 | Opponent flung (C3), 2 frames after the peak |
| Follow-through | 14.65–14.73 | 13.90–13.95 | 4° more; then the arm lowers by 14.30 τ; root 13.40 → 13.75 by τ 14.10 (the flick's weight moves forward into the first step) |
| Blade lowers | 14.70–15.20 | 13.95–14.45 | `V_GUARD_HIGH` → `V_WALK_LOW2` |
| Walk | 15.30–18.30 | 14.55–17.55 | Five footfalls (§5.1), L2 = 2.06, 2.75 studs/s; the root drifts laterally to x −0.26 for the strike line |

- The helmet stays on the rising opponent (look at `target.head`, lead 3, to 18.40).
- The breath layer runs through the walk (in at 16.80).
- The brief's oppKneel (16.20–16.90) happens in front of him; he does not react. That is inevitability.

### 5.7 B7: the wind-up, the stroke, the hold, the recovery (18.40–20.20)

**Feet.**
- The right foot lands at 18.30 (τ 17.55).
- The left foot **gathers** to just behind it at 18.85 (τ 18.10, sole z 23.79) while the arms rise.
- The right foot **stamps** forward at **19.30** (τ 18.55, z 26.24) with the stroke: a lunge into the cut, root 24.07 → VS 25.26 in 0.30 τ-s (a 4 studs/s surge after a 1.9 studs/s gather).
- **Why the stamp exists.** The brief's 5 walk-2 steps cannot carry him VB → VS: with a staggered start, 5 footfalls give about 3.5 strides of root travel, so a 13.5-stud walk would need 3.5-stud strides, hips over 60°, which R6 cannot do. The gather and the stamp add the missing travel inside the stroke, where a step belongs anyway (conflict 2).

**Arms (upper layer; left hand on the hilt τ 17.82–19.20):**

| Phase | Real | τ | Frames | Detail |
|---|---|---|---|---|
| Lift | 18.30–18.45 | 17.55–17.70 | 9 | One-handed raise to `V_RECOVER` (blade forward-up): **windUp 18.45** |
| Two hands | 18.45–18.60 | 17.70–17.85 | 9 | `V_WINDUP_RISE`; the left hand meets the hilt (weight 0 → 1 over 17.82–17.90; reach residual ≤ 0.05) |
| Wind-up | 18.60–18.85 | 17.85–18.10 | 15 | To `V_WINDUP` (hands front-right of the helmet, blade up-back over the right shoulder, chest up 4°, torso 6° right) |
| **Held** | 18.85–**19.1833** | 18.10–**18.4333** | 20 | Readable wind-up; the gather lands inside it; the root keeps creeping forward (no dead hold) |
| **Stroke** | **19.1833–19.30** | 18.4333–18.55 | **7** | `in2` to `V_STROKE_MID` (3 frames, blade forward-up), linear to `V_STROKE_CONTACT` (4 frames). Worst steps: Right 23.6, Left 29.3 (the left fist following), Root 8.2, Neck 5.7 °/frame. All ≤ 30, so no snap declared |
| **K-05** | **19.30** | **18.55** | hold 4 | Blade point u 0.90 at (0.60, 2.01, 30.20) vs C3 nominal guard (0.60, 2.30, 30.20): 0.29 of re-aim for the strike row (≈ 4°) |
| Follow-through | 19.3667–19.4333 | 18.55–18.6167 | 4 | `V_STROKE_END` (`out`): blade sweeps down-left in front of the opponent, root drops to 2.68 and comes 0.18 forward (weight through) |
| Settle | –19.80 | –18.9833 | 22 | `V_STROKE_SETTLE`: blade low across, tip 0.8 above the floor ("recovery to 19.80") |

**No penetration, no exit (K-05).**
- At contact the tip is at (0.68, 1.89, 30.47): 0.27 past the guard plane and 0.03 short of C3's chest front plane (guard 0.30 ahead of the chest).
- After the hold the blade only retreats: the tip at 18.6167 is at z 28.50, 2 studs in front of them.
- The blade never reaches the far side of any opponent whose torso starts at z ≥ 30.47.
- **Contact fraction.** I place contact at u = 0.90, the blade's outer tenth, not its middle. A straight blade touching a front surface at the middle would carry 1.5 studs of blade beyond the touch point into the body. The rule "never more than 0.25 inside" forces the contact onto the outer part, which is also the cutting part of a real sword (conflict 5).

**Recovery and the final stance.**
- 19.20 τ (real 20.02): the left hand releases (weight 0 by 19.20).
- 19.2667: the hands lift with the wrist held, so the pommel clears the belly.
- 19.35–19.57: the wrist turns and the blade swings up and back to his right one-handed.
- The left foot recovers to (0.29, 25.57) at **20.47** (τ 19.6533); the root rises to 3.0 at z 25.905, centred between the feet.
- 19.90 τ (real 20.72): `V_FINAL`.

### 5.8 The final image and the dark (20.20–25.00)

| Real | τ | Detail |
|---|---|---|
| 20.22–21.37 | 19.40–20.55 | Helmet down at the fallen opponent (look at `target.head`, maxPitch 50) |
| 20.60 | 19.7833 | Breath in (C5) |
| **21.40** | **20.5833** | **headRise**: the look ramps (0.35 s) to the S12 lens point (2.4, 1.6, 40.4) ⟂C1. Small (≤ 20° yaw, ≤ 25° pitch), chest up |
| 22.40 | 21.5833 | Breath in |
| 22.72–22.77 | 21.90–21.95 | Thumb press: Right +2.7°, wrist −2° (`V_DEACT_PRESS`, out) |
| **22.80–22.95** | 21.9833–22.1333 | **deactivate**: blade retracts (track); the hand settles back by 22.10 τ |
| –25.00 | –24.1833 | Breath-out only; the composed stance (dossier: end on a composed stance, no flourish) |

## 6. The breath layer (⟂C5 times)

- **Pose.** An additive keys layer on {Root, Neck, Right, Left} (+ wrist, unused). `V_BREATH_IN` = Root X +1.2 (the chest rises), Neck −0.9 (cancels the pitch at the helmet, which stays level: the stable focal shape), shoulders lifted 0.6° each. All channels are ≤ 1.2°, under the brief's 2°.
- **Rhythm.** C5's: in 1.2 s (`smooth`), out 1.6 s (`smooth`), or until the next "in", whichever comes first.
- **In-starts (real → τ):** 2.80, 5.60, 8.40, 11.20, 14.00 (→ 13.30, inside the catch), 16.80 (→ 16.05), 20.60 (→ 19.7833), 22.40 (→ 21.5833).
- **The gap 16.80 → 20.60 is deliberate.** The last "in" before the stroke ends at real 18.00. The out-breath ends at 19.53 (τ 18.7833), so his chest is still through the stroke and the C5 hush [19.18, 19.30).
- **Visibility.**
  - At rest the 1.2° chest lift moves the helmet less than 0.02 and the shoulders about 0.03: visible as life, never as a wobble.
  - In the walk it rides on the stride without fighting the plants: Root rotation, not translation.
- **Slow motion.** The layer is in τ, so in slow motion the chest slows with the world while C5's sound runs on real t. The 14.00 breath is keyed at τ 13.30 so its start coincides on screen. ⟂C5 if the listening pass wants the sound slowed too.

## 7. Owner-standard proofs and offline QA

**Crouches** (QA-ANI-08: hip roll â‰¤ 20Â° whenever the root is more than 0.6 below standing). Vader never crouches that deep. His lowest root is 2.68 (0.32 below standing, the stroke follow-through). Every lowered stance gets its height from leg pitch and the R-31 tuck, never from splaying: hip roll is 3â€“4Â° everywhere. The lunge-push stance (root 2.80, rear leg 36Â° back on its toe, front leg 22Â° with a 0.34 tuck) is the owner image's shape: one leg near vertical, one pitched, both tops sinking into the torso.

**Kicks.** None. He throws no kicks. The stamp is a step, not a strike.

**Strikes** (owner 4â€“8 frames; QA-ANI-01/02):

| Strike | Anticipation | Strike frames | Contact | Hold | Recovery to a planned state |
|---|---|---|---|---|---|
| Deflections D1â€“D5 | 6 frames each (blade into line) | â€” (the blade is placed) | brief times | 2-frame give | 0.22â€“0.37 s back to the ready guard |
| Pin gesture | 0.2167 s | 8 + 2 (close) | 10.4333 peak â†’ T3 10.55 | held 0.85 s | push wind |
| Push | 0.15 s wind + 0.1667 s held tension | 5 | 11.80 | 3-frame follow, 0.27 s held | 4-frame release, 0.42 s to stand |
| Catch | 0.24 Ï„-s rise (0.32 s real) | `out` arrival | 14.05 | brief hold 3, then 0.35 s held | turn, flick |
| Flick | 0.1333 s turn | 2 | 14.6167 â†’ throw 14.65 | â€” | 0.4 s lowering into the walk |
| Stroke | 0.73 s wind-up (brief), incl. 20 held frames | **7** (3 + 4) | 19.30 | brief hold 4 | 0.43 s follow-through and settle to 19.80, then 0.9 s recovery |

**Offline measurement** (`check.py`, every real frame 0â€“25.00 through the Ï„ map, pre-constraint):

| Measure | Result |
|---|---|
| Joint steps > 30Â°/frame (QA-ANI-01) | **0** (all seven channels) |
| Worst steps | Left 29.3 (19.2333, the stroke), Right 27.2 (20.1333, the release), Wrist 23.1 (15.4667, the blade lowering after the throw), RLeg 12.2, LLeg 10.4, Root 8.2, Neck 5.7 |
| Declared snaps | none needed |
| HRP rotation | constant yaw 180; no spins to declare |
| QA-ANI-19 (slow window, per Ï„-frame) | â‰¤ 20Â° (the palm's `out` arrival) |
| Blade vs own body, helmet, cape | â‰¥ 0.53 (Â§4.5) |
| Tip vs floor | â‰¥ 0.08 |
| Two-hand reach residual (weight â‰¥ 0.5) | âˆ’0.28 â€¦ +0.05; worst is one stroke frame (19.267) where the slerped arms bring the grip 0.28 inside arm length, so the left fist overshoots the hilt for 1 frame at 23Â°/frame |
| Plant reach | Â§5.1: toe-off drops â‰¤ 0.22 by the foot lock; no unreachable plant |
| Contacts (s_t = 1, nominal C3 witness) | K-05: u 0.90 point 0.29 below the guard (re-aimed by the strike row); tip 0.03 short of the chest front |
| Gesture â†’ response | pin 10.4333 â†’ 10.4667; push 11.80 â†’ 11.8333; release 12.1333 â†’ 12.20; catch palm 14.0167 â†’ 14.05; flick 14.6167 â†’ 14.65. All â‰¥ 2 frames (QA-ANI-18) |

**What v264 got wrong, and how this avoids it** (`anim/previs/fluid_before.json` â†’ `fluid_after19.json`, `CONTRACT.md`, `a2_duel_pro.png` viewed):

| v264 fault | Here |
|---|---|
| 102 frames over 30Â°, a 113Â° right-arm pop | 0 over 30, worst 29.3 |
| Oscillating 7â€“17 Hz "jitter" accents (removed in fluid pass) | One 3 Hz 0.6Â° tremor (the catch hold); all accents are single eased keys |
| One-to-two-frame left-hand switches onto the hilt (fixed to â‰¥ 0.1 s) | The left hand joins over 0.08 s on a pose already within 0.05 of the grip, and leaves over 0.15 s |
| The blade grazed the foe for 1 frame at 33.03 | The blade meets the guard exactly once, at 19.30, by a strike row with a 4-frame hold; before and after it is â‰¥ 0.9 clear (Â§5.7) |
| 9 cuts on contacts | C1's job; my events are listed for C1 |
| Blade read as a tube (glow shells) | C4 builds Beams; I only fix the segment |
| Hilt pitched âˆ’45Â° in the hand | Kept as the base, plus the wrist channel, so deflections need no whole-arm swings |

## 8. Scale adaptation

**His scale sV.** See Â§1.3. The one-line default is to regenerate at the measured sV.

**The opponent's scale s_t (âŸ‚C3).**
- VS = guard witness âˆ’ (0.86Â·sV lateral, 4.94Â·sV forward).
- L2 = (VS_z âˆ’ 13.74Â·sV-relative start) / 5.6.
- The contact height mismatch is handled by the K-05 strike row (window 0.10, re-aim â‰¤ 15Â°).
- Worked values with an illustrative guard model (guard z = 31.0 âˆ’ 0.8Â·s_t, y = 2.3Â·s_t; C3 replaces it):

| s_t | Guard (x, y, z) | VS (x, z) | L2 | Height re-aim | Status |
|---|---|---|---|---|---|
| 0.8 | (0.60, 1.84, 30.36) | (âˆ’0.26, 25.42) | 2.09 | âˆ’2.4Â° (lower) | ok |
| 1.0 | (0.60, 2.30, 30.20) | (âˆ’0.26, 25.26) | 2.06 | +4.3Â° | ok |
| 1.3 | (0.60, 2.99, 29.96) | (âˆ’0.26, 25.02) | 2.01 | +14.5Â° | ok (at the limit) |
| 1.6 | (0.60, 3.68, 29.72) | (âˆ’0.26, 24.78) | 1.97 | +25Â° | **fails** unless C3 lowers the guard |
| 2.0 | (0.60, 4.60, 29.40) | (âˆ’0.26, 24.46) | 1.91 | +37Â° | **fails** unless C3 lowers the guard |

Default (conflict 7): C3 keeps the K-05 guard witness at y â‰¤ 3.0 for every scale, using a deeper kneel and the guard held low across the chest for big targets. Above 2.0 the result is reported, as in 323.

## 9. What C2 hands to other chapters

| To | What |
|---|---|
| âŸ‚C1 | The ignition blade segment (Â§4.3); the clash-frame positions (Â§5.5); the stroke and stamp at 19.30 (VS (âˆ’0.26, 25.26)); the final stance (âˆ’0.26, 25.905) and the headRise target = the S12 lens |
| âŸ‚C3 | DPs D1â€“D5 as `{ blade = u }` (Â§5.3); the palm point at K-01 and the 2.0 / 1.0 fist rules; the K-05 guard witness name `guard`, â‰¥ 0.30 in front of the chest, at y â‰¤ 3.0; the pin palm direction; T3's lift starting â‰¥ 10.4667; T4/T5 launch â‰¥ 11.8333; T3 drop at 12.20 after the release gesture |
| âŸ‚C4 | The blade segment (emitter 1.15, length 3.0 at sV) on the hilt frame `C.Blade(Ï„)`; ignition and retraction curves; the push palm (0.71, 3.38, 15.07) at 11.80 and the catch palm (0.78, 3.62, 15.10) at 14.05 as Force-ripple origins; the stroke contact point |
| âŸ‚C5 | Footstep events (15 footfalls incl. stepSet, gather, stamp, recoverStep); breath in-starts Â§6; the stamp coincides with the stroke contact |
| âŸ‚C7 | The wrist channel; `C.Blade`; the `{ blade = u }` and `{ blade = "lgrip" }` witnesses; `actor = "t3"` targets; the hilt prop (`DV264_Hilt`) and grip; the cape check and fallback rule; regeneration at the measured sV |
| âŸ‚C8 | Probes: blade vs own helmet and cape (ellipsoid + boxes, Â§4.5); the two-hand window 17.82â€“19.20 as a declared hand-on-hilt contact for QA-ANI-12; the wrist channel in QA-ANI-01 |

## 10. Complete data (323 schema with the brief §9.3 deltas)

Conventions this data relies on (⟂C7):
- `space = "hall"` (H, static);
- the actor key is `vader`;
- the 7th pose channel is `Wrist` (§4.2);
- witnesses `{ blade = u }` / `{ blade = "lgrip" }` resolve through `C.Blade(τ)`;
- `actor = "t3"` addresses the extra;
- target witnesses `head`, `chest`, `guard` and the T3 witnesses `head`, `chest` are C3's.

Times are τ. Four-decimal values are real-frame τ, which `snapT` keeps.

The data was emitted by `gen.py` → `emit.py` and checked by `check.py` / `check2.py`. Phase C regenerates it if G1 changes sV.

### 10.1 `poses` (Vader part)

```lua
-- poses (Vader part). Joint values: torso-space degrees {X, Y, Z[, tx, ty, tz]}; Wrist = {pitch, yaw} of the hilt in the fist (C2 3.4)
return {
    V_DARK_STAND = { Root = { -2, 0, 0 }, Neck = { -5, 0, 0 }, Right = { 8, 0, 10 }, Left = { 3, 0, -7 }, RLeg = { 0, 0, 3 }, LLeg = { 0, 0, -3 }, Wrist = { 0, 0 } },
    V_IGNITE_PRE = { Root = { -2, 0, 0 }, Neck = { -6, 0, 0 }, Right = { 22, -6, 12 }, Left = { 3, 0, -7 }, RLeg = { 0, 0, 3 }, LLeg = { 0, 0, -3 }, Wrist = { -6, 0 } },
    V_IGNITE = { Root = { -2, 3, 0 }, Neck = { -7, 0, 0 }, Right = { 32, -10, 14 }, Left = { 2, 0, -8 }, RLeg = { 0, 0, 3 }, LLeg = { 0, 0, -3 }, Wrist = { 0, 0 } },
    V_IGNITE_KICK = { Root = { -2, 3, 0 }, Neck = { -7, 0, 0 }, Right = { 29, -10, 15 }, Left = { 2, 0, -8 }, RLeg = { 0, 0, 3 }, LLeg = { 0, 0, -3 }, Wrist = { 3, 0 } },
    V_HEAD_LOW = { Neck = { -15, -8, 0 } },
    V_HEAD_TURN = { Neck = { -4, 7, 0 } },
    V_WALK_LOW = { Right = { 23, -15, 16 }, Wrist = { 0, 0 } },
    V_WALK_LOW2 = { Right = { 13.3, 0, 9.1 }, Wrist = { -2, -23 } },
    V_WALK_STAND = { Root = { -2, 0, 0 }, Left = { 3, 0, -7 }, RLeg = { 0, 0, 3 }, LLeg = { 0, 0, -3 } },
    V_WALK_SHIFT = { Root = { -2, 0, -2 }, Left = { 3, 0, -7 }, RLeg = { 0, 0, 3 }, LLeg = { 0, 0, -3 } },
    V_WALK_LF = { Root = { -2, -1.5, 1.2 }, Left = { -5, 0, -8 }, RLeg = { -26, 0, 3 }, LLeg = { 27, 0, -3 } },
    V_WALK_RF = { Root = { -2, 1.5, -1.2 }, Left = { 10, 0, -8 }, RLeg = { 27, 0, 3 }, LLeg = { -26, 0, -3 } },
    V_WALK_LPASS = { Root = { -2, 0, -1.5 }, Left = { 3, 0, -8 }, RLeg = { 2, 0, 3 }, LLeg = { 10, 0, -3, 0, 0.35, 0 } },
    V_WALK_RPASS = { Root = { -2, 0, 1.5 }, Left = { 3, 0, -8 }, RLeg = { 10, 0, 3, 0, 0.35, 0 }, LLeg = { 2, 0, -3 } },
    V_WALK_CLOSE = { Root = { -2, 0, 0 }, Left = { 3, 0, -8 }, RLeg = { 6, 0, 3 }, LLeg = { 8, 0, -3 } },
    V_DEFLECT_ACROSS = { Right = { 50, 60, 0 }, Wrist = { 30, 0 } },
    V_DEFLECT_ACROSS_GIVE = { Right = { 47, 64, 2 }, Wrist = { 27, 3 } },
    V_DEFLECT_HIGH = { Right = { 65, 30, -20 }, Wrist = { 45, 0 } },
    V_DEFLECT_HIGH_GIVE = { Right = { 62, 34, -18 }, Wrist = { 41, 3 } },
    V_DEFLECT_BACK = { Right = { 55, 50, 0 }, Wrist = { 45, 0 } },
    V_DEFLECT_BACK_GIVE = { Right = { 52, 55, 3 }, Wrist = { 41, 3 } },
    V_DEFLECT_LOW = { Right = { 45, 60, -5 }, Wrist = { 0, 15 } },
    V_DEFLECT_LOW_GIVE = { Right = { 42, 64, -3 }, Wrist = { -3, 18 } },
    V_PIN_START = { Root = { -1, -3, 0 }, Left = { 45, 0, 12 } },
    V_PIN = { Root = { 2, -6, 0 }, Left = { 160.3, 0, 34.1 } },
    V_PIN_CLOSE = { Root = { 3, -6, 0 }, Left = { 167, 0, 34 } },
    V_PUSH_WIND = { Root = { 0, 8, 0 }, Left = { 40, 0, 35 } },
    V_PUSH = { Root = { -6, -10, 0, 0, -0.05, 0 }, Left = { 100.8, 0, 18.9 } },
    V_PUSH_FOLLOW = { Root = { -7, -11, 0, 0, -0.05, 0 }, Left = { 105, 0, 17 } },
    V_PUSH_RELEASE = { Root = { -3, -4, 0 }, Left = { 55, 0, 6 } },
    V_B4_STEP_PASS = { RLeg = { -8, 0, 3 }, LLeg = { 12, 0, -3, 0, 0.35, 0 } },
    V_B4_STEP_LAND = { RLeg = { -28, 0, 3 }, LLeg = { 26, 0, -3 } },
    V_B4_PUSH_STANCE = { RLeg = { -36, 0, 3 }, LLeg = { 22, 0, -3 } },
    V_B4_SET_PASS = { RLeg = { 6, 0, 3, 0, 0.3, 0 }, LLeg = { 16, 0, -3 } },
    V_B4_SET = { RLeg = { -14, 0, 3 }, LLeg = { 14, 0, -3 } },
    V_GUARD_HIGH = { Right = { 100, 0, 0 }, Wrist = { 15, 0 } },
    V_CATCH_ROOT = { Root = { -4, -6, 0 } },
    V_CATCH = { Left = { 98.5, 0, 20.3 } },
    V_FLICK_TURN = { Left = { 98.5, 35, 20.3 } },
    V_FLICK = { Root = { -5, -7, 0 }, Left = { 112, 35, 8 } },
    V_FLICK_FOLLOW = { Root = { -5, -6, 0 }, Left = { 116, 35, 5 } },
    V_WINDUP_RISE = { Root = { 0, -4, 0 }, Neck = { 4, 4, 0 }, Right = { 92.6, -29.7, -52.2 }, Left = { 69.9, 0, 58.5 }, Wrist = { 25.1, 0 } },
    V_WINDUP = { Root = { 3.9, -5.7, 0 }, Neck = { 6, 8, 0 }, Right = { 144.8, -29.6, -32.3 }, Left = { 123.4, 0, 63.5 }, Wrist = { 23, -26.4 } },
    V_STROKE_CONTACT = { Root = { -6, 10, 0 }, Neck = { 10, -12, 0 }, Right = { 37.5, -62.1, -86.1 }, Left = { 140.1, 0, 80 }, Wrist = { -26.3, -50 } },
    V_STROKE_END = { Root = { -16, 20, 0, 0, -0.05, 0 }, Neck = { 8, -16, 0 }, Right = { 29.7, -47.4, -82.8 }, Left = { 124, 0, 85.6 }, Wrist = { -46.1, -43 } },
    V_STROKE_SETTLE = { Root = { -12, 16, 0, 0, -0.04, 0 }, Neck = { 6, -14, 0 }, Right = { 32.1, -48.7, -89.4 }, Left = { 139.3, 0, 81.4 }, Wrist = { -50, -50.1 } },
    V_STROKE_MID = { Root = { -1, 2, 0 }, Neck = { 8, -2, 0 }, Right = { 106.8, -6.7, -41.4 }, Left = { 72.4, 0, 77.7 }, Wrist = { -4.3, -31.5 } },
    V_LIFT_A = { Root = { -11, 15, 0 }, Neck = { 5, -12, 0 }, Right = { 52.1, -48.7, -89.4 }, Left = { 110, 0, 60 }, Wrist = { -50, -50 } },
    V_LIFT = { Root = { -10, 14, 0 }, Neck = { 5, -10, 0 }, Right = { 95.1, 3.3, -29.7 }, Left = { 60, 0, 20 }, Wrist = { -45.5, -3.8 } },
    V_RECOVER_MID = { Root = { -8, 12, 0 }, Neck = { 4, -8, 0 }, Right = { 90.2, 0, -21.8 }, Left = { 30, 0, -20 }, Wrist = { -1.2, -12.5 } },
    V_RECOVER = { Root = { -4, 6, 0 }, Neck = { 2, -4, 0 }, Right = { 88.8, 0, 10.2 }, Left = { 10, 0, -10 }, Wrist = { 11.3, -10.5 } },
    V_FINAL = { Root = { 1, 0, 0 }, Neck = { -2, 0, 0 }, Right = { 13.3, 0, 9.1 }, Left = { 2, 0, -8 }, Wrist = { -2, -23 } },
    V_DEACT_PRESS = { Right = { 16, 0, 9.5 }, Wrist = { -4, -23 } },
    V_STROKE_STANCE = { RLeg = { 26, 0, 4 }, LLeg = { -30, 0, -4 } },
    V_STROKE_PASS = { RLeg = { 12, 0, 4, 0, 0.45, 0 }, LLeg = { -8, 0, -4 } },
    V_GATHER = { RLeg = { 6, 0, 4 }, LLeg = { -4, 0, -4 } },
    V_GATHER_PASS = { RLeg = { 14, 0, 4 }, LLeg = { 8, 0, -4, 0, 0.35, 0 } },
    V_FINAL_STANCE = { RLeg = { 10, 0, 3 }, LLeg = { -10, 0, -3 } },
    V_FINAL_PASS = { RLeg = { 16, 0, 3 }, LLeg = { 10, 0, -3, 0, 0.3, 0 } },
    V_BREATH_IN = { Root = { 1.2, 0, 0 }, Neck = { -0.9, 0, 0 }, Right = { 0, 0, 0.6 }, Left = { 0, 0, -0.6 } },
}
```

### 10.2 `actors.vader`

```lua
return {
  witness = {
    sole_R = { "Right Leg", { 0, -1, 0 } },
    sole_L = { "Left Leg", { 0, -1, 0 } },
    toe_R = { "Right Leg", { 0, -1, -0.5 } },
    toe_L = { "Left Leg", { 0, -1, -0.5 } },
    heel_R = { "Right Leg", { 0, -1, 0.5 } },
    heel_L = { "Left Leg", { 0, -1, 0.5 } },
    palm_R = { "Right Arm", { 0, -1, 0 } },
    palm_L = { "Left Arm", { 0, -1, 0 } },
    chest = { "Torso", { 0, 0.4, -0.5 } },
    back = { "Torso", { 0, 0.4, 0.5 } },
    head = { "Head", { 0, 0, 0 } },
    chin = { "Head", { 0, -0.5, -0.4 } },
    helmetTop = { "Head", { 0, 1, 0 } },
    capeHinge = { "Torso", { 0, 0.85, 0.7 } },
  },
  root = {
    { kind = "keys", space = "hall", t0 = 0, t1 = 24.1833, keys = {
      { 0, { 0, 3, 3.5 }, 180, 0, 0 },
      { 6.1, { 0, 3, 3.5 }, 180, 0, 0, "hold" },
      { 6.7, { 0, 2.95, 4.55 }, 180, 0, 0, "in2" },
      { 7.075, { 0, 3, 5.65 }, 180, 0, 0 },
      { 7.45, { 0, 2.95, 6.65 }, 180, 0, 0 },
      { 7.825, { 0, 3, 7.75 }, 180, 0, 0 },
      { 8.2, { 0, 2.95, 8.75 }, 180, 0, 0 },
      { 8.575, { 0, 3, 9.85 }, 180, 0, 0 },
      { 8.95, { 0, 2.95, 10.85 }, 180, 0, 0 },
      { 9.4, { 0, 2.99, 11.62 }, 180, 0, 0 },
      { 9.7, { 0, 2.97, 11.84 }, 180, 0, 0 },
      { 10.05, { 0, 3, 11.9 }, 180, 0, 0, "out" },
      { 10.55, { 0, 3, 11.9 }, 180, 0, 0, "hold" },
      { 10.95, { 0, 2.93, 12.9 }, 180, 0, 0, "in2" },
      { 11.35, { 0, 2.85, 13.15 }, 180, 0, 0, "out" },
      { 11.55, { 0, 2.86, 13.05 }, 180, 0, 0, "smooth" },
      { 11.8, { 0, 2.8, 13.3 }, 180, 0, 0, "out" },
      { 12.1, { 0, 2.84, 13.22 }, 180, 0, 0, "smooth" },
      { 12.25, { 0, 2.86, 13.22 }, 180, 0, 0, "hold" },
      { 12.45, { 0, 2.92, 13.32 }, 180, 0, 0, "smooth" },
      { 12.7, { 0, 3, 13.4 }, 180, 0, 0, "out" },
      { 13.85, { 0, 3, 13.4 }, 180, 0, 0, "hold" },
      { 13.9, { 0, 2.98, 13.45 }, 180, 0, 0, "smooth" },
      { 14.1, { 0, 2.95, 13.75 }, 180, 0, 0, "smooth" },
      { 14.55, { 0, 2.95, 14.928 }, 180, 0, 0 },
      { 14.925, { -0.01, 3, 16.007 }, 180, 0, 0 },
      { 15.3, { -0.034, 2.95, 16.986 }, 180, 0, 0 },
      { 15.675, { -0.072, 3, 18.064 }, 180, 0, 0 },
      { 16.05, { -0.111, 2.95, 19.042 }, 180, 0, 0 },
      { 16.425, { -0.157, 3, 20.121 }, 180, 0, 0 },
      { 16.8, { -0.196, 2.95, 21.1 }, 180, 0, 0 },
      { 17.175, { -0.232, 3, 22.178 }, 180, 0, 0 },
      { 17.55, { -0.253, 2.95, 23.156 }, 180, 0, 0 },
      { 17.85, { -0.26, 2.97, 23.935 }, 180, 0, 0, "smooth" },
      { 18.1, { -0.26, 2.93, 23.985 }, 180, 0, 0, "smooth" },
      { 18.25, { -0.26, 2.92, 24.065 }, 180, 0, 0, "smooth" },
      { 18.55, { -0.26, 2.8, 25.26 }, 180, 0, 0, "in2" },
      { 18.75, { -0.26, 2.68, 25.44 }, 180, 0, 0, "out" },
      { 18.9833, { -0.26, 2.72, 25.38 }, 180, 0, 0, "smooth" },
      { 19.35, { -0.26, 2.8, 25.41 }, 180, 0, 0, "smooth" },
      { 19.6533, { -0.26, 2.95, 25.81 }, 180, 0, 0, "smooth" },
      { 19.95, { -0.26, 3, 25.905 }, 180, 0, 0, "out" },
      { 24.1833, { -0.26, 3, 25.905 }, 180, 0, 0, "hold" },
    } },
  },
  body = {
    -- neutral base: no layer ever hands over through the rest pose
    { kind = "keys", t0 = 0, t1 = 24.1833, blendIn = 0, blendOut = 0, mask = "full", keys = {
      { 0, pose = { Root = { -2, 0, 0 }, Neck = { -4, 0, 0 }, Right = { 23, -15, 16 }, Left = { 3, 0, -7 }, RLeg = { 0, 0, 3 }, LLeg = { 0, 0, -3 }, Wrist = { 0, 0 } } },
    } },
    -- B0-B2 dark stand, ignition (blade grows 4.30-4.48), reveal
    { kind = "keys", t0 = 0, t1 = 6.3, blendIn = 0, blendOut = 0.25, mask = "full", keys = {
      { 0, pose = "V_DARK_STAND" },
      { 4.05, pose = "V_DARK_STAND", ease = "hold" },
      { 4.2167, pose = "V_IGNITE_PRE", ease = "smooth" },
      { 4.2833, pose = "V_IGNITE", ease = "out" },
      { 4.3333, pose = "V_IGNITE_KICK", ease = "out" },
      { 4.45, pose = "V_IGNITE", ease = "smooth" },
      { 6, pose = "V_IGNITE", ease = "hold" },
    } },
    -- helmet lowered after the ignition, the slow head turn from 5.60
    { kind = "keys", t0 = 4.3, t1 = 6.4, blendIn = 0.05, blendOut = 0.15, mask = "head", keys = {
      { 4.3, pose = "V_IGNITE" },
      { 4.75, pose = "V_HEAD_LOW", ease = "smooth" },
      { 5.6, pose = "V_HEAD_LOW", ease = "hold" },
      { 6.15, pose = "V_HEAD_TURN", ease = "smooth" },
    } },
    -- walk 1: footfalls 6.70 7.45 8.20 8.95 9.70
    { kind = "keys", t0 = 5.95, t1 = 10.35, blendIn = 0.15, blendOut = 0, mask = { "Root", "Left", "RLeg", "LLeg" }, keys = {
      { 5.95, pose = "V_WALK_STAND" },
      { 6.15, pose = "V_WALK_SHIFT", ease = "smooth" },
      { 6.425, pose = "V_WALK_LPASS", ease = "smooth" },
      { 6.7, pose = "V_WALK_LF", ease = "smooth" },
      { 6.9, pose = "V_WALK_LF", ease = "hold" },
      { 7.175, pose = "V_WALK_RPASS", ease = "smooth" },
      { 7.45, pose = "V_WALK_RF", ease = "smooth" },
      { 7.65, pose = "V_WALK_RF", ease = "hold" },
      { 7.925, pose = "V_WALK_LPASS", ease = "smooth" },
      { 8.2, pose = "V_WALK_LF", ease = "smooth" },
      { 8.4, pose = "V_WALK_LF", ease = "hold" },
      { 8.675, pose = "V_WALK_RPASS", ease = "smooth" },
      { 8.95, pose = "V_WALK_RF", ease = "smooth" },
      { 9.15, pose = "V_WALK_RF", ease = "hold" },
      { 9.425, pose = "V_WALK_LPASS", ease = "smooth" },
      { 9.7, pose = "V_WALK_CLOSE", ease = "smooth" },
      { 10.05, pose = "V_WALK_STAND", ease = "smooth" },
    } },
    -- blade to the low ready guard and held (the deflection layer rides on it)
    { kind = "keys", t0 = 6, t1 = 12.55, blendIn = 0.05, blendOut = 0, mask = { "Right" }, keys = {
      { 6, pose = "V_IGNITE" },
      { 6.25, pose = "V_WALK_LOW", ease = "smooth" },
      { 12.55, pose = "V_WALK_LOW", ease = "hold" },
    } },
    -- D1 6.95 across, D2 7.30 high, D3 7.90 back (to C2), D4 9.15 low, D5 9.55 high
    { kind = "keys", t0 = 6.8, t1 = 9.95, blendIn = 0, blendOut = 0, mask = { "Right" }, keys = {
      { 6.8, pose = "V_WALK_LOW" },
      { 6.85, pose = "V_WALK_LOW", ease = "hold" },
      { 6.95, pose = "V_DEFLECT_ACROSS", ease = "smooth3" },
      { 6.9833, pose = "V_DEFLECT_ACROSS_GIVE", ease = "out" },
      { 7.1167, pose = "V_DEFLECT_ACROSS", ease = "smooth" },
      { 7.2, pose = "V_DEFLECT_ACROSS", ease = "hold" },
      { 7.3, pose = "V_DEFLECT_HIGH", ease = "smooth3" },
      { 7.3333, pose = "V_DEFLECT_HIGH_GIVE", ease = "out" },
      { 7.6, pose = "V_WALK_LOW", ease = "smooth" },
      { 7.8, pose = "V_WALK_LOW", ease = "hold" },
      { 7.9, pose = "V_DEFLECT_BACK", ease = "smooth3" },
      { 7.9333, pose = "V_DEFLECT_BACK_GIVE", ease = "out" },
      { 8.25, pose = "V_WALK_LOW", ease = "smooth" },
      { 9.05, pose = "V_WALK_LOW", ease = "hold" },
      { 9.15, pose = "V_DEFLECT_LOW", ease = "smooth3" },
      { 9.1833, pose = "V_DEFLECT_LOW_GIVE", ease = "out" },
      { 9.45, pose = "V_DEFLECT_LOW", ease = "smooth" },
      { 9.55, pose = "V_DEFLECT_HIGH", ease = "smooth3" },
      { 9.5833, pose = "V_DEFLECT_HIGH_GIVE", ease = "out" },
      { 9.95, pose = "V_WALK_LOW", ease = "smooth" },
    } },
    -- torso support under the deflections (<= 5 deg)
    { kind = "keys", t0 = 6.8, t1 = 9.95, blendIn = 0, blendOut = 0, mask = { "Root" }, mode = "additive", keys = {
      { 6.8, pose = {  } },
      { 6.95, pose = { Root = { 0, 4, 0 } }, ease = "out" },
      { 7.3, pose = { Root = { 0, -2, 0 } }, ease = "smooth" },
      { 7.6, pose = {  }, ease = "smooth" },
      { 7.9, pose = { Root = { 0, 5, 0 } }, ease = "out" },
      { 8.25, pose = {  }, ease = "smooth" },
      { 9.15, pose = { Root = { 0, 3, 0 } }, ease = "out" },
      { 9.55, pose = { Root = { 0, -3, 0 } }, ease = "smooth" },
      { 9.95, pose = {  }, ease = "smooth" },
    } },
    -- pin peak 10.4333 (T3 >= 10.4667, pinned 10.55); push peak 11.80; release 12.1333 (T3 drops 12.20)
    { kind = "keys", t0 = 10.05, t1 = 12.6, blendIn = 0, blendOut = 0.05, mask = { "Root", "Left" }, keys = {
      { 10.05, pose = "V_WALK_STAND" },
      { 10.2667, pose = "V_PIN_START", ease = "smooth" },
      { 10.4, pose = "V_PIN", ease = "smooth3" },
      { 10.4333, pose = "V_PIN_CLOSE", ease = "out" },
      { 10.55, pose = "V_PIN", ease = "smooth" },
      { 11.4, pose = "V_PIN", ease = "hold" },
      { 11.55, pose = "V_PUSH_WIND", ease = "smooth" },
      { 11.7167, pose = "V_PUSH_WIND", ease = "hold" },
      { 11.8, pose = "V_PUSH", ease = "smooth3" },
      { 11.85, pose = "V_PUSH_FOLLOW", ease = "out" },
      { 12.0667, pose = "V_PUSH_FOLLOW", ease = "hold" },
      { 12.1333, pose = "V_PUSH_RELEASE", ease = "smooth" },
      { 12.55, pose = "V_WALK_STAND", ease = "smooth" },
    } },
    -- step 10.95, set step 12.45
    { kind = "keys", t0 = 10.3, t1 = 12.7, blendIn = 0.1, blendOut = 0, mask = { "RLeg", "LLeg" }, keys = {
      { 10.3, pose = "V_WALK_STAND" },
      { 10.55, pose = "V_WALK_STAND", ease = "hold" },
      { 10.75, pose = "V_B4_STEP_PASS", ease = "smooth" },
      { 10.95, pose = "V_B4_STEP_LAND", ease = "smooth" },
      { 11.35, pose = "V_B4_PUSH_STANCE", ease = "smooth" },
      { 12.25, pose = "V_B4_PUSH_STANCE", ease = "hold" },
      { 12.35, pose = "V_B4_SET_PASS", ease = "smooth" },
      { 12.45, pose = "V_B4_SET", ease = "smooth" },
    } },
    -- blade rises to the high guard; lowers after the throw
    { kind = "keys", t0 = 12.45, t1 = 14.7, blendIn = 0.05, blendOut = 0, mask = { "Right" }, keys = {
      { 12.45, pose = "V_WALK_LOW" },
      { 12.55, pose = "V_WALK_LOW", ease = "hold" },
      { 12.95, pose = "V_GUARD_HIGH", ease = "smooth" },
      { 13.95, pose = "V_GUARD_HIGH", ease = "hold" },
      { 14.45, pose = "V_WALK_LOW2", ease = "smooth" },
    } },
    -- palm arrives 13.3167 (real 14.0167); K-01 14.05; flick peak 13.8667 (real 14.6167); throw 13.90 (real 14.65)
    { kind = "keys", t0 = 12.45, t1 = 14.4, blendIn = 0.05, blendOut = 0.1, mask = { "Root", "Left", "RLeg", "LLeg" }, keys = {
      { 12.45, pose = { Root = { -2, 0, 0 }, Left = { 3, 0, -7 }, RLeg = { -14, 0, 3 }, LLeg = { 14, 0, -3 } } },
      { 12.95, pose = { Root = { -4, -6, 0 }, Left = { 3, 0, -7 }, RLeg = { -14, 0, 3 }, LLeg = { 14, 0, -3 } }, ease = "smooth" },
      { 13.08, pose = { Root = { -4, -6, 0 }, Left = { 3, 0, -7 }, RLeg = { -14, 0, 3 }, LLeg = { 14, 0, -3 } }, ease = "hold" },
      { 13.3167, pose = { Root = { -4, -6, 0 }, Left = { 98.5, 0, 20.3 }, RLeg = { -14, 0, 3 }, LLeg = { 14, 0, -3 } }, ease = "out" },
      { 13.7, pose = { Root = { -4, -6, 0 }, Left = { 98.5, 0, 20.3 }, RLeg = { -14, 0, 3 }, LLeg = { 14, 0, -3 } }, ease = "hold" },
      { 13.8333, pose = { Root = { -4, -6, 0 }, Left = { 98.5, 35, 20.3 }, RLeg = { -14, 0, 3 }, LLeg = { 14, 0, -3 } }, ease = "smooth" },
      { 13.8667, pose = { Root = { -5, -7, 0 }, Left = { 112, 35, 8 }, RLeg = { -14, 0, 3 }, LLeg = { 14, 0, -3 } }, ease = "out" },
      { 13.95, pose = { Root = { -5, -6, 0 }, Left = { 116, 35, 5 }, RLeg = { -14, 0, 3 }, LLeg = { 14, 0, -3 } }, ease = "out" },
      { 14.3, pose = { Root = { -2, 0, 0 }, Left = { 4, 0, -8 }, RLeg = { -14, 0, 3 }, LLeg = { 14, 0, -3 } }, ease = "smooth" },
    } },
    -- effort tremor of the holding hand (<= 2 deg)
    { kind = "noise", t0 = 13.35, t1 = 13.7, blendIn = 0.02, blendOut = 0.08, joints = { "Left" }, amp = 0.6, hz = 3, seed = 61 },
    -- walk 2: footfalls 14.55 15.30 16.05 16.80 17.55 (real 15.30 ... 18.30)
    { kind = "keys", t0 = 14.1, t1 = 18.2, blendIn = 0.25, blendOut = 0, mask = { "Root", "Left", "RLeg", "LLeg" }, keys = {
      { 14.1, pose = { Root = { -2, 0, 0 }, Left = { 4, 0, -8 }, RLeg = { -14, 0, 3 }, LLeg = { 14, 0, -3 } } },
      { 14.325, pose = "V_WALK_RPASS", ease = "smooth" },
      { 14.55, pose = "V_WALK_RF", ease = "smooth" },
      { 14.75, pose = "V_WALK_RF", ease = "hold" },
      { 15.025, pose = "V_WALK_LPASS", ease = "smooth" },
      { 15.3, pose = "V_WALK_LF", ease = "smooth" },
      { 15.5, pose = "V_WALK_LF", ease = "hold" },
      { 15.775, pose = "V_WALK_RPASS", ease = "smooth" },
      { 16.05, pose = "V_WALK_RF", ease = "smooth" },
      { 16.25, pose = "V_WALK_RF", ease = "hold" },
      { 16.525, pose = "V_WALK_LPASS", ease = "smooth" },
      { 16.8, pose = "V_WALK_LF", ease = "smooth" },
      { 17, pose = "V_WALK_LF", ease = "hold" },
      { 17.275, pose = "V_WALK_RPASS", ease = "smooth" },
      { 17.55, pose = "V_WALK_RF", ease = "smooth" },
      { 18.15, pose = "V_WALK_RF", ease = "smooth" },
    } },
    -- wind-up 17.75-18.10 (real 18.50-18.85), held to 18.4333, stroke 18.4333-18.55 (real 19.1833-19.30), K-05 18.55
    { kind = "keys", t0 = 17.55, t1 = 24.1833, blendIn = 0.2, blendOut = 0, mask = "upper", keys = {
      { 17.55, pose = { Root = { -2, 1.5, -1.2 }, Neck = { -4, 0, 0 }, Right = { 13.3, 0, 9.1 }, Left = { 10, 0, -8 }, Wrist = { -2, -23 } } },
      { 17.7, pose = { Root = { -4, 6, 0 }, Neck = { 2, -4, 0 }, Right = { 88.8, 0, 10.2 }, Left = { 10, 0, -10 }, Wrist = { 11.3, -10.5 } }, ease = "smooth" },
      { 17.85, pose = { Root = { 0, -4, 0 }, Neck = { 4, 4, 0 }, Right = { 92.6, -29.7, -52.2 }, Left = { 69.9, 0, 58.5 }, Wrist = { 25.1, 0 } }, ease = "smooth" },
      { 18.1, pose = { Root = { 3.9, -5.7, 0 }, Neck = { 6, 8, 0 }, Right = { 144.8, -29.6, -32.3 }, Left = { 123.4, 0, 63.5 }, Wrist = { 23, -26.4 } }, ease = "smooth" },
      { 18.4333, pose = { Root = { 3.9, -5.7, 0 }, Neck = { 6, 8, 0 }, Right = { 144.8, -29.6, -32.3 }, Left = { 123.4, 0, 63.5 }, Wrist = { 23, -26.4 } }, ease = "hold" },
      { 18.4833, pose = { Root = { -1, 2, 0 }, Neck = { 8, -2, 0 }, Right = { 106.8, -6.7, -41.4 }, Left = { 72.4, 0, 77.7 }, Wrist = { -4.3, -31.5 } }, ease = "in2" },
      { 18.55, pose = { Root = { -6, 10, 0 }, Neck = { 10, -12, 0 }, Right = { 37.5, -62.1, -86.1 }, Left = { 140.1, 0, 80 }, Wrist = { -26.3, -50 } } },
      { 18.6167, pose = { Root = { -16, 20, 0, 0, -0.05, 0 }, Neck = { 8, -16, 0 }, Right = { 29.7, -47.4, -82.8 }, Left = { 124, 0, 85.6 }, Wrist = { -46.1, -43 } }, ease = "out" },
      { 18.9833, pose = { Root = { -12, 16, 0, 0, -0.04, 0 }, Neck = { 6, -14, 0 }, Right = { 32.1, -48.7, -89.4 }, Left = { 139.3, 0, 81.4 }, Wrist = { -50, -50.1 } }, ease = "smooth" },
      { 19.2, pose = { Root = { -12, 16, 0, 0, -0.04, 0 }, Neck = { 6, -14, 0 }, Right = { 32.1, -48.7, -89.4 }, Left = { 139.3, 0, 81.4 }, Wrist = { -50, -50.1 } }, ease = "hold" },
      { 19.2667, pose = { Root = { -11, 15, 0 }, Neck = { 5, -12, 0 }, Right = { 52.1, -48.7, -89.4 }, Left = { 110, 0, 60 }, Wrist = { -50, -50 } }, ease = "smooth" },
      { 19.35, pose = { Root = { -10, 14, 0 }, Neck = { 5, -10, 0 }, Right = { 95.1, 3.3, -29.7 }, Left = { 60, 0, 20 }, Wrist = { -45.5, -3.8 } }, ease = "smooth" },
      { 19.45, pose = { Root = { -8, 12, 0 }, Neck = { 4, -8, 0 }, Right = { 90.2, 0, -21.8 }, Left = { 30, 0, -20 }, Wrist = { -1.2, -12.5 } }, ease = "smooth" },
      { 19.57, pose = { Root = { -4, 6, 0 }, Neck = { 2, -4, 0 }, Right = { 88.8, 0, 10.2 }, Left = { 10, 0, -10 }, Wrist = { 11.3, -10.5 } }, ease = "smooth" },
      { 19.9, pose = { Root = { 1, 0, 0 }, Neck = { -2, 0, 0 }, Right = { 13.3, 0, 9.1 }, Left = { 2, 0, -8 }, Wrist = { -2, -23 } }, ease = "smooth" },
      { 21.9, pose = { Root = { 1, 0, 0 }, Neck = { -2, 0, 0 }, Right = { 13.3, 0, 9.1 }, Left = { 2, 0, -8 }, Wrist = { -2, -23 } }, ease = "hold" },
      { 21.95, pose = { Root = { 1, 0, 0 }, Neck = { -2, 0, 0 }, Right = { 16, 0, 9.5 }, Left = { 2, 0, -8 }, Wrist = { -4, -23 } }, ease = "out" },
      { 22.1, pose = { Root = { 1, 0, 0 }, Neck = { -2, 0, 0 }, Right = { 13.3, 0, 9.1 }, Left = { 2, 0, -8 }, Wrist = { -2, -23 } }, ease = "smooth" },
      { 24.1833, pose = { Root = { 1, 0, 0 }, Neck = { -2, 0, 0 }, Right = { 13.3, 0, 9.1 }, Left = { 2, 0, -8 }, Wrist = { -2, -23 } }, ease = "hold" },
    } },
    -- gather 18.10, stamp 18.55, recovery step real 20.47
    { kind = "keys", t0 = 17.55, t1 = 24.1833, blendIn = 0.2, blendOut = 0, mask = "lower", keys = {
      { 17.55, pose = { Root = { -2, 1.5, -1.2 }, Left = { 10, 0, -8 }, RLeg = { 27, 0, 3 }, LLeg = { -26, 0, -3 } } },
      { 17.75, pose = { Root = { -2, 1.5, -1.2 }, Left = { 10, 0, -8 }, RLeg = { 27, 0, 3 }, LLeg = { -26, 0, -3 } }, ease = "hold" },
      { 17.925, pose = { RLeg = { 14, 0, 4 }, LLeg = { 8, 0, -4, 0, 0.35, 0 } }, ease = "smooth" },
      { 18.1, pose = { RLeg = { 6, 0, 4 }, LLeg = { -4, 0, -4 } }, ease = "smooth" },
      { 18.25, pose = { RLeg = { 6, 0, 4 }, LLeg = { -4, 0, -4 } }, ease = "hold" },
      { 18.4333, pose = { RLeg = { 12, 0, 4, 0, 0.45, 0 }, LLeg = { -8, 0, -4 } }, ease = "smooth" },
      { 18.55, pose = { RLeg = { 26, 0, 4 }, LLeg = { -30, 0, -4 } }, ease = "smooth3" },
      { 19.4, pose = { RLeg = { 26, 0, 4 }, LLeg = { -30, 0, -4 } }, ease = "hold" },
      { 19.5267, pose = { RLeg = { 16, 0, 3 }, LLeg = { 10, 0, -3, 0, 0.3, 0 } }, ease = "smooth" },
      { 19.6533, pose = { RLeg = { 10, 0, 3 }, LLeg = { -10, 0, -3 } }, ease = "smooth" },
      { 24.1833, pose = { RLeg = { 10, 0, 3 }, LLeg = { -10, 0, -3 } }, ease = "hold" },
    } },
    -- breath layer (<= 1.2 deg), C5 times
    { kind = "keys", t0 = 0, t1 = 24.1833, blendIn = 0, blendOut = 0, mask = { "Root", "Neck", "Right", "Left" }, mode = "additive", keys = {
      { 0, pose = {  } },
      { 2.8, pose = {  }, ease = "hold" },
      { 4, pose = "V_BREATH_IN", ease = "smooth" },
      { 5.6, pose = {  }, ease = "smooth" },
      { 5.6, pose = {  }, ease = "hold" },
      { 6.8, pose = "V_BREATH_IN", ease = "smooth" },
      { 8.4, pose = {  }, ease = "smooth" },
      { 8.4, pose = {  }, ease = "hold" },
      { 9.6, pose = "V_BREATH_IN", ease = "smooth" },
      { 11.2, pose = {  }, ease = "smooth" },
      { 11.2, pose = {  }, ease = "hold" },
      { 12.4, pose = "V_BREATH_IN", ease = "smooth" },
      { 13.3, pose = {  }, ease = "smooth" },
      { 13.3, pose = {  }, ease = "hold" },
      { 14.45, pose = "V_BREATH_IN", ease = "smooth" },
      { 16.05, pose = {  }, ease = "smooth" },
      { 16.05, pose = {  }, ease = "hold" },
      { 17.25, pose = "V_BREATH_IN", ease = "smooth" },
      { 18.7833, pose = {  }, ease = "smooth" },
      { 19.7833, pose = {  }, ease = "hold" },
      { 20.9833, pose = "V_BREATH_IN", ease = "smooth" },
      { 21.5833, pose = {  }, ease = "smooth" },
      { 21.5833, pose = {  }, ease = "hold" },
      { 22.7833, pose = "V_BREATH_IN", ease = "smooth" },
      { 24.1833, pose = {  }, ease = "smooth" },
    } },
  },
  cons = {
    { kind = "plant", foot = "LLeg", witness = "sole", space = "hall", at = { 0.55, 0, 3.5 }, t0 = 0, t1 = 6.15, blendIn = 0, blendOut = 0.0333 },
    { kind = "plant", foot = "LLeg", witness = "heel_L", space = "hall", at = { 0.55, 0, 5.1 }, t0 = 6.7, t1 = 7.0583, blendIn = 0.0167, blendOut = 0 },
    { kind = "plant", foot = "LLeg", witness = "toe_L", space = "hall", at = { 0.55, 0, 6.1 }, t0 = 7.0583, t1 = 7.65, blendIn = 0, blendOut = 0.0333 },
    { kind = "plant", foot = "LLeg", witness = "heel_L", space = "hall", at = { 0.55, 0, 9.3 }, t0 = 8.2, t1 = 8.5583, blendIn = 0.0167, blendOut = 0 },
    { kind = "plant", foot = "LLeg", witness = "toe_L", space = "hall", at = { 0.55, 0, 10.3 }, t0 = 8.5583, t1 = 9.15, blendIn = 0, blendOut = 0.0333 },
    { kind = "plant", foot = "LLeg", witness = "heel_L", space = "hall", at = { 0.55, 0, 11.4 }, t0 = 9.7, t1 = 10.05, blendIn = 0.0167, blendOut = 0 },
    { kind = "plant", foot = "LLeg", witness = "sole", space = "hall", at = { 0.55, 0, 11.9 }, t0 = 10.05, t1 = 10.55, blendIn = 0, blendOut = 0.0333 },
    { kind = "plant", foot = "LLeg", witness = "heel_L", space = "hall", at = { 0.55, 0, 13.4 }, t0 = 10.95, t1 = 14.175, blendIn = 0.0167, blendOut = 0 },
    { kind = "plant", foot = "LLeg", witness = "toe_L", space = "hall", at = { 0.55, 0, 14.4 }, t0 = 14.175, t1 = 14.75, blendIn = 0, blendOut = 0.0333 },
    { kind = "plant", foot = "LLeg", witness = "heel_L", space = "hall", at = { 0.48, 0, 17.514 }, t0 = 15.3, t1 = 15.6583, blendIn = 0.0167, blendOut = 0 },
    { kind = "plant", foot = "LLeg", witness = "toe_L", space = "hall", at = { 0.48, 0, 18.514 }, t0 = 15.6583, t1 = 16.25, blendIn = 0, blendOut = 0.0333 },
    { kind = "plant", foot = "LLeg", witness = "heel_L", space = "hall", at = { 0.32, 0, 21.628 }, t0 = 16.8, t1 = 17.1583, blendIn = 0.0167, blendOut = 0 },
    { kind = "plant", foot = "LLeg", witness = "toe_L", space = "hall", at = { 0.32, 0, 22.628 }, t0 = 17.1583, t1 = 17.75, blendIn = 0, blendOut = 0.0333 },
    { kind = "plant", foot = "LLeg", witness = "toe_L", space = "hall", at = { 0.291, 0, 24.285 }, t0 = 18.1, t1 = 19.4, blendIn = 0.0167, blendOut = 0.0333 },
    { kind = "plant", foot = "LLeg", witness = "toe_L", space = "hall", at = { 0.29, 0, 26.072 }, t0 = 19.6533, t1 = 19.95, blendIn = 0.0167, blendOut = 0 },
    { kind = "plant", foot = "LLeg", witness = "sole", space = "hall", at = { 0.29, 0.083, 25.572 }, t0 = 19.95, t1 = 24.1833, blendIn = 0, blendOut = 0 },
    { kind = "plant", foot = "RLeg", witness = "sole", space = "hall", at = { -0.55, 0, 3.5 }, t0 = 0, t1 = 6.1, blendIn = 0, blendOut = 0 },
    { kind = "plant", foot = "RLeg", witness = "toe_R", space = "hall", at = { -0.55, 0, 4 }, t0 = 6.1, t1 = 6.9, blendIn = 0, blendOut = 0.0333 },
    { kind = "plant", foot = "RLeg", witness = "heel_R", space = "hall", at = { -0.55, 0, 7.2 }, t0 = 7.45, t1 = 7.8083, blendIn = 0.0167, blendOut = 0 },
    { kind = "plant", foot = "RLeg", witness = "toe_R", space = "hall", at = { -0.55, 0, 8.2 }, t0 = 7.8083, t1 = 8.4, blendIn = 0, blendOut = 0.0333 },
    { kind = "plant", foot = "RLeg", witness = "heel_R", space = "hall", at = { -0.55, 0, 11.4 }, t0 = 8.95, t1 = 10.05, blendIn = 0.0167, blendOut = 0 },
    { kind = "plant", foot = "RLeg", witness = "toe_R", space = "hall", at = { -0.55, 0, 12.4 }, t0 = 10.05, t1 = 12.25, blendIn = 0, blendOut = 0.0333 },
    { kind = "plant", foot = "RLeg", witness = "toe_R", space = "hall", at = { -0.55, 0, 13.4 }, t0 = 12.45, t1 = 14.1, blendIn = 0.0167, blendOut = 0.0333 },
    { kind = "plant", foot = "RLeg", witness = "heel_R", space = "hall", at = { -0.56, 0, 15.457 }, t0 = 14.55, t1 = 14.9083, blendIn = 0.0167, blendOut = 0 },
    { kind = "plant", foot = "RLeg", witness = "toe_R", space = "hall", at = { -0.56, 0, 16.457 }, t0 = 14.9083, t1 = 15.5, blendIn = 0, blendOut = 0.0333 },
    { kind = "plant", foot = "RLeg", witness = "heel_R", space = "hall", at = { -0.705, 0, 19.571 }, t0 = 16.05, t1 = 16.4083, blendIn = 0.0167, blendOut = 0 },
    { kind = "plant", foot = "RLeg", witness = "toe_R", space = "hall", at = { -0.705, 0, 20.571 }, t0 = 16.4083, t1 = 17, blendIn = 0, blendOut = 0.0333 },
    { kind = "plant", foot = "RLeg", witness = "heel_R", space = "hall", at = { -0.81, 0, 23.685 }, t0 = 17.55, t1 = 18.25, blendIn = 0.0167, blendOut = 0.0333 },
    { kind = "plant", foot = "RLeg", witness = "heel_R", space = "hall", at = { -0.81, 0, 25.742 }, t0 = 18.55, t1 = 19.95, blendIn = 0.0167, blendOut = 0 },
    { kind = "plant", foot = "RLeg", witness = "sole", space = "hall", at = { -0.81, 0.083, 26.242 }, t0 = 19.95, t1 = 24.1833, blendIn = 0, blendOut = 0 },
    -- looks: the helmet carries attention with small turns (rootShare 0: the torso never chases the eyes)
    { kind = "look", at = { space = "hall", pos = { 0, 3.5, 24 } }, t0 = 6.15, t1 = 10.25, lead = 4, maxYaw = 30, maxPitch = 20, rootShare = 0, blendIn = 0.25, blendOut = 0.15 },
    { kind = "look", at = { actor = "t3", witness = "head" }, t0 = 10.25, t1 = 11.05, lead = 2, maxYaw = 45, maxPitch = 50, rootShare = 0, blendIn = 0.08, blendOut = 0.2 },
    { kind = "look", at = { space = "hall", pos = { -0.2, 3.6, 20 } }, t0 = 11.05, t1 = 12.45, lead = 3, maxYaw = 30, maxPitch = 20, rootShare = 0, blendIn = 0.15, blendOut = 0.15 },
    { kind = "look", at = { actor = "target", witness = "head" }, t0 = 12.45, t1 = 18.4, lead = 3, maxYaw = 40, maxPitch = 35, rootShare = 0, blendIn = 0.15, blendOut = 0.1 },
    { kind = "look", at = { actor = "target", witness = "chest" }, t0 = 18.4, t1 = 19.4, lead = 2, maxYaw = 40, maxPitch = 45, rootShare = 0, blendIn = 0.1, blendOut = 0.1 },
    { kind = "look", at = { actor = "target", witness = "head" }, t0 = 19.4, t1 = 20.55, lead = 4, maxYaw = 40, maxPitch = 50, rootShare = 0, blendIn = 0.15, blendOut = 0.3 },
    -- headRise real 21.40 = tau 20.5833: toward the S12 lens (C1 nominal (2.4, 1.6, 40.4))
    { kind = "look", at = { space = "hall", pos = { 2.4, 1.6, 40.4 } }, t0 = 20.55, t1 = 24.1833, lead = 6, maxYaw = 20, maxPitch = 25, rootShare = 0, blendIn = 0.35, blendOut = 0 },
    -- the pin hand aims at T3 while he holds it (adapts to C3's T3 path); the catch palm aims at the opponent's chest at every scale
    { kind = "hand", hand = "Left", at = { actor = "t3", witness = "chest" }, t0 = 10.3667, t1 = 11.45, weightKeys = { { 10.3667, 0 }, { 10.40, 1 }, { 11.40, 1 }, { 11.45, 0 } } },
    { kind = "hand", hand = "Left", at = { actor = "target", witness = "chest" }, t0 = 13.20, t1 = 13.75, weightKeys = { { 13.20, 0 }, { 13.3167, 1 }, { 13.70, 1 }, { 13.75, 0 } } },
    -- two-handed grip: the left palm on the hilt's left-grip point (C7: at = { blade = "lgrip" } evaluated from C.Blade)
    { kind = "hand", hand = "Left", at = { blade = "lgrip" }, t0 = 17.82, t1 = 19.20, weightKeys = { { 17.82, 0 }, { 17.90, 1 }, { 19.05, 1 }, { 19.20, 0 } } },
    -- K-05 = DamageAt: the blade point at u 0.90 meets C3's guard witness (C7: witness = { blade = 0.90 }); hold 4 is the brief's hit-stop
    { kind = "strike", limb = "Right", witness = { blade = 0.90 }, at = { actor = "target", witness = "guard" }, t = 18.55, window = 0.10, hold = 4, t0 = 18.4333, t1 = 18.6167 },
  },
}
```

### 10.3 `blade` (brief §9.3 item 8; C2 owns)

```lua
blade = {
  hand = "Right",
  -- hilt = RightArm.CFrame * CFrame.new(0, -1, 0) * sV * CFrame.Angles(rad(-45), 0, 0) * Wrist(tau)
  -- Wrist(tau) = CFrame.Angles(rad(p), 0, 0) * CFrame.Angles(0, rad(y), 0), blended from the poses' Wrist channel
  grip = { offset = { 0, -1, 0 }, pitch = -45 },
  -- studs at sV = 1 along the hilt axis: the blade runs -Z from the emitter, the pommel +Z
  emitter = 1.15, length = 3.0, leftGrip = 0.95, pommel = 1.25,
  -- prop: Vader324Assets copy of Vader264Assets.FX.DV264_Hilt (origin at the grip, blade frame = hilt * CFrame.new(0, 0, -1.15))
  prop = "DV264_Hilt",
  -- on = blade length fraction; ease names shape the segment ending at the key
  keys = {
    { 0, 0 },
    { 4.30, 0, "hold" },
    { 4.48, 1, "out" },
    { 21.9833, 1, "hold" },
    { 22.1333, 0, "in" },
  },
  -- the left hand owns the pommel grip only here (hand constraint in actors.vader.cons)
  twoHanded = { { 17.82, 19.20 } },
}
```

### 10.4 Spec-level rows

```lua
-- holds come from the brief (real t, frames); body data never keys inside them
events.holds = { { 14.05, 3 }, { 19.30, 4 } }
-- C2 events (real t; tau in the chapter tables). The new ones are F +-0.05, owned by C2
events.vader = {
  igniteLift = 4.05, ignite = 4.30, headLow = 4.75, headTurn = 5.60, firstLift = 6.15,
  steps = { 6.70, 7.45, 8.20, 8.95, 9.70, 10.95, 12.45, 15.30, 16.05, 16.80, 17.55, 18.30, 18.85, 19.30, 20.47 },
  deflect = { 6.95, 7.30, 7.90, 9.15, 9.55 },
  pinRaise = 10.2667, pinPeak = 10.4333, pushWind = 11.55, pushPeak = 11.80, pinRelease = 12.1333,
  stepSet = 12.45, guardHigh = 13.13, palmStop = 14.0167, flickPeak = 14.6167,
  windUp = 18.45, windUpTop = 18.85, gather = 18.85, strokeStart = 19.1833, stamp = 19.30, release = 20.02,
  recoverStep = 20.47, final = 20.72, headRise = 21.40, deactPress = 22.72,
}
snaps = {}
slides = {}
spins = { vader = {} }
consts.sV = 1.0
consts.VA = { 0, 0, 11.90 }
consts.V0 = { 0, 0, 3.50 }
consts.VB = { 0, 0, 13.40 }
consts.VS = { -0.26, 0, 25.26 }
-- QA-ANI-12: the hilt and the two fists may touch his own torso while both hands hold it (C8)
declaredSelfContact = { { "vader", "hilt+fists", 17.82, 19.20 } }
-- cape fallback (only if CapePhysics089 does not drive the double's CapeSpring089)
capeFallback = { gainDegPerStud = 4.5, max = 24, smooth = 0.25,
  kicks = { { 11.80, 8, 0.5 }, { 13.35, 6, 0.6 }, { 18.55, 10, 0.4 } }, stepKick = { 5, 0.3 } }
```

## Conflicts and open questions for the lead

| # | Brief | Finding | C2 default |
|---|---|---|---|
| 1 | §9.3 item 8: the blade track is `{τ, on, hand}`; §4.4 asks for "wrist/forearm" deflections | A rigid R6 arm with a fixed hilt angle cannot make small deflections. Every blade change would be a whole-arm swing (searches failed to find across-body blocks without one) | A **wrist channel** (`Wrist = {p, y}`) in poses, blended with the right arm, applied to the hilt weld (§4.2). ⟂C7: about two lines of composer and director work |
| 2 | §4.3 VS (0, 0, 26.9) F ±0.6; §7.1 five walk-2 steps 15.30–18.30 | VB → VS is about 13 studs. Five footfalls from a staggered stance give about 3.5 strides of root travel, so 3.5-stud strides and hips over 60°. VS is solved from the blade reach (brief: "C2/C3 solve"): the contact sits 4.94 ahead and 0.86 left of his root | VS = (−0.26, 0, 25.26) at s_t = 1. Add a **gather** (18.85) and a **stamp** step that lands with the stroke (19.30). Strides 2.06 (31°) |
| 3 | §7.1 / §8.3: the left hand holds the pin until 12.20 and the left palm pushes at 11.80 | The same hand cannot do both | The hand leaves the pin at 11.40 for the push. T3 stays pinned by will and drops at 12.20, cued by the post-push release gesture at 12.1333 (QA-ANI-18 satisfied). The alternative (push with the right hand, blade in it) is rejected: the brief keeps the blade low through B4 |
| 4 | §7.4 `V_WINDUP`: "both hands … above the right shoulder, the blade back over his head" | R6 two-handed reach (both palms within 1.58 of shoulders 2 apart) puts the hands at most about y 4.9; Vader's helmet dome reaches y 5.5. Blade over the head = blade through the helmet | Hands in front of the right side of the helmet (y 4.9), blade up and back **over the right shoulder** (helmet clearance 0.53) |
| 5 | §7.3 K-05: "the blade's mid segment crosses the … witness"; "never penetrates more than 0.25" | With the middle of a straight blade on a front surface, about 1.5 studs of blade lie past the touch point | Contact at **u = 0.90** (outer tenth) on C3's **guard** witness, 0.30 in front of the chest. At s_t = 1 the tip stays 0.03 short of the chest. ⟂C3 confirms the guard witness |
| 6 | §7.4 `V_WALK_LOW` "tip trailing"; §7.1 B6 "blade low and trailing" | A truly trailing blade either crosses the costume cape (rule: never through the cape) or needs about 110° of arm twist. A trailing blade also costs 90° per deflection, against "economical" | B3: low forward-right ready guard (tip 0.3–0.45 above the floor, ahead-right). B6: low at his right, tip forward-out near the floor (same as `V_FINAL`) |
| 7 | §9.6: K-05 lands at s_t 0.8–2.0 | With a nominal kneeling guard at y 2.3·s_t, the strike row re-aims 23° at 1.6 and 34° at 2.0 (> 15°) | C3 keeps the K-05 guard witness at y ≤ 3.0 for every scale (deeper kneel, low guard). Otherwise a second contact pose for big targets (C2 to supply on request) |
| 8 | QA-ANI-12: no interpenetration > 0.2 outside contacts | In the two-handed window the hilt and fists brush the belly: 1 frame at 0.28 (19.267), 2 at 0.12–0.13, follow-through 0.06–0.08. 2 release frames at 0.16 | Declare 17.82–19.20 a hand-on-hilt self-contact for C8 (`declaredSelfContact`). The blade itself never touches him |
| 9 | §1.3 / §2: his costume cape is kept | Against a rigid cape the toe-off leg enters its lowest 1.3 studs by up to 0.35. Whether `CapePhysics089` drives the double is unknown offline | G1 checks for `CapeSpring089` and the motion on the double. If static, the director applies `capeFallback` (§4.6) |
| 10 | §9.6 sV nominal 1.0 | Strides and V0 depend on sV; VS depends on sV and s_t | Author at 1.0. Phase C reruns `gen.py` with the measured sV (V0 1.40 and L2 1.76 at sV 1.25, both in tolerance) |

## Reference receipts

| Id | Source | Time / file | Review mode | Taken | Not taken | Limitation |
|---|---|---|---|---|---|---|
| R1 | M1 *Rogue One* hallway | — (no file in the vault) | memory / description | The blade igniting in the dark as the reveal; the deliberate walk through fire; economical blade placement against bolts; a pinned defender held above while he walks on; a palm push; the lowered helmet that then turns | Shot order, killing, every gore beat, one-handed slashes through bodies | Memory only; no timestamps |
| R2 | Vader research dossier | `04 Characters and Pop Culture/Quality Expansion/Characters/Darth Vader.md` | read in full | Vertical body, economical gestures, stable helmet with small head turns, heavy support, no flourishes, cause-then-response Force timing, cape-clear posing, end on a composed stance | Proposed voice lines (C5) | Its sources are web pages, not footage |
| R3 | Maul performance and weapon contact | `90 Research Archive/Campaigns/Intensive Research 2026-10-15/Studies/Maul performance and weapon contact.md` | read in full (its sheets not opened) | Hand states over intervals (grip, release, free); blade path coherent with one rigid hilt; contact transfers through the body; reactions neither before nor long after contact | Spins, double blades | Study of a feature video; I did not open its frame sheets |
| R4 | Owner crouch reference | `91 Shared References/Reference Collections/owner-screenshots/r6-crouch-tucked-leg-20261017.png` | image viewed | One leg near vertical, one pitched, tops sinking into the torso: the lunge-push and stroke stances | — | Front view only |
| R5 | Owner standard | `02 R6 Animation/Development Studies/Animation and rigging/R6 crouches and kicks owner standard.md` | read in full | Crouch rule (no splay), strike phases | Kick rules (no kicks here) | — |
| R6 | v264 previs sheet | `Blender/Vader264/anim/previs/a2_duel_pro.png` (frames 178–240, 5.93–8.00 s) | sampled frames (sheet viewed) | Thin red blade on a grey hilt read clearly against dark R6 blocks; two-handed raised guards with the blade near vertical over the head (frames 208–224) read well; scissored stances; the cape slab behind his legs | The blade crossing the foe's body (frames 196–200); the over-the-head blade (here it would hit the 324 helmet) | Blender previs, not the game |
| R7 | v264 fluidity record | `anim/previs/fluid_before.json`, `fluid_after19.json`, `CONTRACT.md`, `va_anim.py` | read | Grip `SG −45`, emitter 1.15, left hand 0.95; left-hand joins over ≥ 0.1 s; no oscillating accents; 102 → 3 frames over 30° | Its animation, its 2.8 blade | — |
| R8 | His game walk | `BlenderClips178.DarthVader` (recovery save, decoded) | decoded rows | Upright torso, ±1.4° yaw, ±2.5° roll, ±21° hips, fixed sword arm, 0.15 swing lift | Its cadence and stride | Not rendered |
| R9 | His costume and cape | `ServerScriptService.DarthVader` (`V.Equip`), `Costume089.PrepareCape`, `CapePhysics089` | read | Helmet dome and skirt sizes, cape hinge and hang, displacement-driven cape for Vader | — | Save predates the 22 Oct kit work |
| R10 | 323 and BB 324 precedents | 323 C2, 06 Build log passes 1–3, `SpiderChoreography323.lua`, `data/spider.lua`, `data/SpiderData323.lua`; BB 324 C2 | read | Layer handover through a neutral base, hard plant handovers, foot lock, look fades, noise ≤ 3 joints, explicit ballistic v0, generator → emitter practice | Train and arena specifics | — |

Vault notes applied, with where:
- [Separating body motion from travel distance](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Separating%20body%20motion%20from%20travel%20distance.md) (§5.3);
- [A contact ledger for changing support](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/A%20contact%20ledger%20for%20changing%20support.md) (§5.1);
- [Blend windows that preserve contact poses](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Blend%20windows%20that%20preserve%20contact%20poses.md) (hard handovers);
- [Secondary motion with an explicit settling deadline](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Secondary%20motion%20with%20an%20explicit%20settling%20deadline.md) (the ignition kick and the tremor);
- [Scale variants without stretching contact logic](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Scale%20variants%20without%20stretching%20contact%20logic.md) (§8);
- [Rotation continuity through turns and spins](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Rotation%20continuity%20through%20turns%20and%20spins.md) (the release ordered arm-then-wrist);
- [Movement pack 322](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Movement%20pack%20322.md) with `LocomotionMotion178` `KEEP310` (§2).

Reading scope:
- **Read in full:** the brief, the plan, the rules and owner preferences, the owner standard, the dossier, the Maul study, the hero note, the 323 C2 and the BB 324 C2, plus the relevant parts of the 323 build log (passes 2–3, lessons) and the composer source.
- **Surveyed by title only:** the remaining reading-list folders (14 Studio Production/Knowledge/Concepts, the Atlas, Motion Manga and Directed Production folders). The ledgers cover them.

## Ledger adoptions

To be filled in reconciliation (04).
