---
title: "Spider-Man Ultimate 323 — C2 Spider-Man body animation keyframe spec per beat"
tags: [spider-man, ultimate, cutscene, phase-b, chapter, animation, r6, update-323]
date: 2026-10-23
status: phase-b-chapter
implementation: false
---

# C2 — Spider-Man body animation keyframe spec per beat

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [03 Teardown](../03%20Current%20cutscene%20teardown.md) · [C7 Technical](C7%20Technical%20implementation%20and%20data.md) · [C4 Webs and VFX](C4%20Webs%20VFX%20and%20lighting.md) · [C8 QA](C8%20QA%20and%20acceptance.md) · [R6 crouches and kicks owner standard](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)

This chapter specifies Spider-Man's whole performance from 0 to 28.50 s, as data the composer can run: every root segment, every body layer, every constraint, and the pose library, all in the C7 schema. The goal is fluid R6 motion with no pops, planted feet that hold, kicks and crouches that meet the owner standard, and contacts that land on the witnesses chapter 3 owns. The numbers were checked offline: forward kinematics from the measured `StarterCharacter` rig, a reach and support check of every planted foot in the fight, and route solvers for the leap, the knock-off and the vault. This version is reconciled with C3's final witnesses and timing (C3 wins on contacts, brief §11.4) and with the C1 and C4 notes (web anchors, the swing's loading phase). Section 5 records the one large finding: the brief's physically simulated swing cannot land him on the train at train speed. It gives the authored route that can, and section 7 shows that the vault's web V cannot be a free pendulum either.

## 0. Basis, evidence and limits

- **No Studio.** All game facts come from the recovery save `Archive/SmashUniverse_AutoRecovery_20261022_2145.rbxl`, read with `su323anim/tools/rbxl.py` (Python `-I`) into `%LOCALAPPDATA%\Temp\claude\sp323b\C2`. That read covers the sources of `SpiderClips316`, `SpiderMotion316`, `HitPack323`, `MovePack323`, `TacPack323`, `LocoPack322`, `Anim323`, `BlenderMotion174`, `BlenderClips177/178.SpiderMan`, `CinematicActors104`, `SpiderData319`, and the `StarterCharacter` Motor6D C0/C1.
- **What was computed.**
  - The clips were decoded with the games' own formats: 84-byte rows for 316/322/178, and the 323 pack format.
  - Each pose was evaluated with `C0rot⁻¹·pose·C0rot`, exactly as `CinematicActors104.Pose` does.
  - Per-frame joint steps were measured at 60 Hz.
  - The scripts are `clips.py`, `posekit.py`, `poselib.py`, `act1c.py` and `orient.py` in the work folder, and for this reconciliation `r/feet4.py` (fight reach), `r/knock2.py` (knock-off catch), `r/wrist3.py` (hang and web V origin), `r/vault8.py` and `r/vaultfinal.py` (vault), `r/kick.py`, `r/zipcheck2.py` and `r/final_poses2.py`.
- **What was not done.** Nothing was rendered in Studio or played. No pose here has been seen on a dressed double. Normal-speed visual review is Phase C's job (QA-VIS-01/02), and every claim below is either a measured number or a labelled design choice.
- **Hand-offs.** Values that another chapter owns are marked ⟂Cn. Contact witnesses, support points and timing are C3's final values. Where a rigid R6 body cannot meet a C3 point, the conflict table says why and gives a default. Web anchors are C4's: W-A at x 25.0, W-V at (−17.9, 86, 59.1), and every stitch bite 21 frames after its stick.

Vault guidance applied throughout:
- [Classic R6 is a rigid silhouette system](../../../../02%20R6%20Animation/R6%20Production/Mechanics/01%20Classic%20R6%20is%20a%20rigid%20silhouette%20system.md): no imaginary knees; translate intent into rigid shapes.
- [Plan support before moving the root](../../../../02%20R6%20Animation/R6%20Production/Mechanics/02%20Plan%20support%20before%20moving%20the%20root.md): the contact ledger comes first, and witnesses sit on surfaces.
- [Separating body motion from travel distance](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Separating%20body%20motion%20from%20travel%20distance.md): the root track owns travel; clips own pose.

## 1. The rig and the convention

### 1.1 Measured rig

Read from `StarterPlayer.StarterCharacter` in the recovery save. It is identical to C7 §3.7.

| Joint | C0 (position) | C1 (position) | Pivot in torso space | Limb end ("witness") from the pivot |
|---|---|---|---|---|
| RootJoint | (0, 0, 0), R(−1,0,0 / 0,0,1 / 0,1,0) | same | HRP centre | — |
| Neck | (0, 1, 0) | (0, −0.5, 0) | (0, 1, 0) | head centre (0, 0.5, 0) |
| Right Shoulder | (1, 0.5, 0) | (−0.5, 0.5, 0) | (1, 0.5, 0) | palm/fist (0.5, −1.5, 0), length 1.581 |
| Left Shoulder | (−1, 0.5, 0) | (0.5, 0.5, 0) | (−1, 0.5, 0) | (−0.5, −1.5, 0) |
| Right Hip | (1, −1, 0) | (0.5, 1, 0) | (1, −1, 0) | sole (−0.5, −2, 0), length 2.062 |
| Left Hip | (−1, −1, 0) | (−0.5, 1, 0) | (−1, −1, 0) | (0.5, −2, 0) |

Part sizes: Torso 2×2×1, arms and legs 1×2×1, head mesh. Standing, the HRP centre is 3.0 above the soles (brief §4.1). The arm's far end sits 0.5 lateral to its pivot, so a horizontal jab reaches 1.5 forward of the shoulder pivot, which is 1.0 in front of the torso's front face before any torso turn or lean.

### 1.2 Sign table (character facing −z, all values torso-space degrees)

| Joint | +X | +Y | +Z |
|---|---|---|---|
| Root | leans back | turns to his own left | leans to his own left |
| Neck | chin up | head turns left | head tilts left |
| Right (shoulder) | arm swings forward/up (90 = horizontal forward, 180 = straight up) | twists the arm's swing plane | arm rises out to his right |
| Left (shoulder) | forward/up | twist | −Z raises it out to his left |
| RLeg (hip) | leg swings forward/up | twist (unused) | splays out to his right (owner cap 20° in crouches) |
| LLeg (hip) | forward/up | twist | −Z splays out to his left |

Translations are studs in torso axes at the joint pivot. Root translation is in root-part space, and `y` < 0 lowers the torso (crouch). Leg `y` > 0 slides the leg up into the torso: this is the owner's tucked-leg cheat, explicitly allowed. Arm `y` < 0 drops the shoulder along the torso side; it is used only where a palm must reach the floor (as the purchased `HurtIdle` does).

Facing conventions, Roblox maths (the brief's compass names are labels):
- Facing −z ("south"): right = +x ("east").
- Facing −x ("west"): right = −z.
- Facing +x ("east"): right = +z.

### 1.3 Worked examples

**A jab extension (`JAB_CONTACT` = `Spider316_M1` at local 0.10).** These are the clip values, so the strike is the shipped game strike.

| Joint | Value |
|---|---|
| Root | (−14, −34, 0) with translation (−0.32, 0.06, −0.05): the torso turns 34° to his right and drops its left shoulder forward |
| Left | (117.5, 30.9, 19.8): the left arm swings past horizontal (90) to 117.5, angled inward by the torso turn |
| Right | (60, −24, −30): the right arm stays as the guard |

Results by FK (HRP space):
- left fist end at (−0.34, 0.86, −2.00), i.e. 2.0 forward of the HRP at 3.86 above the floor;
- soles at R (0.47, 0.84) and L (−0.33, −0.66);
- the left sole's lowest corner is 0.10 below the floor (QA-ANI-07 limit). The plant constraint lifts it.

**The tucked crouch (`PERCH_CROUCH`).**

| Joint | Value |
|---|---|
| Root | (−45, 0, 0), translation (0, −1.5, 0) |
| RLeg | (44, 0, 4), lifted 1.81 |
| LLeg | (40, 0, −4), lifted 1.85 |
| Right arm | (76, 0, −20), dropped 0.6 |

FK result:
- soles at (±0.64, z −0.54/−0.42), lowest corners on the floor (±0.00);
- right palm on the stone at (0.96, −2.93, −0.74);
- head at z −0.71, ahead of the toes, so the pose is balanced over its support.

Hip roll is 4°. The thighs pitch forward and sink into the torso, the owner's reference look (`91 Shared References/Reference Collections/owner-screenshots/r6-crouch-tucked-leg-20261017.png`, viewed).

**The swan (`SWAN`).** The whole-body attitude lives in the root orientation (pitch −90: belly down, head forward); the pose only shapes the body:
- Root +10: the chest lifts against the legs, which reads as the arch;
- legs −10 (together);
- arms out at Z ±85 and slightly back (X −10);
- Neck +20: the face looks along the fall.

The legs have equal X and Z ≈ 0, so QA-ANI-15 (legs together) holds.

### 1.4 Joint ranges (C2 acceptance; validator warning above these)

| Joint | X | Y | Z | Translation |
|---|---|---|---|---|
| Root | −60 … +40 (spins via root orientation or the M3 clip) | −80 … +80 | −45 … +45 | y −2.0 … +0.4; xz ±1.2 (clip M3 only) |
| Neck | −35 … +50 | −70 … +70 | −15 … +15 | none |
| Shoulders | −90 … +180 | −45 … +45 | −120 … +120 (outward sign) | y −0.6 … 0 |
| Hips | −110 … +110 | 0 | −40 … +40 (≤ 20 when Root y ≤ −0.6) | y 0 … 2.0 |

The clip snapshots `HEEL_CONTACT` (Root X −164, Z −176) are Euler aliases of a 178° yaw, valid as quaternions. Key layers never interpolate through them: M3 plays as a clip.

### 1.5 Spaces, height convention, scale, clock

- **Root height.** The actor root (HRP) stays at **standing height**, 3.0 above the support, whenever he is on a surface. Every crouch lives in the Root joint translation. A roof stance is train y = 3.0; on the perch it is P.y + 2.94 (the pose's soles).
- **Airborne attitude** lives in the root orientation (segment `rot0`/`spin` or `keys` yaw/pitch/roll, YXZ). Poses never carry the whole-body pitch of a dive or flip.
- **Scale.** Actor-relative distances in this chapter scale by Spider-Man's double scale s_s (C7 §3.8; s_s = 1 in practice). World and train anchor points do not.
- **Clock.** Times are τ (brief §8.2) and lie on the 1/60 grid. Where the brief's time is off-grid, the layer starts on the grid with a compensating `from`, so contacts stay exact (for example, M3 starts at 10.25 with `from = 0.01`, which reaches local 0.16 at τ 10.40).
- **Plant points and the tuck.** An explicit plant gives the sole centre:
  - x and z are C3's;
  - y is the planted pose's sole-centre height: 0.15 in the standing stances, 0.22–0.25 in the three-point crouch, 0–0.05 in `LAND_LOW` and `NOSE_EDGE_LAND`.
  - C7's plant aims the leg but cannot shorten it, so every planted crouch or drop needs the plant to solve the leg's tuck as well (⟂C7, open question 7). Take-offs (16.60, 19.95) are the one place the HRP leaves standing height on a surface: the key's `vel` makes the spline dip about 0.28 before the jump.
- **Baked geometry.** The live city meshes are `CanQuery = false` with box collision, so nothing can raycast the city at runtime. Phase C bakes the perch P, the anchors and every plant point offline from the place file.

## 2. Clip inventory used

Max step is degrees per 60 Hz frame at 1.0×, measured from the decoded rows (the worst joint is named).

| Clip (`src`) | Duration | Contact | Used | from / speed | Mask / mode | Why | Max step |
|---|---|---|---|---|---|---|---|
| `SpiderClips316/Spider316_Idle` | 3.2 loop | — | 5.45–9.05 | 0 / 1 | full, override + additive crouch | Spider-Man's own ready breathing; the fighting stance base | 0.6 (Neck) |
| `…/Spider316_M1` | 0.42 | 0.10 | 9.30–9.70 | 0 / 1 | full | the **left** jab (left arm to X 117.5) | 25.2 (Left) |
| `…/Spider316_M2` | 0.42 | 0.11 | 9.60–10.05 | 0.01 / 1 | full | the right cross; its tail coils the torso 62° right, the heel kick's anticipation | 27.4 (Right) |
| `…/Spider316_M3` | 0.42 | 0.16 | 10.25–10.7167 | 0.01 / 1, then 0.70 on local 0.21–0.30 | full, `rootMotion = "keep"` | spinning back heel: 314° of torso turn about the planted left foot | 38.2 RLeg at local 0.267 → 26.7 at 0.70×, ≤ 28.5 with the 1.0667 catch-up |
| `…/Spider316_M4` | 0.42 | 0.12 | 11.15–11.55 | 0.02 / 1 | full | the two-hand web uppercut | 37.9 (Right, local 0.067–0.10) = declared snap |
| `…/Spider316_WebPull` | 0.45 | shot at 0.067–0.20 | 10.60–11.00 | 0 / 1 | upper | right-wrist web shot and pull (W-P) | 21.0 (Right) |
| `…/Spider316_Swing` | 1.8 | — | 4.40–4.85 | 0.10 / 1, `mirror = true` | {Right, Neck}, weight 0.6 | the left-hand swing: the mirrored clip puts the right arm out for balance | 34.7 only before 0.10 (skipped) |
| `…/Spider316_Zip` | 1.41 | — | 1198/60–20.30 | 0.10 / 1 | {Root, Neck, Right} | the zip arm and lean; legs overridden (together, tucked) | 31.9 only before 0.10 (skipped) |
| `HitPack323/Heavy2` | 0.50 | impact ≈ 0.05 | 12.95–13.25 | 0.017 / 1 | upper, **additive** (ref = first) | his recoil from the hammer, a blow from his left | 19.3 |
| `MovePack323/Climb` | 0.8667 loop | — | 14.70–14.95 | 0.30 / 1.6 | arms, weight 0.5, additive | hand-over-hand flavour while hauled up the wall | 22.3 × 1.6 = 35.7 → used additive at 0.5: ≤ 18 |
| `TacPack323/HurtIdle` | 2.633 loop | — | 25.50–26.30 | 0 / 1 | upper | the slump's arms and hunch | 0.4 |
| `LocoPack322/Run` (BZ1 Stylized Run 1) | 0.667 loop | right contact at 0 | 19.00–19.95 | 0 / 1.6 | {Root, Neck, Right, Left} | the sprint's arm pump and torso; legs keyed with plants | 15.5 → 24.8 at 1.6× |

Not used:
- `LocoPack322/Run2`: 37.8°/frame at 1.0× fails QA-ANI-01 by itself (conflict 6).
- `Spider316_WebJump` and `ZipLand`: covered by keys.
- `Slash1`: that is the target's (C3).
- Two clips were checked as receipts but not played: `MovePack323/Land` (its first frames step 42°) and `MovePack323/Crouch`, whose legs are translated 1.07 into the torso, confirming the tuck cheat as the pack's own practice.

Clip timing rules (C7 §3.2): SpiderClips316 rows are uniform at 30 fps over `duration`; pack clips use their own times.

The M1→M2→M3→M4 chain is seamless by construction: each clip's last frame equals the next one's first, measured. The overlaps below are cross-fades between equal or near-equal poses.

## 3. The pose library

The numbers are in §10 (`poses`). Every pose was evaluated by FK. "Ground" poses were solved so the lowest corner of each sole sits on the support within ±0.02. The leg lift `y` comes out of that solve, not out of a guess.

### 3.1 Act I and landings

| Pose | Used at | Description | Receipt |
|---|---|---|---|
| `PERCH_CROUCH` | 0.00–1.80 | Gargoyle crouch on the capstone: torso 45° forward, thighs pitched 40–44° and tucked, right palm on the stone, head level and forward | owner tucked-leg image; SM2 84 s (low forward weight) |
| `PERCH_LOOK` | 1.85–2.20 | Head snapped down and right toward the oncoming train (Neck (25, −35, 0)); torso follows 6° | M7 memory |
| `LAUNCH_COIL` | 2.50 | Rising coil: root up to −0.5, torso −28°, arms swept back to X −55, chin up | SM2 120 s (launch with an arm thrown up), Rivals swing sheet |
| `STEP_OFF` | 2.65–2.70 | Pitching off the edge: right leg pushing back (−28), left knee driving (38), arms opening | M3 memory |
| `DIVE_OPEN` | 2.85 | Arms opening to ±60, legs closing together | — |
| `SWAN` | 3.30–3.60 | Poster pose: arms ±85 slightly back, chest arched +10, legs straight together | M3 memory |
| `TUCK_DIVE` | 4.10 | Slight pike, left arm reaching up past the head toward the coming anchor (150), right arm back | M3 memory; Rivals 19.2 s (the reach) |
| `WEB_FIRE_L` | 4.25 | Left arm snapped to fire (the hand constraint aims it), right arm thrown back for counter-rotation | Rivals 19.2 s |
| `SWING_CATCH` | 4.40–4.53 | Taking the line: left arm straight up, right arm out (70), legs swept back together (−22) | Rivals 18.3–18.8 s (hanging under the line, legs trailing) |
| `SWING_LOW` | 4.65 | Knees-up tuck at the bottom: legs 72° and tucked 0.6 | Rivals 19.0 s tuck; SM2 438 s |
| `SWING_REACH` | 4.85 | The reach at release: legs extend forward (32), right arm forward (85) | Rivals 19.2 s |
| `FLIP_TUCK` | 4.95–5.00 | Tight ball: legs 100° tucked 0.9, arms hugging the shins | SM2 438 s |
| `LAND_REACH` | 5.06 | Unfolding: legs together at 20, right arm reaching for the roof, left arm back | Rivals 20.4–20.6 s |
| `THREE_POINT_LAND` | 5.20–5.35, 17.30–17.55 | Superhero landing: torso −40, root −1.6, left thigh 62 and right 24 (both tucked ~1.9), right palm on the roof, left arm back and out, head up | M6; owner tucked-leg image |

### 3.2 Act II

| Pose | Used at | Description | Receipt |
|---|---|---|---|
| `READY` | snapshot of `Spider316_Idle` frame 0 | the game's own Spider-Man stance | clip |
| `READY_LOW`, `READY_LOW_TRACK` | 11.55–12.95 | Low tucked stance (root −1.0, thighs 48/−4); TRACK lifts the chin to 38 to follow the airborne target | SM2 84 s |
| `WRIST_FLICK`, `HEAD_TILT` | 6.20–6.50, 7.00–7.30 | Right-arm shake-out (no wrists on R6: the shoulder twists −40 and rises), head roll 8° | brief |
| `SENSE_READ` | 8.15–8.55 | Head turns 40° toward the coming fist (Neck Y from +12 to −28) | M4 memory |
| `SLIP_START` | 9.05 | 25 % of the slip (the quaternion blend READY→SLIP), the pose reached in slowed time | computed |
| `SENSE_SLIP` | 9.25 | Lean-back slip to his left: Root (12, −4, 14), root −0.75 | M4 memory |
| `GUARD_ORTHO`, `GUARD_HIGH` | M1/WebPull start, M3 end | the two clip guard poses (orthodox, left foot forward) | clip |
| `JAB_CONTACT`, `CROSS_CONTACT`, `HEEL_CONTACT`, `UPPER_CONTACT`, `UPPER_FOLLOW` | contacts | clip snapshots at the contact frames | clip |
| `HEEL_COIL` | 10.01 | M2's last frame: torso turned 62° right, arms loaded | clip |
| `HEEL_CHAMBER` | 10.10–10.25 | Anticipation: torso 70° away, weight on the left (Root x −0.1), right thigh chambered 38° and lifted 0.35 | owner kick standard; Rivals 15.5–15.7 s |
| `WEB_SHOT_R`, `WEB_YANK_R` | 10.70, 10.85 | WebPull's arm extension; the yank pulls the arm to −35 with the torso back 8° and turned 14° | clip, M6 |
| `UPPER_CROUCH` | 10.95–11.15 | Anticipation crouch, root −0.8, arms low and back (−20) | owner standard |
| `COIL_SPRING` | 12.75–12.95 | Low stance with arms drawn back, about to spring after the target | brief |
| `HIT_HAMMER` | 13.00–13.10 | Driven down and right: torso −38 forward, rolled −22 toward the east edge, arms flung, legs closed | `HitPack323/Heavy2` (as the shape reference); SM2 566 s |
| `KNOCKED_SIDE`, `EDGE_GRAB` | 13.15, 13.30 | Tumbling over the edge (rolled −45); left arm thrown up to the edge (178) | Rivals hang sheet (one-arm reach) |
| `HANG_ONE_HAND`, `HANG_REACH`, `HANG_AIM` | 13.45–14.55 | Hanging along the car side by the left hand; the right hand reaching and missing; the right arm drawn back to fire | M1 memory |
| `STEP_LIFT_L/R` | additive | +18° and +0.25 lift on the stepping leg at mid-step | — |
| `WALL_STEP_R/L` | 14.80, 14.90 | Running up the car side: one thigh 75° up and tucked against the wall, arms reaching up the line | `MovePack323/Climb` (sampled rows) |
| `VAULT_ARCH`, `BACK_TUCK`, `LAND_LOW` | 15.10–15.60 | Back arched over the roof, then a tucked back somersault, then a low landing | M1 memory; SM2 438 s |
| `TWIN_FIRE`, `TWIN_YANK` | 16.05, 16.20 | Both arms forward; then both pulled back with the torso 18° back | M6 |
| `RUN_STEP_R/L`, `SPRING` | 16.30–16.60 | Two driving steps and the spring off the left toe, arms swept back | Rivals 16.0–16.5 s |
| `KICK_TUCK`, `FLYING_KICK_EXT`, `KICK_ROTATE_OUT` | 16.70–17.25 | Tuck; two-foot kick (hips 55 with torso back 35 and root pitch +15: legs horizontal, soles 2.70 ahead of the root); unfolding to land | Rivals kick sheet 26.4–26.7 s |

### 3.3 Act III

| Pose | Used at | Description | Receipt |
|---|---|---|---|
| `SURGE_BRACE`, `LOOK_FORWARD` | 17.60–19.00 | Wide low brace against the lurch, arms out for balance; then the head leads to the nose | M2 memory |
| `ZIP_PULL`, `PIN_SHOT_L` | 19.97–20.30 | Zip lean with the right arm up the line, legs tucked together; the left arm fires back-down at the lying target | `Spider316_Zip` |
| `NOSE_EDGE_LAND`, `NOSE_DROP` | 20.30, 20.42 | Crouched landing on the front edge; dropping over it, hands behind on the edge | M2 memory |
| `TS_BRACE` | 20.60 | Facing forward, back on the glass, arms spread Z ±80, feet forward and apart (Z ±10, no splits) | M2 memory |
| `TS_FIRE_R/L` | each stitch shot | The firing arm snaps up-back-out (X −30); torso and head turn 8–18° toward that wall | M5 memory |
| `TS_STRAIN`, `TS_SNAP_L`, `TS_HOLD` | 22.25–25.25 | Arms dragged back (X −35 to −40), torso arched 15–18°, head bowed; the snap flings the left arm to (−55, 0, −100) | M2 memory |
| `ARMS_DROP`, `SLUMP`, `LOOK_BACK`, `STRAIGHTEN` | 25.30–26.55 | Arms fall; hands to the knees; looks back up at the cocoon; straightens | `TacPack323/HurtIdle` |
| `HERO_EASE`, `SALUTE_UP`, `SALUTE_OUT` | 26.55–28.50 | Weight on one leg, relaxed arms, head out to the city; a two-finger salute read through the whole arm | M2 memory |

## 4. Beat-by-beat performance

Coordinates:
- city = brief §4.1;
- train = brief §4.1 with C7's measured spans (Nose 0.34–22.59, Mid 23.39–45.79, Rear 46.59–68.83, roofH 9.648 ⟂G1).

Every plant stays at least 0.6 from a car gap and 0.5 from an edge.

### 4.1 B0–B2 Cold open, the train, the hero (0.00–2.60)

**Root.** Segment R01 (`keys`, city). The HRP is held at H_P = SM − F̂·0.48 + (0, 2.94, 0), where:
- SM = the soles' midpoint, Phase C's raycast P (nominal (−24.5, 200.0, 372.0));
- F̂ = the facing, yaw −67.5° (ESE, brief S02).

Nominal H_P = (−24.94, 202.94, 372.18). It is held to 2.65 (`hold`).

**Layers.**

| Layer | Window | Content |
|---|---|---|
| body keys (mask: all but Neck) | 0.00–2.75 | `PERCH_CROUCH` 0.00 → hold to 1.85 → `PERCH_LOOK` 115/60 (four frames after the head) → hold to 2.20 → `LAUNCH_COIL` 2.50 (`smooth`) → `STEP_OFF` 2.65 (`out`) |
| head keys | 1.80–2.75 | Neck to (25, −35, 0) by 1.85 (`out`: the head snap leads); hold; to (25, 0, 0) by 2.50 |
| Root Y turn | 2.20–2.70 | inside the same key layer: Root Y −37.8 at 2.65, then 0 at 2.70 |
| noise | 0.00–2.20 | Root X, 0.8°, 0.4 Hz (breathing; the cap is 2°) |

The Root Y turn squares the torso to the train while the feet hold. The root yaw swaps from −67.5 to −105.3 over 2.65–2.70 (R01's last key), so the torso's world heading stays continuous (−105.3 both sides).

**Constraints.**
- C-01: `hand` Right at the stone point P + (0.42, 0, −0.30)·R(F̂) (⟂C3), weight 1 to 2.20, released by 2.25 as the arm swings back.
- C-02: `plant` RLeg and LLeg at "auto" from 0.00 to 2.65.
- C-03: the right toe stays on its corner from 2.65 to 2.70 (`plant` RLeg with `witness = "toe_R"`).
- `look` from 1.85 to 2.60 at the train's Mid roof (train (0, 0, 34)), lead 4, maxYaw 60, maxPitch 45.

**Information this body must give** (S02): stillness, then attention (the head snaps first), then commitment (the rise).

### 4.2 B3 The leap (2.60–4.20) and B4 the arrival (4.20–5.35)

The full route and its derivation are in section 5. In summary (city space, nominal, g_c = 84):

| Seg | τ | Kind | Values |
|---|---|---|---|
| R02 | 2.70–3.30 | ballistic | p0 (−24.66, 202.97, 372.26), v0 (11.0, 1.0, 3.0), g (0, −84, 0), rot0 (yaw −105.3, 0, 0), spin X −0.25 turn, `smooth3` |
| R03 | 3.30–3.60 | ballistic | auto; spin 0 (the swan hold) |
| R04 | 3.60–4.40 | ballistic | auto; spin X −0.0556 turn (to −110, head-down), `smooth3` |
| R05 | 4.40–4.90 | keys | the catch and the braked swoop, 12 keys (§5.3) |
| R06 | 4.90–5.10 | ballistic | p0 (−0.40, 62.33, 350.71), v0 (0, 0, −49), g 84, rot0 auto (−40, 0, 0), spin X −0.8889 turn, `linear` |
| R07 | 5.10 | transfer | city → train |
| R08 | 5.10–5.30 | keys (train) | declared skid (−0.40, 3.0, 37.00) → (−0.40, 3.0, 35.80) at 5.30, `out2`, yaw 0 |

**Layers 2.65–5.35.** One full-body key layer carries the shape changes:

| Key τ | Pose | Ease |
|---|---|---|
| 2.65 | `STEP_OFF` | — |
| 2.85 | `DIVE_OPEN` | `out` |
| 3.30 | `SWAN` | `smooth` (held 3.30–3.60) |
| 4.10 | `TUCK_DIVE` | `smooth` |
| 4.25 | `WEB_FIRE_L` | `out` |
| 4.40 | `SWING_CATCH` | `out` |
| 4.65 | `SWING_LOW` | `smooth` |
| 4.85 | `SWING_REACH` | `smooth` |
| 4.95 | `FLIP_TUCK` | `out`, hold 3 frames |
| 5.0667 | `LAND_REACH` | `smooth` |
| 5.20 | `THREE_POINT_LAND` | `out` |

Other layers in this window:
- `Spider316_Swing` (mirrored) adds the balancing right arm and a neck sway, 4.40–4.85, weight 0.6.
- Wind noise during the swan: 3.30–3.60 on Right, Left, Neck, 0.8° at 3 Hz.

**Constraints.**
- W-A aim: `hand` Left at the web A anchor (⟂C4/§5). Weight 0 → 1 over 4.2167–4.25, held to 4.90, released by 4.9333. The arm points along the line, so the "left arm straight up the line" read comes from the constraint, not from a guessed pose.
- C-04 landing: plants on both soles and a `hand` Right on the roof.
  - 5.10–5.30: the declared slide moves with the root (`slides` row: witness sole_R/sole_L/palm_R, 1.2 studs, dir (0, 0, −1), train).
  - From 5.30: plant `at = "auto"`.
  - The palm releases 5.40–5.50 as he rises.

### 4.3 B5 The standoff (5.35–8.00)

**Root.** R09 (`keys`, train) begins at 5.30 and runs through the fight (§4.4 table). From 5.30 to 9.05 it holds (−0.40, 3.0, 35.80), yaw 0 (facing the nose).

**Landing footprint** (from `THREE_POINT_LAND` FK): L_A = (−1.01, 0, 34.46), R_A = (0.21, 0, 35.77). Both are planted (`at` explicit) from 5.30 to 9.25 (L) and 9.45 (R). No foot moves until the slip.

**Layers.**

| Layer | Window | Content |
|---|---|---|
| keys | 5.10–5.65 | `THREE_POINT_LAND` held to 5.35, then rises toward `READY` by 5.60 (`smooth`); blendOut 0.15 into the clip |
| clip `Spider316_Idle` | 5.45–9.30 | loop, blendIn 0.15, full |
| keys **additive** | 5.45–9.05 | Root (−6, 0, 0, 0, −0.52, 0): the brief's 6° wind lean plus a 0.52 combat drop. The drop is what keeps the landing footprint inside rigid-leg reach (worst 2.05 of 2.062, `feetplan2.py`) |
| keys mask {Right} | 6.20–6.50 | the wrist flick: READY arm 6.20 → `WRIST_FLICK` 6.30 (`out`) → (20, 10, 4) 6.40 → READY arm 6.50 (`smooth`) |
| keys mask head | 6.95–7.35 | `HEAD_TILT` Neck roll 8 at 7.00, held to 7.25, back by 7.35 |

**Constraints.** `look` 5.40–8.15 at the target's head witness (⟂C3), lead 4 frames, maxYaw 50, maxPitch 25, rootShare 0.15. This keeps his attention on the threat during DLG_01 without any twitch: the look is a smooth aim, not keys.

The brief's "rises from the landing into READY 5.35–5.60" is met. His feet stay where they landed (a slightly longer stance into the wind) rather than shuffling into the clip's stance.

### 4.4 B6–B7 The sense and the exchange (8.00–12.75): root and footwork

**Root keys (R09, train, y 3.0, yaw 0).** These were verified for rigid-leg reach against every plant below (`feetplan2.py`, worst 2.05/2.062).

| τ | x | z | Note |
|---|---|---|---|
| 5.30 | −0.40 | 35.80 | after the skid |
| 8.55 | −0.40 | 35.80 | slip begins (slowed time) |
| 9.05 | −0.52 | 35.78 | 25 % of the slip at real-time resumption |
| 9.25 | −0.90 | 35.70 | slip complete (`out`); the head travels ≈ 0.9 west with the lean |
| 9.35 | −0.75 | 35.15 | lead step lands |
| 9.40 | −0.60 | 34.80 | **jab C-10** |
| 9.60 | −0.45 | 34.70 | |
| 9.70 | −0.40 | 34.55 | **cross C-11** |
| 9.95 | −0.45 | 34.70 | recoil, weight back |
| 10.25 | −0.60 | 34.80 | heel kick start: the left foot sits exactly at M3's stance spot |
| 10.6667 | −0.60 | 34.80 | kick ends (static; the clip's own Root translation carries the body over the support foot) |
| 10.85 | −0.55 | 34.60 | **yank** |
| 11.00 | −0.45 | 33.70 | skip-in |
| 11.10 | −0.40 | 33.15 | |
| 11.25 | −0.40 | 33.00 | **uppercut C-13** |
| 12.75 | −0.40 | 33.00 | |
| 12.95 | −0.20 | 33.20 | coiled to spring; struck (C-14) |

**Plants (train, y 0).** Steps lift the free sole by the stated height with the additive `STEP_LIFT` pose. A plant's blendIn of 0.05 pulls the landing foot exactly onto its spot.

| Foot | Plant spot | Interval | Next move |
|---|---|---|---|
| L | L_A (−1.01, 34.46) | 5.30–9.25 | step 9.25–9.35, lift 0.25 |
| L | L_B (−0.98, 34.16) | 9.35–10.85 | support foot of the heel kick (pivot on the spot) |
| L | L_C (−0.78, 32.36) | 11.00–12.95 | step 10.85–11.00, lift 0.20 |
| R | R_A (0.21, 35.77) | 5.30–9.45 | step 9.45–9.55, lift 0.20 |
| R | R_B (0.07, 35.39) | 9.55–10.05 | chamber 10.05; kick; retract |
| R | R_C (−0.13, 35.64) | 10.65–10.90 | M3's own replant spot = the planned placement |
| R | R_D (0.07, 33.84) | 11.05–12.95 | skip 10.90–11.05, lift 0.25 (both feet are off together for 0.05 s: an intended skip) |

**Re-deriving for C3's final witnesses.** The table above is the brief's blocking made feasible. If C3 moves a witness, move the contact-time root key so that `root = witness − R_yaw·offset`, with these offsets (HRP space, from the clips):

| Strike | Offset |
|---|---|
| jab | fist_L (−0.34, 0.86, −2.00) |
| cross | fist_R (0.20, 0.94, −2.40) |
| heel | sole_R (−0.56, −0.08, −2.19) |
| uppercut | fist_R (0.38, 0.89, −1.88) and fist_L (−0.43, 1.04, −1.69) |
| flying kick | soles (±0.50, −0.13, −2.70) at root pitch +15 |

Then shift the neighbouring plants by the same delta and re-run the reach check (pass: every hip-to-sole distance ≤ 2.06·s_s). The `strike` constraints absorb ≤ 0.4 of residual by re-aiming.

**Spacing note for C3 (⟂C3).** The brief's blocking puts the target 4.0–4.8 from him at the jab and cross. A rigid jab's fist reaches 2.0 ahead of his root, so with a guard about 0.85 in front of the target's root the root-to-root distance at contact must be about 2.85. The keys above therefore assume the target recovers to z ≈ 32.0, not 31.0, after the miss (open question 3).

### 4.5 B6 The sense (8.00–9.25): layers

The slow motion is authored on his own body; section 6 gives the joint-by-joint plan.

| Layer | Window | Keys |
|---|---|---|
| clip Idle | to 9.30 | speed {{7.95, 1}, {8.05, 0.1, "smooth"}, {8.95, 0.1}, {9.05, 1, "smooth"}}: his breathing slows with the world |
| keys head | 8.15–8.55 | READY head → `SENSE_READ` at 8.55 (`smooth`): Neck Y +12 → −28, 40° in 0.4 s |
| keys full | 8.55–9.30 | READY 8.55 → `SLIP_START` 9.05 (`in2`) → `SENSE_SLIP` 9.25 (`out`) → `GUARD_ORTHO` 9.30 (`smooth`; M1's first frame) |

**Constraints.**
- `look` 8.15–9.20 at the target's fist witness (⟂C3), lead 2, maxYaw 60.
- Plants hold L_A and R_A.

**C-09 head witness.** At τ 9.10 the head centre is at train ≈ (−1.40, 3.82, 35.85): the HRP (−0.73, 3.0, 35.74) plus the slip pose's head offset (−0.32, 0.69, 0.38) at 0.6 completion. C3 aims the fist to pass 0.5 ± 0.15 east of the head surface (head half-width 0.6 along x when facing south).

### 4.6 B7 The exchange (9.25–12.75): strikes

**Layer stack (all train space, facing south):**

| # | Kind | Window | Details |
|---|---|---|---|
| E1 | clip M1 | 9.30–9.70 | from 0; blendIn 0.05, blendOut 0.05 |
| E2 | clip M2 | 9.60–10.05 | from 0.01; blendIn 0.05 (M1's tail equals M2's start) |
| E3 | keys | 10.00–10.30 | `HEEL_COIL` 10.0167 → `HEEL_CHAMBER` 10.1667 (`smooth`) → held to 10.25 |
| E4 | clip M3 | 10.25–10.7167 | from 0.01; speed {{10.25, 1}, {10.45, 1}, {10.4667, 0.7}, {10.5833, 0.7}, {10.60, 1}}; `rootMotion = "keep"`; blendIn 0.05 from the chamber |
| E5 | clip WebPull | 10.60–11.00 | from 0; mask upper; blendIn 0.08 (over M3's recovery) |
| E6 | keys | 10.80–10.95 | Right arm `WEB_YANK_R` at 10.85 (`out`) with Root (8, 14, 0) — the yank |
| E7 | keys | 10.90–11.20 | `UPPER_CROUCH` 11.0167 (`smooth`) → held to 11.15 |
| E8 | clip M4 | 11.15–11.55 | from 0.02; blendIn 0.05 |
| E9 | keys | 11.45–12.95 | `READY_LOW_TRACK` 11.70 (`smooth`) → `COIL_SPRING` 12.80 (`in2`) |
| E10 | keys additive | 9.25–11.00 | combat drop Root y −0.55; its blendOut lets the crouch layers own the height |
| E11 | step lifts (additive keys) | | L 9.25–9.35, R 9.45–9.55, L 10.85–11.00, R 10.90–11.05; each `STEP_LIFT_x` peaks at mid-step |

**Strike phase tables** (owner standard, [R6 crouches and kicks owner standard](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)).

| Strike | Anticipation | Strike frames | Contact | Hold | Recovery end | Planned feet |
|---|---|---|---|---|---|---|
| Jab C-10 (left fist) | 9.25–9.3333: the lead step lands, torso turns −12 → loaded | 9.3333–9.40 (M1 local 0.033–0.10, 4 frames) | 9.40 | none (the clip holds the extension 4 frames) | 9.60 (M2 start pose) | L_B planted at 9.35, R_A |
| Cross C-11 (right fist) | 9.60–9.65: torso coils right to −22 | 9.65–9.70 (3 frames) | 9.70 | none | 10.05 (M2 end = coil) | rear foot planted at R_B by 9.55 |
| Heel C-12 (right sole) | 9.95–10.25 (0.30 s): coil −62 → −70, weight onto L_B, thigh chambered 38° and lifted 0.35, arms loaded | 10.25–10.40: spin 116° of torso yaw, leg extends in the last 4 frames (10.3333–10.40) | 10.40 | 2 frames (τ frozen) | 10.7167 (0.32 s) | right foot set down at R_C 10.65 |
| Uppercut C-13 (both fists) | 10.95–11.15: crouch to −0.8, arms low and back | 11.15–11.25 (6 frames) | 11.25 | 2 frames | 11.70 (into `READY_LOW_TRACK`) | L_C 11.00, R_D 11.05 |

**Strike constraints** (`window` 0.10, bell centred on the contact; ⟂C3 witnesses):

| Strike | Limb | Witness | Target | Hold |
|---|---|---|---|---|
| jab | Left | fist_L | target guard_R | — |
| cross | Right | fist_R | target guard_L | — |
| heel | RLeg | sole_R | target guard (forearms) | 2 |
| uppercut | Right and Left (two rows) | fists | target chin/chest | 2 |

**Web constraints.**
- W-P: `hand` Right at the target's chest, 10.6833–10.85.
- Released at 10.85: the arm then follows the yank keys.

**Declared snaps** (`snaps`): {"spider", "Right", 11.1833, 11.2333}, M4's arm drive at 37.9°/frame for 2 frames. That is ≤ 45° and ≤ 3 frames (QA-ANI-02). Nothing else in Act II exceeds 30°.

**Arcs to verify** (brief §7.2):
- The jab and cross fists rise slightly into contact. M1's fist goes from y −0.34 to +0.86 in HRP space; M2's from −0.18 to +0.94.
- The shoulder leads the fist by 1–2 frames, and the hips lead the shoulder. The clips start the Root turn first: M2's Root moves at local 0.067, the arm at 0.10.
- The heel sole sweeps a horizontal circle around L_B with a monotonic 314° torso turn (one direction).

### 4.7 B8 The reversal (12.75–14.55)

**Root.**

| Seg | τ | Kind | Values |
|---|---|---|---|
| R10 | 12.95–13.30 | ballistic (train) | p0 (−0.20, 3.0, 33.20), v0 (14.9, −3.8, −0.6), g 60; rot0 (0, 0, 0); spin about local Z −0.10 turn (rolled 36° toward the edge, `smooth3`); thrown east, crosses the roof edge at 13.15 |
| R11 | 13.30–14.70 | hang (train) | `hand = "Left"`, point (roofHW, 0, 33.0) (⟂G1), orientation keys pitch −35 (wind trail), yaw 0, roll +12 (body clear of the car wall by ≥ 0.1: FK gives a 4.17 minimum x for a 4.0 wall); sway {amp = 14, hz = 0.85, decay = 0.17} (settles in 0.5 s) |

Nominal root during the hang: (5.30, −1.51, 33.94). The composer solves it from the palm each frame (C7 §3.5).

**Layers.**

| Window | Content |
|---|---|
| 12.95–13.25 | clip `HitPack323/Heavy2`, upper, additive (ref = first), from 0.017, weight 0.8: the recoil is layered on top of his crouch, so the crouched legs never snap to the clip's standing frame |
| 12.95–13.35 | keys `COIL_SPRING` → `HIT_HAMMER` 13.05 (`out`) → `KNOCKED_SIDE` 13.15 (`smooth`) → `EDGE_GRAB` 13.30 (`out`) |
| 13.30–14.70 | keys `HANG_ONE_HAND` 13.45 (`smooth`) → hold → `HANG_REACH` 13.90 (`smooth`) → `HANG_ONE_HAND` 14.10 → `HANG_AIM` 14.30 (`smooth`) → held to 14.50 → right arm released to the W-V `hand` constraint from 14.5167 |

**Constraints.**
- C-16: the hang segment itself holds the left palm on the edge, 13.30–14.7167. From 13.30 the `hand` Left weight is 1, so the arm aims straight at the edge point.
- `look` 13.60–14.50 at the target's head (he watches the stomp coming), lead 3, maxPitch 50.
- W-V aim: `hand` Right at the W-V anchor, 14.50–15.20 (weight up over 14.50–14.55).

**Information.** He is in danger: the body trails the wind 35° back, legs together, with a sway that settles. The free hand tries and fails before the web.

### 4.8 B9 The vault (14.55–15.95)

| Seg | τ | Kind | Values |
|---|---|---|---|
| R12 | 14.70–14.95 | keys (train) | the line hauls him up the side (§7) |
| R13 | 14.95–15.60 | ballistic (train) | p0 (3.60, 1.80, 35.60), v0 (−6.46, 21.35, 9.85), g 60; rot0 auto; spin about local X +1.0 turn (backward somersault), `smooth3` over the segment; apex 5.6 above the roof at 15.31, passing 2.6 studs north of the target; lands (−0.60, 3.0, 42.0) |
| R14 | 15.60–16.60 | keys (train) | land, yank, two steps (§4.9) |

**Layers.**
- keys: `WALL_STEP_R` 14.80, `WALL_STEP_L` 14.90 (`smooth`), `VAULT_ARCH` 15.10, `BACK_TUCK` 15.30 (`out`), held to 15.48, `LAND_LOW` 15.65 (`out`).
- `MovePack323/Climb` arms, additive 0.5, 14.70–14.95.

**Constraints.**
- C-20: `plant` RLeg at 14.80 and LLeg at 14.90 on the car side wall (witness sole, train space, 2 frames each, then released; ⟂C3 wall points (4.0, −1.0, 34.4) and (4.0, 0.2, 35.1)).
- C-21: `plant` both feet at "auto" from 15.60.

### 4.9 B10 The finisher (15.95–17.55)

**Root.**

| Seg | τ | Kind | Values |
|---|---|---|---|
| R14 | 15.60–16.60 | keys | (−0.60, 3.0, 42.00) at 15.60 and 16.05 (yaw 0) → 16.25 (−0.55, 3.0, 42.10): the yank leans him back → 16.30 (−0.50, 3.0, 41.60) right step → 16.45 (−0.45, 3.0, 40.80) left step → 16.60 (−0.40, 3.0, 40.45) spring, `in2` |
| R15 | 16.60–17.00 | ballistic | p0 auto, v0 (1.0, 13.6, −8.1) solved from the C-25 witness: v0 = (p_c − p0 − ½g·0.16)/0.4 with p_c = chest − sole offset; g 60; rot0 (0, −20, 0) (pitch −20, leaning into the spring); spin local X +0.0972 turn (to pitch +15), `in2` |
| R16 | 17.00–17.30 | keys | (−0.0, 3.63, 37.20) at 17.00 → (−0.15, 3.70, 36.20) at 17.15 (`out`; the legs push off the chest) → (−0.30, 3.0, 35.00) at 17.30 (`in2`), pitch +15 → −10 → 0 |

**Layers.**

| Window | Content |
|---|---|
| 15.60–16.65 | keys `LAND_LOW` 15.65 → `READY_LOW` 15.90 → `TWIN_FIRE` 16.05 (`out`) → `TWIN_YANK` 16.20 (`out`) → `RUN_STEP_R` 16.30 → `RUN_STEP_L` 16.45 → `SPRING` 16.60 (`smooth`) |
| 16.60–17.35 | keys `KICK_TUCK` 16.75 (`out`) → held to 16.8833 → `FLYING_KICK_EXT` 17.00 (`in`: the strike frames are the last 7) → held 3 frames → `KICK_ROTATE_OUT` 17.15 → `THREE_POINT_LAND` 17.30 (`out`) |

**Constraints.**
- W-Y1/Y2: `hand` Right and `hand` Left at the target's torso offsets (C4 table), 16.0167–16.20.
- C-21..C-24 plants:

| Foot | At | From | Released |
|---|---|---|---|
| L | (−1.10, 41.20) | 15.60 | 16.38 |
| R | (0.10, 42.70) | 15.60 | 16.22 |
| R | (0.05, 41.10) | 16.30 | 16.53 |
| L | (−0.85, 40.20) | 16.45 | 16.60 (last contact, the toe: witness toe_L) |

- **C-25:** `strike` RLeg and LLeg, witness sole_R / sole_L, at the target's chest (⟂C3), t = 17.00, window 0.12, hold 3.
- C-26: plants "auto" from 17.30, plus `hand` Right on the roof 17.30–17.55.

**Phase table C-25.**

| Phase | Interval |
|---|---|
| Anticipation | 16.30–16.60 (0.30 s: two driving steps, the spring crouch, arms swept back) |
| Strike | 16.8833–17.00 (7 frames, tuck → full extension, torso pitch change 45°) |
| Contact and hold | 17.00, 3 frames |
| Recovery | 17.05–17.30 (0.25 s) to the planned landing at (−0.30, 35.0) |

### 4.10 B11–B12 The runaway and the run (17.55–20.65)

**Root.**
- R17 (`keys`, train) 17.30–19.00 holds (−0.30, 3.0, 35.00).
- 19.00–19.95 the run, with z = 35.0 − s(t):
  - s = 23.75·u² for u = t − 19.00 ≤ 0.40;
  - then s = 3.8 + 19·(u − 0.40);
  - keys every 0.05 s from this formula, x drifting from −0.30 to −0.10.
- R18 (`keys`) 19.95–20.30, the zip, a straight slightly rising line (brief §7.2): (−0.10, 3.0, 20.55) at 19.95 → (−0.05, 3.40, 11.20) at 20.12 → (0.0, 3.0, 1.90) at 20.30 (`out`), pitch −20.

**Layers.**

| Window | Content |
|---|---|
| 17.30–17.60 | keys `THREE_POINT_LAND` held |
| 17.60–19.05 | keys `SURGE_BRACE` 17.95 (`smooth`) → `LOOK_FORWARD` 18.10 |
| 17.60–17.95 | additive Root X +6 at 17.6667 → 0 at 17.95: the lurch throws him back and he recovers |
| 19.00–19.95 | clip `LocoPack322/Run` at 1.6×, mask {Root, Neck, Right, Left} |
| 19.00–19.95 | legs keyed `RUN_STEP_R/L` alternately at each touchdown |
| 19.95–20.32 | keys `ZIP_PULL` 19.9833 (`out`) → `PIN_SHOT_L` 20.1167 → `ZIP_PULL` 20.20 → `NOSE_EDGE_LAND` 20.30 (`out`) |
| 1198/60–20.30 | clip `Spider316_Zip` {Root, Neck, Right} from 0.10 |

**Run steps** (touchdown, foot, train z):

| Touchdown | Foot | z | Note |
|---|---|---|---|
| 19.20 | R | 33.7 | |
| 19.40 | L | 30.7 | |
| 19.60 | R | 27.3 | |
| 19.70 | L | 24.5 | 1.1 clear of the gap at 23.39 |
| 19.90 | R | 20.9 | over the gap in flight; the last contact C-28 at 19.95 |

Each stance is 0.08–0.10 s with `plant` at the explicit spot.

**Constraints.**
- `look` 17.95–19.00 at train (0, 2, 0) (the nose), lead 4: head first, then the 15 % root share.
- W-Z: `hand` Right at train (0, 0, 0.84), 19.95–20.30.
- W-N1: `hand` Left at the target's chest, 20.10–20.20.
- C-29: plants "auto" from 20.30.

### 4.11 B12–B16 The stop, the edge, the web (20.30–28.50)

**Root.**
- R19 (`keys`, train) 20.30–20.60: (0.0, 3.0, 1.90) → (0.0, SP.y + 3.60, SP.z + 0.80) at 20.42 (sitting on the edge, `in2`) → (0.0, SP.y + 2.82, SP.z + 0.97) at 20.60 (`out`), yaw 0. SP is the measured stand point (C7 `consts.standPoint`, brief §7.4).
- R20 (`keys`) 20.60–28.50 holds SP + (0, 2.82, 0.97) except:
  - the slide: z of the root −0.25 by 23.05 (`out2`), so the soles travel 0.4;
  - the settle response: 24.95–25.25 he does not move, since the train frame carries him.

**Layers** (keys unless noted):

| Window | Content |
|---|---|
| 20.30–20.60 | `NOSE_EDGE_LAND` 20.30 → `NOSE_DROP` 20.42 (`smooth`) → `TS_BRACE` 20.60 (`out`) |
| 20.65–22.25 | per stitch shot (R1 20.70, L1 20.90, R2 21.10, L2 21.30, R3 21.50, L3 21.70, R4 21.90, L4 22.10): `TS_FIRE_x` at the fire time −0.0333 → back to `TS_BRACE` at +0.15 (`out`, a 3-frame snap and a 6-frame return) |
| additive per bite | Shoulder X −3 on the biting side at each taut time (C4: stick + 0.4333), decaying over 0.20 s (`out`) |
| 22.10–22.30 | `TS_STRAIN` 22.30 (`smooth`) |
| 22.25–24.95 | noise Root, Right, Left, 0.6°, 9 Hz |
| 22.90 / 23.00 | `TS_SNAP_L` 22.95 (`out`), `TS_FIRE_L` 23.00, `TS_STRAIN` 23.15 |
| 23.65 / 23.75 | the mirror of `TS_SNAP_L` on the right side, then `TS_FIRE_R` |
| 24.10–24.95 | `TS_HOLD` |
| 25.30 | `ARMS_DROP` (`out`) |
| 25.50–26.20 | clip `TacPack323/HurtIdle`, upper, weight 0.7, over keys `SLUMP` 25.65 |
| 26.10–26.50 | `LOOK_BACK` 26.30 (`smooth`) |
| 26.30–26.55 | `STRAIGHTEN` 26.55 |
| 26.55–28.50 | `HERO_EASE`; head out to the city at 27.20; `SALUTE_UP` 27.40 (`out`), `SALUTE_OUT` 27.60 (`smooth`), `HERO_EASE` 27.95 |
| 25.65–26.20 | noise Root X 1.2°, 0.6 Hz (one slow breath) |

**Constraints.**
- C-30: `plant` both soles at their brace positions (explicit; from `TS_BRACE`: SP ± (0.85, 0, 0) projected on the measured surface), 20.60–28.50. The `slides` row C-30 covers 22.30–23.05, 0.4 studs, dir (0, −0.3, −1)·norm (down the nose slope).
- The back stays on the glass: no constraint kind exists. The root keys put the torso's back plane at SP.z + 1.47 ⟂G1; Phase C adjusts the root z if the windshield is elsewhere.
- Stitch aims: `hand` Right/Left at each strand's anchor (C4 table), from fire − 0.0333 to fire + 0.0833, then released to the pose.
- `look` 26.10–26.50 at the cocoon (train (0, 1.5, 16)), maxYaw 70, rootShare 0.3.

## 5. The leap of faith and the swing (B3–B4)

### 5.1 The finding: the brief's swing cannot be a simulated pendulum

Brief §4.6 asks for a dive at g_c (60–120) from the perch (y ≈ 200), web A on an east facade at least 20 above his hand, a non-lengthening pendulum (shortening ≤ 12 %), release at 4.90 and a landing at 5.10 on the Mid car at train speed. I solved this offline (`swing.py`, `swing2.py`):

1. **Energy.** Falling 140 studs at g ≥ 60 gives ≥ 130 studs/s. A frictionless pendulum only adds speed as he swings down, but the landing needs about 49 (train 36 + skid 13).
2. **Geometry.** The low point of any pendulum is under its anchor. On a facade that is |x| ≥ 18: the sidewalk, not the track. A physical swing from an east anchor ends drifting east, so the skid cannot be the straight −z line the brief requires.
3. **Search.** Nelder–Mead over v0, g, quadratic drag, anchor and reel found no solution under 5 studs of landing error with lateral speed under 8, even with drag at its limit.
4. **The brief's starting anchor** (23.9, 185, 312) leaves the rope's low point at y ≈ 97, which is 40 studs above the roof.

### 5.2 The fix: an authored route with a true catch

The leap is a true parabola. The catch is a true rope event. The swing between catch and release is an **authored arc** whose hand-to-anchor distance never grows (QA-checkable), timed by a monotone braking schedule. Films do this. The only physics given up is energy, and the eye does not audit energy.

**The rules Phase C's solver applies** (re-run with the measured P, roofH, anchor raycasts and V_C):
1. Dive: parabola from the push-off, g_c ∈ [60, 120], horizontal velocity constant (QA-ANI-14).
2. Setback clearance ≥ 3 (body bottom vs the 156-high face at x = −18).
3. The anchor A is ≥ 20 above the hand at 4.25, raycast-valid on the east facade with z ∈ [290, 380] and a clear line.
4. Catch at 4.40: the radial (outward) velocity component is removed in one frame. This is the declared W-A taut event, exempt from QA-ANI-04 like a landing (⟂C8).
5. Swoop 4.40–4.90: a Hermite arc from the catch state to the release state; ‖hand − A‖ is non-increasing (≤ 0.01 per frame of growth, total shortening ≤ 12 %); speed decreases monotonically. The schedule is v(u) = 49 + (v_catch − 49)·(1 − u)^p, with p solved so the arc length matches.
6. Release 4.90 with v = (0, 0, −(36 + 13)): pure −z, so the skid is straight. A 0.2 s parabola then lands at train (−0.4, 3.0, 37.0) at 5.10.

### 5.3 The nominal solution (vC 36, Z0 487.508, roofH 9.648)

**Inputs.** g_c = 84. p0 = (−24.66, 202.97, 372.26) at 2.70; v0 = (11.0, 1.0, 3.0). He leaps east and slightly north, toward the oncoming train; the nose passes under the perch at 3.209 (C7).

**Results.**
- Setback clearance 4.34.
- A = (23.9, 140, 290), 34.4 above the hand at 4.25.
- Catch at T = (−5.96, 83.29, 377.36), which is train z 48.25: over the Rear car's front end, 25.9 above the roof.
- Incoming speed 142.4; radial 73.6 removed; post-catch (31.3, −103.3, −56.3), 121.7 studs/s.
- Swoop arc 36.4 studs, p = 2.05; the line shortens from 108.35 to 101.72 (6.1 %), growth 0.001.
- Max acceleration outside the catch and the release: 330 studs/s² (QA-ANI-04 ≤ 400).
- Release R = (−0.40, 62.33, 350.71).
- Landing (−0.40, 60.65, 340.91), train-relative velocity (0, −16.8, −13.0).

**R05 keys** (city, position; orientation as YXZ pitch/yaw/roll):

| τ | Position | Pitch, yaw, roll | Note |
|---|---|---|---|
| 4.40 | auto | (−110, −105.3, 0) | end of the dive |
| 4.4667 | (−4.11, 77.07, 373.68) | (−78, −58, 4) | the line swings him under it |
| 4.5333 | (−2.76, 72.22, 369.88) | (−51.5, −18, 0) | |
| 4.60 | (−1.74, 68.34, 366.22) | (−48.1, −11.8, −5.0) | |
| 4.65 | (−1.21, 66.18, 363.50) | (−45.9, −7.3, −8.4) | |
| 4.70 | (−0.85, 64.54, 360.82) | (−43.6, −2.7, −11.6) | |
| 4.75 | (−0.61, 63.38, 358.20) | (−41.4, 1.7, −14.6) | |
| 4.80 | (−0.48, 62.62, 355.66) | (−39.1, 5.9, −17.3) | |
| 4.85 | (−0.41, 62.21, 353.16) | (−37.0, 9.5, −19.4) | |
| 4.90 | (−0.40, 62.33, 350.71) | (−40, 0, 0) | squared for the flip |

The catch rotation peaks at 15.4°/frame (QA-ANI-03 ≤ 20). From 4.5333 the body's long axis is within 20° of the line (it is the line: up = unit(A − root)). The 4.85–4.90 squaring leaves the line by up to 25° in the last three frames, at the release (conflict 2).

Brief §7.2 asks for the dive's pitch to go one way only: 0 → −110 is monotonic through 4.40, and the catch reverses it as a new event. All positions shift with the solver's A, P and roofH; Phase C recomputes them with `act1c.py`'s method.

### 5.4 The flip, landing and skid

**The flip.** R06 spins −320° about his right axis (one forward rotation, from −40° to upright) over 0.20 s, linear: 26.7°/frame, a declared spin (QA-ANI-03). The legs stay together in `FLIP_TUCK`.

**The landing.** At 5.10 the root reaches standing height in train space; the vertical 16.8 studs/s is absorbed by the Root joint dropping 1.6 over 5.10–5.20 (`out`: an initial rate of 32 studs/s, so the torso keeps moving down through the contact instead of stopping dead).

**The skid.** The skid is a straight −z line of 1.20 over 5.10–5.30, from 13 studs/s to 0 (`out2`). The brief's C-04 window is used; its S04 text says 5.25, which would need 16 studs/s at touchdown, above the brief's own velocity cap (conflict 3).

## 6. The slow motion (S06)

The world runs at 10 % from 7.95 to 9.05. His body is authored, not warped. The camera moves at full speed (⟂C1).

| τ | Head (Neck) | Torso (Root) | Arms | Legs | Note |
|---|---|---|---|---|---|
| 7.95–8.15 | Idle at 0.1× | Idle at 0.1× | Idle | planted | everything slows with the world |
| 8.15 | starts | — | — | — | the eyes lead: the head moves first |
| 8.15–8.55 | Y +12 → −28 (40°), `smooth`; 4 frames ahead of everything | still | still | planted | the read: deliberate, calm |
| 8.55–9.05 | to `SLIP_START` (`in2`) | lean begins: Root Z → +3.8, X → −1.3, drop −0.13 | right shoulder starts back (24 → 13) | planted (L_A, R_A) | 25 % of the slip in 0.5 s, so slow it reads as a decision |
| 9.00–9.05 | | | | | real time snaps back; the slip's speed rises over these 3 frames (`in2` tail), so there is no velocity step |
| 9.05–9.25 | to `SENSE_SLIP` (`out`) | lean completes, Root (12, −4, 14), drop −0.75; root travels 0.38 west | right arm to (−20, 0, 22) | planted | 75 % in 0.2 s (12 frames): fast, at most 3°/frame |
| 9.10 | | | | | the fist passes 0.5 from his head (C-09, ⟂C3) |

The slip is to his **left** (+Z: west, away from the east camera), leaning back 12°. The fist passes on his right (east). The brief asked chapter 2 to fix these signs from §9.5.

## 7. The reversal and recovery (B8–B9)

**Knocked off (12.95–13.30).**
- The hammer lands on his upper back while he is coiled (`COIL_SPRING`).
- During the 2-frame hold the additive Heavy2 recoil is already at its first frame.
- From 12.9833 (real) the parabola throws him east at 14.9 studs/s.
- Heavy2 drives the upper body (torso pitched, rolled toward the edge).
- He crosses the edge at 13.15 rolled −36°.
- At 13.30 the left arm reaches the edge and the hang takes the root.
- The velocity change at the grab (14.9 east, 24.8 down → the sway) is the declared C-16 contact.

**The hang (13.30–14.70).**
- Facing south (the train's travel), his left side to the car, the body trailing 35° back in the wind.
- The legs stay together (QA-ANI-15 is not even needed here, since he is supported).
- The sway: 14° about the hand, 0.85 Hz, decaying with τ = 0.17 s.
- 13.90: the right hand crosses over his head toward the edge and misses (`HANG_REACH`, 0.2 s up, 0.2 s back).
- 14.30–14.50: the right arm draws back (`HANG_AIM`), the wind-up for the web.

**The vault (14.55–15.60).**
- 14.55 web V leaves the right wrist back and up over his right shoulder to the west facade. The line starts north of the target (his right hand is north of his body) and stays ≥ 2 studs from the target's stomping foot at 33.0.
- 14.70 taut; 14.72 the hand lets go.

R12 keys (train):

| τ | Position | Pitch, yaw, roll | Note |
|---|---|---|---|
| 14.70 | auto | (−35, 0, 12) | |
| 14.80 | (4.90, −0.60, 34.50) | (−20, 25, 6) | right sole on the wall: half-turned to the car |
| 14.90 | (4.20, 0.70, 35.20) | (−5, 25, 0) | left sole on the wall |
| 14.95 | (3.60, 1.80, 35.60) | (20, 0, 0) | over the edge, arching back |

Then R13's ballistic arc carries him back and up (apex 5.6 above the roof at 15.31) through one backward somersault (+360°, `smooth3` over 0.65 s, peak 13°/frame), landing at (−0.60, 3.0, 42.0) facing south in `LAND_LOW`, at least 3.8 from the gap.

The line constraint: with the brief's V (−17.9, 100, z + 30) the hand-to-anchor distance grows by 3.6 studs while attached. With a city anchor and the train moving at 36, a rigid line would yank him 20+ studs back. So the vault arc is authored, and C4 draws W-V taut with its tension easing after 14.95; the web reads as elastic (conflict 4). If the lead wants a non-growing line, Phase C can search V for zero growth over 14.70–14.95. The keys path alone, before the ballistic arc, passes with V ≈ (−17.9, 120, z + 15) at a 3.4 % shortening (`vault.py`).

## 8. The train stop (B12–B16)

**The zip (19.95–20.30).**
- Last contact 19.95 (C-28, right sole at train z 20.9).
- Web Z sticks one frame later (C4).
- The root travels 18.7 studs in 0.35 s on a straight line rising 0.4, body tucked (legs 56° together, overriding the Zip clip's staggered legs), clearing the lying target (z 16) by ≥ 1.8.
- 20.1167: the left arm snaps back-down; the `hand` aim at the target's chest is the pin shot.
- 20.30: he lands on the front edge (`NOSE_EDGE_LAND`, feet at train z 0.73 and 2.33).

**The drop.**
- 20.30–20.42: hands to the edge behind him (`NOSE_DROP`: arms back at X −60), feet swing down.
- 20.42–20.60: he slides down onto the stand point.
- Braced by 20.60 (`TS_BRACE`).

**Brace geometry** (FK; ⟂G1 for SP):

| Item | Value |
|---|---|
| Root | SP + (0, 2.82, 0.97) |
| Soles | SP ± (0.85, 0, 0) |
| Torso back plane | SP.z + 1.47 |
| Palms | root + (±2.56, 0.73, −0.04), i.e. SP + (±2.56, 3.55, 0.93) |
| Chest centre (Y_SP for C1) | SP.y + 3.32 |

C4 assumed palms at train (±2.4, −2.1, −1.2), so these values replace that assumption (⟂C4).

**Each stitch shot.**
- The firing arm swings from Z ±80 / X −10 to Z ±75 / X −30 in 3 frames (≤ 7°/frame), while the `hand` aim pulls it onto the strand's anchor.
- The torso and head turn 8–18° toward that wall.
- Everything returns in 6 frames.
- At the strand's bite (C4) the same shoulder recoils −3° back over 0.2 s; the train sheds speed in the same frames.

**Strain (22.25–24.95).**
- `TS_STRAIN`: arms back to X −35, torso arched 15°, head bowed 20°.
- The tremble noise is 0.6° at 9 Hz, under the 2° cap and on only three joints, so it reads as effort, not jitter.
- The feet slide 0.4 down the nose (declared C-30) as the arch deepens.
- 22.90: L1 snaps. The left arm is flung out and back (`TS_SNAP_L`: Z −100, X −55 in 3 frames, then 7 frames back) and the torso twists 6° right.
- 23.00: he fires L5 (`TS_FIRE_L`).
- 23.65 / 23.75: the same on the right, mirrored.

**The stop and after.**
- 24.10 `TS_HOLD` (the deepest arch).
- 24.95 the stop: the body does not move through the settle surge; the train frame carries him.
- 25.30 arms drop.
- 25.50 slump (HurtIdle torso and arms over the planted legs, one slow breath).
- 26.10 looks back up over his left shoulder at the cocoon (Root Y +22, Neck Y +45).
- 26.30–26.55 straightens.
- 26.55 `HERO_EASE`: weight on the left leg, right knee relaxed (hip +8).
- 27.20 the head turns out to the city.
- 27.40 the salute: the right arm to the brow (`SALUTE_UP`, X 135, Z −40), then flicked out (`SALUTE_OUT`, 0.2 s).
- Settles by 27.95 and holds under the fade.

## 9. Owner-standard proofs

**Kicks** (QA-ANI-09; [R6 crouches and kicks owner standard](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md); [Critique rigid-leg kicks through support and return](../../../../02%20R6%20Animation/Development%20Encyclopedia/Combat%20Animation%20Studies/Animation%20Direction/03%20Critique%20rigid-leg%20kicks%20through%20support%20and%20return.md)):

| Check | C-12 spinning heel | C-25 flying kick |
|---|---|---|
| Anticipation 0.15–0.30 s | 9.95–10.25 = 0.30: coil, weight onto L_B, thigh chambered, arms loaded | 16.30–16.60 = 0.30: two steps, spring crouch, arms swept back |
| Strike 3–6 frames (C8: kicking-hip run ≥ 4°/frame, 0.10–0.20 s) | leg extension 10.3333–10.40 = 4 frames (RLeg −9 → −110); spin from 10.25 | 16.8833–17.00 = 7 frames (hips 110 → 55, torso pitch −5 → +50 world) |
| Root yaw 30–90° or torso pitch ≥ 15° in [c − 0.3, c] | **torso** yaw 116° in [10.10, 10.40] (clip Root joint); HRP yaw 0 (conflict 7) | torso pitch change 45° (root pitch −20 → +15 plus Root X +15 → +35) |
| Torso back as a counterweight | M3 contact torso pitch −16 with the leg at −110 | torso back 35° against straight legs |
| Support foot pivots, planted | L_B planted 9.35–10.85, drift 0 by the plant; the clip's own sole is fixed at (−0.38, −0.64) | airborne: N/A (no support) |
| Arms opposite | M3 arms swing to Z +60/−30 against the spin | arms swept back (X −60) |
| Contact hold 2 frames | 2 (hold at 10.40) | 3 (hold at 17.00) |
| Recovery 0.2–0.4 s to a planned foot placement | 10.40 → 10.7167 = 0.32 s; right foot to R_C at 10.65 | 17.05 → 17.30 = 0.25 s; landing at (−0.30, 35.0) |

**Crouches** (hip roll ≤ 20° whenever the root is more than 0.6 below standing; QA-ANI-08):

| Pose | Root drop | Hip roll R/L | Soles' lowest corners |
|---|---|---|---|
| PERCH_CROUCH | 1.5 | 4 / 4 | ±0.00 |
| THREE_POINT_LAND | 1.6 | 3 / 3 | ±0.00 |
| READY_LOW(_TRACK), COIL_SPRING | 1.0 | 4 / 4 | ±0.00 |
| UPPER_CROUCH | 0.8 | 3 / 3 | ±0.00 |
| LAND_LOW | 1.2 | 3 / 3 | ±0.00 |
| SURGE_BRACE | 0.9 | 8 / 8 | ±0.00 |
| NOSE_EDGE_LAND | 1.3 | 3 / 3 | ±0.00 |
| SENSE_SLIP | 0.75 | 14 / 10 | ±0.00 (pose); in play the slip root moves 0.38 west with the feet held, so the plant re-aim adds ≤ 6° (≤ 20 total) |

Every crouch drops the root and tucks the thighs (translations 0.5–1.9) instead of splaying.

## 10. Complete data (C7 schema)

`poses` (child `poses`, C2 part). The full table follows; C3 adds the target-only poses.

```lua
return {
    PERCH_CROUCH = { Root = {-45, 0, 0, 0, -1.5, 0}, Neck = {45, 0, 0}, Right = {76, 0, -20, 0, -0.6, 0}, Left = {20, 0, -12}, RLeg = {44, 0, 4, 0, 1.81, 0}, LLeg = {40, 0, -4, 0, 1.85, 0} },
    PERCH_LOOK = { Root = {-45, -6, 0, 0, -1.5, 0}, Neck = {25, -35, 0}, Right = {76, 0, -20, 0, -0.6, 0}, Left = {20, 0, -12}, RLeg = {44, 0, 4, 0, 1.81, 0}, LLeg = {40, 0, -4, 0, 1.85, 0} },
    LAUNCH_COIL = { Root = {-28, 0, 0, 0, -0.5, 0}, Neck = {25, 0, 0}, Right = {-55, 0, 12}, Left = {-55, 0, -12}, RLeg = {22, 0, 3, 0, 0.54, 0}, LLeg = {40, 0, -3, 0, 0.56, 0} },
    STEP_OFF = { Root = {-34, 0, 0, 0, -0.2, 0}, Neck = {30, 0, 0}, Right = {-30, 0, 35}, Left = {-30, 0, -35}, RLeg = {-28, 0, 0}, LLeg = {38, 0, 0} },
    DIVE_OPEN = { Root = {4, 0, 0}, Neck = {22, 0, 0}, Right = {-5, 0, 60}, Left = {-5, 0, -60}, RLeg = {-6, 0, 0}, LLeg = {-6, 0, 0} },
    SWAN = { Root = {10, 0, 0}, Neck = {20, 0, 0}, Right = {-10, 0, 85}, Left = {-10, 0, -85}, RLeg = {-10, 0, 0}, LLeg = {-10, 0, 0} },
    TUCK_DIVE = { Root = {-12, 0, 0}, Neck = {30, 0, 0}, Right = {-35, 0, 25}, Left = {150, 0, -12}, RLeg = {18, 0, 0, 0, 0.2, 0}, LLeg = {18, 0, 0, 0, 0.2, 0} },
    WEB_FIRE_L = { Root = {-6, 8, 0}, Neck = {18, 10, 0}, Right = {-40, 0, 40}, Left = {165, 0, -15}, RLeg = {-12, 0, 0}, LLeg = {-12, 0, 0} },
    SWING_CATCH = { Root = {8, 0, 0}, Neck = {-6, 0, 0}, Right = {20, 0, 70}, Left = {175, 0, -8}, RLeg = {-22, 0, 0}, LLeg = {-22, 0, 0} },
    SWING_LOW = { Root = {-8, 0, 0}, Neck = {12, 0, 0}, Right = {35, 0, 60}, Left = {175, 0, -8}, RLeg = {72, 0, 0, 0, 0.6, 0}, LLeg = {72, 0, 0, 0, 0.6, 0} },
    SWING_REACH = { Root = {-4, 0, 0}, Neck = {20, 0, 0}, Right = {85, 0, 20}, Left = {175, 0, -8}, RLeg = {32, 0, 0}, LLeg = {32, 0, 0} },
    FLIP_TUCK = { Root = {-20, 0, 0, 0, 0.3, 0}, Neck = {-30, 0, 0}, Right = {80, 0, -20}, Left = {80, 0, 20}, RLeg = {100, 0, 0, 0, 0.9, 0}, LLeg = {100, 0, 0, 0, 0.9, 0} },
    LAND_REACH = { Root = {-22, 0, 0}, Neck = {25, 0, 0}, Right = {55, 0, 12}, Left = {-35, 0, -35}, RLeg = {20, 0, 0}, LLeg = {20, 0, 0} },
    THREE_POINT_LAND = { Root = {-40, 0, 0, 0, -1.55, 0}, Neck = {45, 0, 0}, Right = {54.25, 0, -27.75}, Left = {-45, 0, -35}, RLeg = {10, 0, 0, 0, 1.7, 0}, LLeg = {14, 0, 0, 0, 1.74, 0} },
    READY = { Root = {-6, -12, 0, 0, 0.08, -0.16}, Neck = {6, 12, 0}, Right = {24, -6, 8}, Left = {46, 16, 14}, RLeg = {-17, 0, 3}, LLeg = {20, 0, -1} },
    READY_LOW = { Root = {-14, -12, 0, 0, -1, -0.05}, Neck = {16, 12, 0}, Right = {40, -10, 12}, Left = {62, 16, -8}, RLeg = {-4, 0, 4, 0, 1.11, 0}, LLeg = {48, 0, -4, 0, 0.99, 0} },
    READY_LOW_TRACK = { Root = {-8, -12, 0, 0, -1, -0.05}, Neck = {38, 12, 0}, Right = {40, -10, 12}, Left = {62, 16, -8}, RLeg = {-4, 0, 4, 0, 1.11, 0}, LLeg = {48, 0, -4, 0, 0.99, 0} },
    WRIST_FLICK = { Root = {-6, -12, 0, 0, 0.08, -0.16}, Neck = {6, 12, 0}, Right = {40, -40, 22}, Left = {46, 16, 14}, RLeg = {-17, 0, 3}, LLeg = {20, 0, -1} },
    HEAD_TILT = { Root = {-6, -12, 0, 0, 0.08, -0.16}, Neck = {6, 12, 8}, Right = {24, -6, 8}, Left = {46, 16, 14}, RLeg = {-17, 0, 3}, LLeg = {20, 0, -1} },
    SENSE_READ = { Root = {-6, -12, 0, 0, 0.08, -0.16}, Neck = {2, -28, 0}, Right = {24, -6, 8}, Left = {46, 16, 14}, RLeg = {-17, 0, 3}, LLeg = {20, 0, -1} },
    SENSE_SLIP = { Root = {12, 0, 16}, Neck = {8, -15, 0}, Right = {-20, 0, 22}, Left = {38, 14, 18}, RLeg = {-14, 0, 14}, LLeg = {-3.5, 0, -14.5, 0, 0.28, 0} },
    GUARD_ORTHO = { Root = {-6, -12, 0, 0, 0.08, -0.16}, Neck = {0, 12, 0}, Right = {24, -6, 8}, Left = {46, 16, 14}, RLeg = {-17, 0, 3}, LLeg = {20, 0, -1} },
    GUARD_HIGH = { Root = {-8, -16, 0, 0, 0.1, -0.15}, Neck = {0, 15, 0}, Right = {58, -20, -24}, Left = {54, 20, 22}, RLeg = {-12, 0, 4}, LLeg = {22, 0, -3} },
    JAB_CONTACT = { Root = {-14, -34, 0, -0.32, 0.06, -0.05}, Neck = {-2, 30, 0}, Right = {60, -24, -30}, Left = {117.5, 30.9, 19.8}, RLeg = {8.6, 0, 7.1}, LLeg = {31.9, 0, -6.9} },
    CROSS_CONTACT = { Root = {-15, 32, 0, -0.05, -0.14, -0.49}, Neck = {-1, -28, 0}, Right = {132, -30.2, -16.7}, Left = {40, 20, 34}, RLeg = {-27.2, 0, -12.2}, LLeg = {30.6, 0, 20} },
    HEEL_COIL = { Root = {-6, -62, 0, 0, 0.09, -0.08}, Neck = {0, 52, 0}, Right = {30, -12, 30}, Left = {64, 24, 10}, RLeg = {3.6, 0, 7.3}, LLeg = {2.1, 0, -12.5} },
    HEEL_CHAMBER = { Root = {-4, -70, 0, -0.1, -0.1, -0.1}, Neck = {0, 60, 0}, Right = {22, -10, 40}, Left = {58, 22, 4}, RLeg = {38, 0, 4, 0, 0.35, 0}, LLeg = {6, 0, -8} },
    HEEL_CONTACT = { Root = {-164, -2, -176, -1.15, 0.21, -0.9}, Neck = {-4, 70, 6}, Right = {30, -8, 60}, Left = {60, 18, -30}, RLeg = {-110, 0, -40}, LLeg = {32.3, 0, -11.9} },
    WEB_SHOT_R = { Root = {-10, 6, 0, -0.01, 0.02, -0.19}, Neck = {2, -4, 0}, Right = {94, 0, -4}, Left = {40, 10, 20}, RLeg = {-17.4, 0, -2.3}, LLeg = {29.9, 0, 6.6} },
    WEB_YANK_R = { Root = {8, 14, 0, 0, -0.1, 0.2}, Neck = {-6, -10, 0}, Right = {-35, 0, 18}, Left = {40, 10, 20}, RLeg = {-26, 0, 3}, LLeg = {16, 0, -3} },
    UPPER_CROUCH = { Root = {-20, -14, 0, 0, -0.8, -0.05}, Neck = {22, 14, 0}, Right = {-20, 0, 18}, Left = {-20, 0, -18}, RLeg = {2, 0, 3, 0, 0.88, 0}, LLeg = {45, 0, -3, 0, 0.9, 0} },
    UPPER_CONTACT = { Root = {-8, 0, 0, -0.19, 0.04, -0.33}, Neck = {12, 0, 0}, Right = {100, -34.9, -38}, Left = {97.2, 34.5, 54.3}, RLeg = {-22.7, 0, 4.4}, LLeg = {21.6, 0, 8.9} },
    UPPER_FOLLOW = { Root = {9.9, 0, 0, -0.09, 0.04, 0.16}, Neck = {12, 0, 0}, Right = {157.8, 0, -8.2}, Left = {157.8, 0, 8.2}, RLeg = {-35.1, 0, 1.6}, LLeg = {9, 0, 5.9} },
    SPRING_RISE = { Root = {-5, 0, 0, 0, -0.2, 0}, Neck = {15, 0, 0}, Right = {-35, 0, 18}, Left = {-35, 0, -18}, RLeg = {-12, 0, 3, 0, 0.3, 0}, LLeg = {20, 0, -3, 0, 0.31, 0} },
    HIT_HAMMER = { Root = {-38, 30, -22, 0.1, -0.55, 0.2}, Neck = {-22, 20, 0}, Right = {5, -40, 60}, Left = {20, 20, -70}, RLeg = {-8, 0, 6}, LLeg = {-8, 0, -6} },
    KNOCKED_SIDE = { Root = {-10, 10, -45}, Neck = {-10, 0, -10}, Right = {40, 0, 95}, Left = {150, 0, -30}, RLeg = {-10, 0, 6}, LLeg = {-10, 0, -6} },
    EDGE_GRAB = { Root = {6, 0, -8}, Neck = {25, 0, 0}, Right = {60, 0, 40}, Left = {170, 0, -40}, RLeg = {-12, 0, 2}, LLeg = {-12, 0, -2} },
    HANG_ONE_HAND = { Root = {4, 0, -6}, Neck = {32, 0, 0}, Right = {20, 0, 30}, Left = {178, 0, -22}, RLeg = {-8, 0, 0}, LLeg = {-8, 0, 0} },
    HANG_REACH = { Root = {2, -6, -10}, Neck = {35, 10, 0}, Right = {165, 0, 12}, Left = {178, 0, -22}, RLeg = {-4, 0, 0}, LLeg = {-4, 0, 0} },
    HANG_AIM = { Root = {0, 0, 0}, Neck = {30, -20, 0}, Right = {-60, 0, 30}, Left = {178, 0, -22}, RLeg = {25, 0, 0}, LLeg = {15, 0, 0} },
    HANG_FLICK = { Root = {0, 0, 0}, Neck = {30, -20, 0}, Right = {-60, 0, 30}, Left = {210, 0, -20}, RLeg = {65, 0, 0, 0, 0.2, 0}, LLeg = {40, 0, 0, 0, 0.3, 0} },
    STEP_LIFT_L = { LLeg = {18, 0, 0, 0, 0.25, 0} },
    STEP_LIFT_R = { RLeg = {18, 0, 0, 0, 0.25, 0} },
    WALL_STEP_R = { Root = {0, 0, 0}, Neck = {10, 0, 0}, Right = {-60, 0, 30}, Left = {160, 0, -40}, RLeg = {105, 0, 0}, LLeg = {60, 0, 0, 0, 0.6, 0} },
    WALL_STEP_L = { Root = {0, 0, 0}, Neck = {10, 0, 0}, Right = {-60, 0, 30}, Left = {150, 0, -30}, RLeg = {60, 0, 0, 0, 0.6, 0}, LLeg = {105, 0, -10} },
    VAULT_ARCH = { Root = {0, 0, 0}, Neck = {35, 0, 0}, Right = {170, 0, 10}, Left = {40, 0, -60}, RLeg = {-10, 0, 0}, LLeg = {-10, 0, 0} },
    BACK_TUCK = { Root = {-20, 0, 0, 0, 0.3, 0}, Neck = {-25, 0, 0}, Right = {75, 0, -18}, Left = {75, 0, 18}, RLeg = {100, 0, 0, 0, 0.9, 0}, LLeg = {100, 0, 0, 0, 0.9, 0} },
    LAND_LOW = { Root = {-22, 0, 0, 0, -1.2, 0}, Neck = {24, 0, 0}, Right = {20, 0, 40}, Left = {20, 0, -40}, RLeg = {22.5, 0, 0, 0, 1.22, 0}, LLeg = {16.3, 0, 0, 0, 1.26, 0} },
    TWIN_FIRE = { Root = {-10, 0, 0, 0, -0.6, 0}, Neck = {8, 0, 0}, Right = {92, 0, -8}, Left = {92, 0, 8}, RLeg = {-14, 0, 4, 0, 0.68, 0}, LLeg = {24, 0, -4, 0, 0.72, 0} },
    TWIN_YANK = { Root = {18, 0, 0, 0, -0.6, 0.15}, Neck = {-8, 0, 0}, Right = {-40, 0, 14}, Left = {-40, 0, -14}, RLeg = {-24, 0, 4, 0, 0.69, 0}, LLeg = {18, 0, -4, 0, 0.54, 0} },
    RUN_STEP_R = { Root = {-24, 0, 0, 0, -0.3, 0}, Neck = {20, 0, 0}, Right = {-55, 0, 10}, Left = {60, 0, -10}, RLeg = {35, 0, 0, 0, 0.3, 0}, LLeg = {-30, 0, 0} },
    RUN_STEP_L = { Root = {-26, 0, 0, 0, -0.35, 0}, Neck = {22, 0, 0}, Right = {60, 0, 10}, Left = {-55, 0, -10}, RLeg = {-32, 0, 0}, LLeg = {38, 0, 0, 0, 0.34, 0} },
    TAKEOFF = { Root = {-5, 0, 0}, Neck = {25, 0, 0}, Right = {-60, 0, 20}, Left = {-60, 0, -20}, RLeg = {80, 0, 0, 0, 0.6, 0}, LLeg = {-10, 0, 0} },
    KICK_TUCK = { Root = {15, 0, 0, 0, 0.2, 0}, Neck = {20, 0, 0}, Right = {-50, 0, 25}, Left = {-50, 0, -25}, RLeg = {110, 0, 0, 0, 0.8, 0}, LLeg = {110, 0, 0, 0, 0.8, 0} },
    FLYING_KICK_EXT = { Root = {35, 0, 0}, Neck = {40, 0, 0}, Right = {-60, 0, 30}, Left = {-60, 0, -30}, RLeg = {55, 0, 0}, LLeg = {55, 0, 0} },
    KICK_ROTATE_OUT = { Root = {-10, 0, 0, 0, 0.2, 0}, Neck = {20, 0, 0}, Right = {40, 0, 40}, Left = {-30, 0, -40}, RLeg = {70, 0, 0, 0, 0.6, 0}, LLeg = {70, 0, 0, 0, 0.6, 0} },
    SURGE_BRACE = { Root = {-12, 0, 0, 0, -0.9, 0}, Neck = {12, 0, 0}, Right = {20, 0, 55}, Left = {20, 0, -55}, RLeg = {-6, 0, 8, 0, 1.07, 0}, LLeg = {40, 0, -8, 0, 1.01, 0} },
    LOOK_FORWARD = { Root = {-16, 0, 0, 0, -0.9, 0}, Neck = {18, 0, 0}, Right = {20, 0, 55}, Left = {20, 0, -55}, RLeg = {-6, 0, 8, 0, 1.07, 0}, LLeg = {40, 0, -8, 0, 1.01, 0} },
    ZIP_PULL = { Root = {-20, 0, 1}, Neck = {16, 0, 0}, Right = {140, 0, -4}, Left = {30, 0, -30}, RLeg = {100, 0, 4, 0, 0.9, 0}, LLeg = {-40, 0, -4} },
    PIN_SHOT_L = { Root = {-20, 0, 1}, Neck = {-10, 10, 0}, Right = {140, 0, -4}, Left = {-45, 0, -15}, RLeg = {100, 0, 4, 0, 0.9, 0}, LLeg = {100, 0, -4, 0, 0.9, 0} },
    NOSE_EDGE_LAND = { Root = {-26, 0, 0, 0, -1.3, 0}, Neck = {20, 0, 0}, Right = {80, 0, 20}, Left = {10, 0, -30}, RLeg = {21.2, 0, 0, 0, 1.38, 0}, LLeg = {21.2, 0, 0, 0, 1.38, 0} },
    NOSE_DROP = { Root = {12, 0, 0, 0, -0.3, 0}, Neck = {10, 0, 0}, Right = {-60, 0, 25}, Left = {-60, 0, -25}, RLeg = {35, 0, 6}, LLeg = {35, 0, -6} },
    TS_BRACE = { Root = {0, 0, 0}, Neck = {0, 0, 0}, Right = {-10, 0, 80}, Left = {-10, 0, -80}, RLeg = {28, 0, 10}, LLeg = {28, 0, -10} },
    TS_FIRE_R = { Root = {2, -8, 0}, Neck = {2, -18, 0}, Right = {-30, 0, 75}, Left = {-10, 0, -80}, RLeg = {28, 0, 10}, LLeg = {28, 0, -10} },
    TS_FIRE_L = { Root = {2, 8, 0}, Neck = {2, 18, 0}, Right = {-10, 0, 80}, Left = {-30, 0, -75}, RLeg = {28, 0, 10}, LLeg = {28, 0, -10} },
    TS_STRAIN = { Root = {15, 0, 0}, Neck = {-20, 0, 0}, Right = {-35, 0, 82}, Left = {-35, 0, -82}, RLeg = {32, 0, 12}, LLeg = {32, 0, -12} },
    TS_SNAP_L = { Root = {12, -6, 5}, Neck = {-12, 12, 0}, Right = {-35, 0, 82}, Left = {-55, 0, -100}, RLeg = {32, 0, 12}, LLeg = {30, 0, -14} },
    TS_SNAP_R = { Root = {12, 6, -5}, Neck = {-12, -12, 0}, Right = {-55, 0, 100}, Left = {-35, 0, -82}, RLeg = {30, 0, 14}, LLeg = {32, 0, -12} },
    TS_HOLD = { Root = {18, 0, 0}, Neck = {-24, 0, 0}, Right = {-40, 0, 84}, Left = {-40, 0, -84}, RLeg = {34, 0, 12}, LLeg = {34, 0, -12} },
    ARMS_DROP = { Root = {8, 0, 0}, Neck = {-10, 0, 0}, Right = {-5, 0, 25}, Left = {-5, 0, -25}, RLeg = {26, 0, 8}, LLeg = {26, 0, -8} },
    SLUMP = { Root = {-30, 0, 0, 0, -0.35, 0.05}, Neck = {-25, 0, 0}, Right = {45, 0, 10}, Left = {45, 0, -10}, RLeg = {20, 0, 6}, LLeg = {20, 0, -6} },
    LOOK_BACK = { Root = {-22, 22, 0, 0, -0.3, 0.05}, Neck = {15, 45, 0}, Right = {45, 0, 10}, Left = {45, 0, -10}, RLeg = {20, 0, 6}, LLeg = {20, 0, -6} },
    STRAIGHTEN = { Root = {-4, 10, 0}, Neck = {8, 20, 0}, Right = {10, 0, 12}, Left = {10, 0, -12}, RLeg = {14, 0, 6}, LLeg = {14, 0, -6} },
    HERO_EASE = { Root = {-2, 6, 3}, Neck = {6, -25, 0}, Right = {6, 0, 10}, Left = {-4, 0, -8}, RLeg = {8, 0, 6}, LLeg = {-2, 0, -2} },
    SALUTE_UP = { Root = {-2, 6, 3}, Neck = {6, 0, 0}, Right = {135, 0, -40}, Left = {-4, 0, -8}, RLeg = {8, 0, 6}, LLeg = {-2, 0, -2} },
    SALUTE_OUT = { Root = {-2, 6, 3}, Neck = {6, -5, 0}, Right = {120, 0, 25}, Left = {-4, 0, -8}, RLeg = {8, 0, 6}, LLeg = {-2, 0, -2} },
}
```

`actors.spider` (child `spider`). The positions are nominal; the solver-owned values are marked in comments on their own lines.

```lua
local SP = { 0, -5.5, -1.8 }
-- SP is the nominal stand point (train); Phase C writes consts.standPoint and replaces SP before load
local function sp(dx, dy, dz) return { SP[1] + dx, SP[2] + dy, SP[3] + dz } end
-- "ROOF_HW-0.30" / "CAR_HW" strings are C3's G1 placeholders (C7 draft mode); nominal ROOF_HW 3.5, CAR_HW 4.0
return {
  witness = {
    sole_R = { "Right Leg", { 0, -1, 0 } }, sole_L = { "Left Leg", { 0, -1, 0 } },
    toe_R = { "Right Leg", { 0, -1, -0.5 } }, toe_L = { "Left Leg", { 0, -1, -0.5 } },
    heel_R = { "Right Leg", { 0, -1, 0.5 } }, heel_L = { "Left Leg", { 0, -1, 0.5 } },
    palm_R = { "Right Arm", { 0, -1, 0 } }, palm_L = { "Left Arm", { 0, -1, 0 } },
    fist_R = { "Right Arm", { 0, -1, 0 } }, fist_L = { "Left Arm", { 0, -1, 0 } },
    chest = { "Torso", { 0, 0.5, -0.5 } }, back = { "Torso", { 0, 0.5, 0.5 } },
    head = { "Head", { 0, 0, 0 } }, chin = { "Head", { 0, -0.5, -0.4 } },
    guard_R = { "Right Arm", { 0, -0.6, -0.5 } }, guard_L = { "Left Arm", { 0, -0.6, -0.5 } },
    -- C3's witnesses on Spider-Man (part-local, s = 1); missPass is exact for SENSE_SLIP (offSpace train alternative {0.45, -0.05, -1.25})
    missPass = { "Head", { 0.04, -0.59, -1.19 } },
    shoulderTop_L = { "Torso", { -1.25, 1.0, 0.1 } }, shoulderTop_R = { "Torso", { 1.25, 1.0, 0.1 } },
  },
  root = {
    { kind = "keys", space = "city", t0 = 0.00, t1 = 2.70, keys = {
      { 0.00, { -24.94, 202.94, 372.18 }, -67.5, 0, 0 },
      { 2.65, { -24.94, 202.94, 372.18 }, -67.5, 0, 0, "hold" },
      { 2.70, { -24.66, 202.97, 372.26 }, -105.3, 0, 0, "in2" } } },
    -- solver: P baked offline (no runtime raycast), g_c and v0 per section 5.2; the values below are the nominal solution
    { kind = "ballistic", space = "city", t0 = 2.70, t1 = 3.30, p0 = { -24.66, 202.97, 372.26 }, v0 = { 11.0, 1.0, 3.0 },
      g = { 0, -84, 0 }, rot0 = { -105.3, 0, 0 }, spin = { axis = { 1, 0, 0 }, turns = -0.25, ease = "smooth3" }, orient = "spin" },
    { kind = "ballistic", space = "city", t0 = 3.30, t1 = 3.60, p0 = "auto", v0 = "auto", g = { 0, -84, 0 }, rot0 = "auto",
      spin = { axis = { 1, 0, 0 }, turns = 0, ease = "linear" }, orient = "spin" },
    { kind = "ballistic", space = "city", t0 = 3.60, t1 = 4.40, p0 = "auto", v0 = "auto", g = { 0, -84, 0 }, rot0 = "auto",
      spin = { axis = { 1, 0, 0 }, turns = -0.0556, ease = "smooth3" }, orient = "spin" },
    -- loading phase (section 5.2): the catch removes 73.3 studs/s of radial velocity (impulse), the swoop brakes 121.9 -> 49
    { kind = "keys", space = "city", t0 = 4.40, t1 = 4.90, impulse = true, keys = {
      { 4.40, "auto", -105.3, -110, 0 },
      { 4.4667, { -4.09, 77.10, 373.63 }, -58, -78, 4, "out" },
      { 4.5333, { -2.69, 72.18, 369.93 }, -18, -51.5, 0 },
      { 4.60, { -1.69, 68.41, 366.24 }, -11.8, -48.1, -5.0 },
      { 4.65, { -1.17, 66.28, 363.51 }, -7.3, -45.9, -8.4 },
      { 4.70, { -0.82, 64.67, 360.83 }, -2.7, -43.6, -11.6 },
      { 4.75, { -0.59, 63.54, 358.21 }, 1.7, -41.4, -14.6 },
      { 4.80, { -0.47, 62.81, 355.66 }, 5.9, -39.1, -17.3 },
      { 4.85, { -0.41, 62.43, 353.16 }, 9.5, -37.0, -19.4 },
      { 4.90, { -0.40, 62.33, 350.71 }, 0, -40, 0 } } },
    { kind = "ballistic", space = "city", t0 = 4.90, t1 = 5.10, p0 = "auto", v0 = { 0, 0, -49 }, g = { 0, -84, 0 }, rot0 = "auto",
      spin = { axis = { 1, 0, 0 }, turns = -0.8889, ease = "linear" }, orient = "spin" },
    { kind = "transfer", t = 5.10, from = "city", to = "train" },
    -- C-04 skid (C3: 1.2 by 5.25): 13 studs/s to rest, s(t) = 13t - 13.3t^2 - 133t^3
    { kind = "keys", space = "train", t0 = 5.10, t1 = 5.25, keys = {
      { 5.10, "auto", 0, 0, 0 }, { 5.15, { -0.40, 3.0, 36.40 }, 0, 0, 0, "linear" },
      { 5.20, { -0.40, 3.0, 35.97 }, 0, 0, 0, "linear" }, { 5.25, { -0.40, 3.0, 35.80 }, 0, 0, 0, "out" } } },
    -- B5-B7: C3's required roots at 9.10 (slip), 9.40, 9.70, 10.40 (M3, rootMotion keep), 11.25 and 12.95
    { kind = "keys", space = "train", t0 = 5.25, t1 = 12.95, keys = {
      { 5.25, { -0.40, 3.0, 35.80 }, 0, 0, 0 }, { 5.35, { -0.40, 3.0, 35.80 }, 0, 0, 0, "hold" },
      { 5.60, { -0.76, 3.0, 36.04 }, 0, 0, 0, "smooth" }, { 8.55, { -0.76, 3.0, 36.04 }, 0, 0, 0, "hold" },
      { 9.10, { -1.00, 3.0, 35.95 }, 0, 0, 0, "smooth" }, { 9.25, { -0.95, 3.0, 36.00 }, 0, 0, 0, "smooth" },
      { 9.40, { -0.76, 3.0, 36.05 }, 0, 0, 0, "out" }, { 9.60, { -0.72, 3.0, 36.12 }, 0, 0, 0 },
      { 9.70, { -0.70, 3.0, 36.18 }, 0, 0, 0, "out" }, { 9.95, { -0.62, 3.0, 35.95 }, 0, 0, 0 },
      { 10.25, { -0.50, 3.0, 35.57 }, 0, 0, 0, "smooth" }, { 10.85, { -0.50, 3.0, 35.57 }, 0, 0, 0, "hold" },
      { 11.00, { -0.15, 3.0, 34.90 }, 0, 0, 0 }, { 11.10, { 0.10, 3.0, 34.50 }, 0, 0, 0 },
      { 11.25, { 0.21, 3.0, 34.34 }, 0, 0, 0, "out" }, { 12.75, { 0.21, 3.0, 34.34 }, 0, 0, 0, "hold" },
      { 12.95, { 0.20, 3.0, 34.40 }, 0, 0, 0, "smooth" } } },
    -- C-14 knock: leaves at 16.3 studs/s east (C3 needs >= 16), crosses the roof edge at 13.15
    { kind = "ballistic", space = "train", t0 = 12.95, t1 = 13.30, impulse = true, p0 = "auto", v0 = { 16.3, 2.3, -0.1 }, g = { 0, -60, 0 },
      rot0 = { 0, 0, 0 }, spin = { axis = { -0.24, 0, 0.97 }, turns = 0.1144, ease = "smooth3" }, orient = "spin" },
    -- C-16: the root is solved from the left palm each frame; nominal (5.89, 0.12, 34.35) at the catch, (5.34, -1.15, 35.45) in the fire pose
    { kind = "hang", space = "train", t0 = 13.30, t1 = 883 / 60, impulse = true, hand = "Left", point = { "ROOF_HW-0.30", 0, 34.40 },
      keys = { { 13.30, "auto", 0, -10, 40 }, { 13.45, "auto", 0, -35, 12, "out" }, { 14.20, "auto", 0, -35, 12, "hold" },
               { 14.45, "auto", -15, -20, 12, "smooth" }, { 883 / 60, "auto", -15, -20, 12, "hold" } },
      sway = { amp = 14, hz = 0.85, decay = 0.17 } },
    -- the haul (web V taut 14.70): the turn to the wall (declared spin), C-20 steps, the rise backward (torso z >= 36.1 over the roof)
    { kind = "keys", space = "train", t0 = 883 / 60, t1 = 15.20, keys = {
      { 883 / 60, "auto", -15, -20, 12 }, { 14.80, { 5.70, -1.30, 35.38 }, 85, -15, 0, "linear" },
      { 14.90, { 5.80, 0.0, 34.95 }, 80, -15, 0 }, { 15.00, { 4.90, 2.20, 35.90 }, 35, 10, 0 },
      { 15.10, { 3.80, 4.10, 37.50 }, 10, 35, 0 }, { 15.20, { 2.90, 5.10, 38.20 }, 0, 60, 0, vel = { -8.75, 6.75, 9.50 } } } },
    { kind = "ballistic", space = "train", t0 = 15.20, t1 = 15.60, p0 = "auto", v0 = { -8.75, 6.75, 9.50 }, g = { 0, -60, 0 },
      rot0 = "auto", spin = { axis = { 1, 0, 0 }, turns = 0.8333, ease = "smooth3" }, orient = "spin" },
    -- C-21 landing; 12.9 studs/s of drift absorbed over the planted feet by 15.70; C-22, C-23; the take-off leaves with the kick's v0
    { kind = "keys", space = "train", t0 = 15.60, t1 = 16.60, keys = {
      { 15.60, "auto", 0, 0, 0, vel = { -8.75, -17.25, 9.50 } }, { 15.70, { -1.04, 3.0, 42.48 }, 0, 0, 0, "out" },
      { 16.05, { -1.04, 3.0, 42.48 }, 0, 0, 0, "hold" }, { 16.20, { -0.85, 3.0, 42.30 }, 0, 0, 0, "smooth" },
      { 16.30, { -0.50, 3.0, 41.27 }, 0, 0, 0 }, { 16.45, { -0.40, 3.0, 40.58 }, 0, 0, 0 },
      { 16.60, { -0.40, 2.99, 39.45 }, 0, -10, 0, vel = { 2.0, 12.8, -0.5 } } } },
    -- C-25: soles on C3's chest witnesses at 17.00 with the root at (0.40, 3.31, 39.25), pitch +15
    { kind = "ballistic", space = "train", t0 = 16.60, t1 = 17.00, p0 = "auto", v0 = { 2.0, 12.8, -0.5 }, g = { 0, -60, 0 },
      rot0 = { 0, -10, 0 }, spin = { axis = { 1, 0, 0 }, turns = 0.0694, ease = "in2" }, orient = "spin" },
    { kind = "keys", space = "train", t0 = 17.00, t1 = 17.30, keys = {
      { 17.00, "auto", 0, 15, 0 }, { 17.15, { 0.05, 3.55, 38.30 }, 0, -10, 0, "out" },
      { 17.30, { -0.36, 3.0, 37.37 }, 0, 0, 0, "out" } } },
    -- C-26 hold, then the run (section 4.10) to the C-28 toe-off at 19.95
    { kind = "keys", space = "train", t0 = 17.30, t1 = 1198 / 60, keys = {
      { 17.30, { -0.36, 3.0, 37.37 }, 0, 0, 0 }, { 19.00, { -0.36, 3.0, 37.37 }, 0, 0, 0, "hold" },
      { 1147 / 60, { -0.30, 3.0, 37.00 }, 0, 0, 0, "in2" }, { 1156 / 60, { -0.10, 3.0, 35.50 }, 0, 0, 0 },
      { 1165 / 60, { 0.15, 3.0, 32.80 }, 0, 0, 0 }, { 1174 / 60, { 0.40, 3.0, 29.30 }, 0, 0, 0 },
      { 1183 / 60, { 0.65, 3.0, 25.40 }, 0, 0, 0 }, { 19.80, { 0.72, 3.0, 23.30 }, 0, 0, 0 },
      { 1192 / 60, { 0.84, 3.05, 21.90 }, 0, 0, 0 }, { 19.95, { 0.90, 3.0, 20.20 }, 0, -10, 0 },
      { 1198 / 60, { 0.92, 3.02, 19.85 }, 0, -10, 0 } } },
    -- the zip (W-Z sticks 1198/60, impulse): about 59 studs/s, lowest part >= 1.82 over the lying target from 19.9833 (C3)
    { kind = "keys", space = "train", t0 = 1198 / 60, t1 = 20.30, impulse = true, keys = {
      { 1198 / 60, "auto", 0, -10, 0 }, { 1201 / 60, { 0.75, 3.45, 16.95 }, 0, -20, 0, "linear" },
      { 1207 / 60, { 0.40, 3.55, 11.15 }, 0, -20, 0, "linear" }, { 20.30, { 0.0, 3.0, 0.80 }, 0, 0, 0, "linear" } } },
    -- C-29 landing (impulse), hold to 20.35, the drop to the stand point, C-30 slide, C-31
    { kind = "keys", space = "train", t0 = 20.30, t1 = 28.50, impulse = true, keys = {
      { 20.30, { 0.0, 3.0, 0.80 }, 0, 0, 0 }, { 20.35, { 0.0, 3.0, 0.80 }, 0, 0, 0, "hold" },
      { 1228 / 60, sp(0, 3.60, 0.80), 0, 0, 0, "in2" }, { 20.60, sp(0, 2.82, 0.97), 0, 0, 0, "out" },
      { 22.30, sp(0, 2.82, 0.97), 0, 0, 0, "hold" }, { 23.05, sp(0, 2.74, 0.72), 0, 0, 0, "out2" },
      { 28.50, sp(0, 2.74, 0.72), 0, 0, 0, "hold" } } },
  },
  body = {
    { kind = "keys", t0 = 0.00, t1 = 2.75, blendIn = 0, blendOut = 0.05, mask = { "Root", "Right", "Left", "RLeg", "LLeg" }, interp = "squad", keys = {
      { 0.00, pose = "PERCH_CROUCH" }, { 1.85, pose = "PERCH_CROUCH", ease = "hold" }, { 115 / 60, pose = "PERCH_LOOK", ease = "out" },
      { 2.20, pose = "PERCH_LOOK", ease = "hold" }, { 2.50, pose = { Root = { -28, -37.8, 0, 0, -0.5, 0 } }, ease = "smooth" },
      { 2.65, pose = { Root = { -34, -37.8, 0, 0, -0.2, 0 } }, ease = "smooth" }, { 2.70, pose = "STEP_OFF", ease = "in2" } } },
    { kind = "keys", t0 = 0.00, t1 = 2.75, blendIn = 0, blendOut = 0.05, mask = "head", keys = {
      { 0.00, pose = "PERCH_CROUCH" }, { 1.80, pose = "PERCH_CROUCH", ease = "hold" }, { 1.85, pose = "PERCH_LOOK", ease = "out" },
      { 2.20, pose = "PERCH_LOOK", ease = "hold" }, { 2.50, pose = "LAUNCH_COIL", ease = "smooth" } } },
    { kind = "noise", t0 = 0.00, t1 = 2.20, blendIn = 0, blendOut = 0.2, joints = { "Root" }, amp = 0.8, hz = 0.4, seed = 11 },
    -- 2.70-2.80: the push-off split closes (declared for QA-ANI-15, split = true)
    { kind = "keys", t0 = 2.70, t1 = 5.40, blendIn = 0.05, blendOut = 0.2, mask = "full", interp = "squad", keys = {
      { 2.70, pose = "STEP_OFF", split = true }, { 2.85, pose = "DIVE_OPEN", ease = "out" }, { 3.30, pose = "SWAN", ease = "smooth" },
      { 3.60, pose = "SWAN", ease = "hold" }, { 4.10, pose = "TUCK_DIVE", ease = "smooth" }, { 4.25, pose = "WEB_FIRE_L", ease = "out" },
      { 4.40, pose = "SWING_CATCH", ease = "out" }, { 4.65, pose = "SWING_LOW", ease = "smooth" }, { 4.85, pose = "SWING_REACH", ease = "smooth" },
      { 4.95, pose = "FLIP_TUCK", ease = "out", hold = 3 }, { 5.0667, pose = "LAND_REACH", ease = "smooth" },
      { 5.20, pose = "THREE_POINT_LAND", ease = "out" }, { 5.35, pose = "THREE_POINT_LAND", ease = "hold" } } },
    { kind = "noise", t0 = 3.30, t1 = 3.60, blendIn = 0.05, blendOut = 0.05, joints = { "Right", "Left", "Neck" }, amp = 0.8, hz = 3, seed = 23 },
    { kind = "clip", src = "SpiderClips316/Spider316_Swing", t0 = 4.40, t1 = 4.85, from = 0.10, speed = 1, mirror = true,
      blendIn = 0.08, blendOut = 0.08, mask = { "Right", "Neck" }, weight = 0.6 },
    { kind = "keys", t0 = 5.30, t1 = 5.65, blendIn = 0, blendOut = 0.15, mask = "full", keys = {
      { 5.30, pose = "THREE_POINT_LAND" }, { 5.35, pose = "THREE_POINT_LAND", ease = "hold" }, { 5.60, pose = "READY", ease = "smooth" } } },
    { kind = "clip", src = "SpiderClips316/Spider316_Idle", t0 = 5.45, t1 = 9.30, from = 0, loop = true, blendIn = 0.15, blendOut = 0.05,
      mask = "full", speed = { { 7.95, 1 }, { 8.05, 0.1, "smooth" }, { 8.95, 0.1 }, { 9.05, 1, "smooth" } } },
    -- standoff additive: the brief's 6 deg wind lean and a 0.10 drop, gone by the slip
    { kind = "keys", t0 = 5.45, t1 = 9.10, blendIn = 0.15, blendOut = 0, mask = { "Root" }, mode = "additive", keys = {
      { 5.45, pose = { Root = { -6, 0, 0, 0, -0.10, 0 } } }, { 8.55, pose = { Root = { -6, 0, 0, 0, -0.10, 0 } }, ease = "hold" },
      { 9.05, pose = { Root = { 0, 0, 0 } }, ease = "smooth" } } },
    -- exchange additive: the drop that puts the clips' fists on C3's witness heights (re-aim <= 1 deg)
    { kind = "keys", t0 = 9.20, t1 = 11.60, blendIn = 0, blendOut = 0, mask = { "Root" }, mode = "additive", keys = {
      { 9.20, pose = { Root = { 0, 0, 0 } } }, { 9.35, pose = { Root = { 0, 0, 0, 0, -0.15, 0 } }, ease = "smooth" },
      { 10.75, pose = { Root = { 0, 0, 0, 0, -0.15, 0 } }, ease = "hold" }, { 11.10, pose = { Root = { 0, 0, 0, 0, -0.22, 0 } }, ease = "smooth" },
      { 11.30, pose = { Root = { 0, 0, 0, 0, -0.22, 0 } }, ease = "hold" }, { 11.55, pose = { Root = { 0, 0, 0 } }, ease = "smooth" } } },
    { kind = "keys", t0 = 6.20, t1 = 6.50, blendIn = 0.03, blendOut = 0.05, mask = { "Right" }, keys = {
      { 6.20, pose = "READY" }, { 6.30, pose = "WRIST_FLICK", ease = "out" }, { 6.40, pose = { Right = { 20, 10, 4 } }, ease = "smooth" },
      { 6.50, pose = "READY", ease = "smooth" } } },
    { kind = "keys", t0 = 6.95, t1 = 7.35, blendIn = 0.05, blendOut = 0.05, mask = "head", keys = {
      { 6.95, pose = "READY" }, { 7.00, pose = "HEAD_TILT", ease = "smooth" }, { 7.25, pose = "HEAD_TILT", ease = "hold" },
      { 7.35, pose = "READY", ease = "smooth" } } },
    -- the slip: complete by 9.05 (slow motion), head at C3's point at 9.10
    { kind = "keys", t0 = 8.15, t1 = 9.30, blendIn = 0.03, blendOut = 0.05, mask = "head", keys = {
      { 8.15, pose = "READY" }, { 8.55, pose = "SENSE_READ", ease = "smooth" }, { 9.10, pose = "SENSE_SLIP", ease = "smooth" },
      { 9.15, pose = "SENSE_SLIP", ease = "hold" } } },
    { kind = "keys", t0 = 8.55, t1 = 9.35, blendIn = 0.05, blendOut = 0.05, mask = { "Root", "Right", "Left", "RLeg", "LLeg" }, keys = {
      { 8.55, pose = "READY" }, { 9.10, pose = "SENSE_SLIP", ease = "smooth" }, { 9.15, pose = "SENSE_SLIP", ease = "hold" },
      { 9.30, pose = "GUARD_ORTHO", ease = "smooth" } } },
    { kind = "clip", src = "SpiderClips316/Spider316_M1", t0 = 9.30, t1 = 9.70, from = 0, speed = 1, blendIn = 0.05, blendOut = 0.05, mask = "full" },
    { kind = "clip", src = "SpiderClips316/Spider316_M2", t0 = 9.60, t1 = 10.05, from = 0.01, speed = 1, blendIn = 0.05, blendOut = 0.05, mask = "full" },
    { kind = "keys", t0 = 10.00, t1 = 10.30, blendIn = 0.03, blendOut = 0.05, mask = "full", interp = "squad", keys = {
      { 10.00, pose = "HEEL_COIL" }, { 10.1667, pose = "HEEL_CHAMBER", ease = "smooth" }, { 10.25, pose = "HEEL_CHAMBER", ease = "hold" } } },
    { kind = "clip", src = "SpiderClips316/Spider316_M3", t0 = 10.25, t1 = 643 / 60, from = 0.01, rootMotion = "keep", blendIn = 0.05,
      blendOut = 0.08, mask = "full", speed = { { 10.25, 1 }, { 10.45, 1 }, { 10.4667, 0.7 }, { 10.5833, 0.7 }, { 10.60, 1 } } },
    { kind = "clip", src = "SpiderClips316/Spider316_WebPull", t0 = 10.60, t1 = 11.00, from = 0, speed = 1, blendIn = 0.08, blendOut = 0.05, mask = "upper" },
    { kind = "keys", t0 = 10.80, t1 = 10.95, blendIn = 0.03, blendOut = 0.05, mask = { "Root", "Right" }, keys = {
      { 10.80, pose = "WEB_SHOT_R" }, { 10.85, pose = "WEB_YANK_R", ease = "out" }, { 10.95, pose = "WEB_YANK_R", ease = "hold" } } },
    { kind = "keys", t0 = 10.90, t1 = 11.20, blendIn = 0.05, blendOut = 0.05, mask = "full", keys = {
      { 10.90, pose = "WEB_YANK_R" }, { 11.0167, pose = "UPPER_CROUCH", ease = "smooth" }, { 11.15, pose = "UPPER_CROUCH", ease = "hold" } } },
    { kind = "clip", src = "SpiderClips316/Spider316_M4", t0 = 11.15, t1 = 11.55, from = 0.02, speed = 1, blendIn = 0.05, blendOut = 0.10, mask = "full" },
    -- 12.95: rising, not crouched (C3 §5.4)
    { kind = "keys", t0 = 11.45, t1 = 13.00, blendIn = 0.10, blendOut = 0.05, mask = "full", keys = {
      { 11.45, pose = "UPPER_FOLLOW" }, { 11.70, pose = "READY_LOW_TRACK", ease = "smooth" }, { 12.75, pose = "READY_LOW_TRACK", ease = "hold" },
      { 12.95, pose = "SPRING_RISE", ease = "smooth3" } } },
    -- step lifts, additive (identity = {}): left 5.4833-5.60, 10.00-10.1167, 10.85-11.00; right 5.35-5.4667, 10.92-11.05
    { kind = "keys", t0 = 5.45, t1 = 11.00, blendIn = 0, blendOut = 0, mask = { "LLeg" }, mode = "additive", keys = {
      { 5.4833, pose = {} }, { 5.5333, pose = "STEP_LIFT_L", ease = "out" }, { 5.60, pose = {}, ease = "in2" },
      { 10.00, pose = {}, ease = "hold" }, { 10.0667, pose = "STEP_LIFT_L", ease = "out" }, { 10.1167, pose = {}, ease = "in2" },
      { 10.85, pose = {}, ease = "hold" }, { 10.9167, pose = "STEP_LIFT_L", ease = "out" }, { 11.00, pose = {}, ease = "in2" } } },
    { kind = "keys", t0 = 5.35, t1 = 11.05, blendIn = 0, blendOut = 0, mask = { "RLeg" }, mode = "additive", keys = {
      { 5.35, pose = {} }, { 5.40, pose = "STEP_LIFT_R", ease = "out" }, { 5.4667, pose = {}, ease = "in2" },
      { 10.92, pose = {}, ease = "hold" }, { 10.9833, pose = "STEP_LIFT_R", ease = "out" }, { 11.05, pose = {}, ease = "in2" } } },
    { kind = "clip", src = "HitPack323/Heavy2", t0 = 12.95, t1 = 13.25, from = 0.017, speed = 1, mode = "additive", additiveRef = "first",
      blendIn = 0.0167, blendOut = 0.10, mask = "upper", weight = 0.8 },
    -- 12.95-13.0167 the stance legs close as he leaves the roof (split = true for QA-ANI-15)
    { kind = "keys", t0 = 12.95, t1 = 14.80, blendIn = 0.03, blendOut = 0.05, mask = "full", keys = {
      { 12.95, pose = "SPRING_RISE", split = true }, { 13.05, pose = "HIT_HAMMER", ease = "out" }, { 13.15, pose = "KNOCKED_SIDE", ease = "linear" },
      { 13.30, pose = "EDGE_GRAB", ease = "out" }, { 13.45, pose = "HANG_ONE_HAND", ease = "smooth" }, { 13.70, pose = "HANG_ONE_HAND", ease = "hold" },
      { 13.90, pose = "HANG_REACH", ease = "smooth" }, { 14.10, pose = "HANG_ONE_HAND", ease = "smooth" }, { 14.30, pose = "HANG_AIM", ease = "smooth" },
      { 883 / 60, pose = "HANG_AIM", ease = "hold" }, { 14.75, pose = "HANG_FLICK", ease = "linear" } } },
    { kind = "clip", src = "MovePack323/Climb", t0 = 14.75, t1 = 14.95, from = 0.30, speed = 1.6, mode = "additive", additiveRef = "first",
      blendIn = 0.03, blendOut = 0.05, mask = { "Left" }, weight = 0.5 },
    { kind = "keys", t0 = 14.75, t1 = 15.70, blendIn = 0.03, blendOut = 0.05, mask = "full", keys = {
      { 14.75, pose = "HANG_FLICK" }, { 14.80, pose = "WALL_STEP_R", ease = "linear" }, { 14.90, pose = "WALL_STEP_L", ease = "smooth3" },
      { 15.00, pose = "VAULT_ARCH", ease = "linear" }, { 15.10, pose = "VAULT_ARCH", ease = "hold" }, { 15.25, pose = "BACK_TUCK", ease = "out" },
      { 15.4833, pose = "BACK_TUCK", ease = "hold" }, { 15.60, pose = "LAND_LOW", ease = "out" } } },
    -- 16.60-16.6833 the take-off split closes into the tuck (split = true)
    { kind = "keys", t0 = 15.60, t1 = 17.35, blendIn = 0.05, blendOut = 0.05, mask = "full", interp = "squad", keys = {
      { 15.60, pose = "LAND_LOW" }, { 15.70, pose = "LAND_LOW", ease = "hold" }, { 15.90, pose = "READY_LOW", ease = "smooth" },
      { 16.05, pose = "TWIN_FIRE", ease = "out" }, { 16.20, pose = "TWIN_YANK", ease = "out" }, { 16.30, pose = "RUN_STEP_R", ease = "smooth3" },
      { 16.45, pose = "RUN_STEP_L", ease = "smooth" }, { 16.60, pose = "TAKEOFF", ease = "smooth", split = true }, { 16.75, pose = "KICK_TUCK", ease = "out" },
      { 16.8833, pose = "KICK_TUCK", ease = "hold" }, { 17.00, pose = "FLYING_KICK_EXT", ease = "in" },
      { 17.15, pose = "KICK_ROTATE_OUT", ease = "smooth" }, { 17.30, pose = "THREE_POINT_LAND", ease = "out" } } },
    { kind = "keys", t0 = 17.30, t1 = 19.05, blendIn = 0, blendOut = 0.10, mask = "full", keys = {
      { 17.30, pose = "THREE_POINT_LAND" }, { 17.55, pose = "THREE_POINT_LAND", ease = "hold" }, { 17.95, pose = "SURGE_BRACE", ease = "smooth" },
      { 18.10, pose = "LOOK_FORWARD", ease = "smooth" } } },
    { kind = "keys", t0 = 17.60, t1 = 17.95, blendIn = 0, blendOut = 0, mask = { "Root" }, mode = "additive", keys = {
      { 17.60, pose = { Root = { 0, 0, 0 } } }, { 17.6667, pose = { Root = { 6, 0, 0 } }, ease = "out" }, { 17.95, pose = { Root = { 0, 0, 0 } }, ease = "smooth" } } },
    { kind = "clip", src = "LocoPack322/Run", t0 = 19.00, t1 = 19.95, from = 0, loop = true, speed = 1.6, blendIn = 0.10, blendOut = 0.05,
      mask = { "Root", "Neck", "Right", "Left" } },
    { kind = "keys", t0 = 19.00, t1 = 19.95, blendIn = 0.10, blendOut = 0.05, mask = "lower", keys = {
      { 19.00, pose = "LOOK_FORWARD" }, { 1147 / 60, pose = "RUN_STEP_R", ease = "smooth" }, { 1156 / 60, pose = "RUN_STEP_L", ease = "smooth" },
      { 1165 / 60, pose = "RUN_STEP_R", ease = "smooth" }, { 1174 / 60, pose = "RUN_STEP_L", ease = "smooth" }, { 1183 / 60, pose = "RUN_STEP_R", ease = "smooth" },
      { 1192 / 60, pose = "RUN_STEP_L", ease = "smooth" } } },
    { kind = "clip", src = "SpiderClips316/Spider316_Zip", t0 = 1198 / 60, t1 = 20.30, from = 0.10, speed = 1, blendIn = 0.05, blendOut = 0.05,
      mask = { "Root", "Neck", "Right" } },
    -- 19.95-20.1667 the zip's hurdle split (the clip's own staggered legs; split = true): the trailing leg stays high over the target
    { kind = "keys", t0 = 1192 / 60, t1 = 20.65, blendIn = 0.05, blendOut = 0.05, mask = "full", keys = {
      { 1192 / 60, pose = "RUN_STEP_L" }, { 19.95, pose = { Root = { -20, 0, 0 }, Neck = { 25, 0, 0 }, Right = { -60, 0, 20 }, Left = { -60, 0, -20 },
        RLeg = { 80, 0, 0, 0, 0.6, 0 }, LLeg = { -10, 0, 0 } }, ease = "smooth", split = true }, { 1199 / 60, pose = "ZIP_PULL", ease = "linear" },
      { 1205 / 60, pose = "ZIP_PULL", ease = "hold" }, { 1210 / 60, pose = "PIN_SHOT_L", ease = "linear" }, { 20.30, pose = "NOSE_EDGE_LAND", ease = "out" },
      { 1228 / 60, pose = "NOSE_DROP", ease = "smooth" }, { 20.60, pose = "TS_BRACE", ease = "out" } } },
    { kind = "keys", t0 = 20.60, t1 = 28.50, blendIn = 0.05, blendOut = 0, mask = "full", interp = "squad", keys = {
      { 20.60, pose = "TS_BRACE" },
      { 20.6667, pose = "TS_BRACE", ease = "hold" }, { 20.70, pose = "TS_FIRE_R", ease = "out" }, { 20.85, pose = "TS_BRACE", ease = "out" },
      { 20.8667, pose = "TS_BRACE", ease = "hold" }, { 20.90, pose = "TS_FIRE_L", ease = "out" }, { 21.05, pose = "TS_BRACE", ease = "out" },
      { 21.0667, pose = "TS_BRACE", ease = "hold" }, { 21.10, pose = "TS_FIRE_R", ease = "out" }, { 21.25, pose = "TS_BRACE", ease = "out" },
      { 21.2667, pose = "TS_BRACE", ease = "hold" }, { 21.30, pose = "TS_FIRE_L", ease = "out" }, { 21.45, pose = "TS_BRACE", ease = "out" },
      { 21.4667, pose = "TS_BRACE", ease = "hold" }, { 21.50, pose = "TS_FIRE_R", ease = "out" }, { 21.65, pose = "TS_BRACE", ease = "out" },
      { 21.6667, pose = "TS_BRACE", ease = "hold" }, { 21.70, pose = "TS_FIRE_L", ease = "out" }, { 21.85, pose = "TS_BRACE", ease = "out" },
      { 21.8667, pose = "TS_BRACE", ease = "hold" }, { 21.90, pose = "TS_FIRE_R", ease = "out" }, { 22.05, pose = "TS_BRACE", ease = "out" },
      { 22.0667, pose = "TS_BRACE", ease = "hold" }, { 22.10, pose = "TS_FIRE_L", ease = "out" }, { 22.30, pose = "TS_STRAIN", ease = "smooth" },
      { 22.90, pose = "TS_STRAIN", ease = "hold" }, { 22.95, pose = "TS_SNAP_L", ease = "out" }, { 23.00, pose = "TS_FIRE_L", ease = "smooth" },
      { 23.15, pose = "TS_STRAIN", ease = "smooth" }, { 23.65, pose = "TS_STRAIN", ease = "hold" }, { 23.70, pose = "TS_SNAP_R", ease = "out" },
      { 23.75, pose = "TS_FIRE_R", ease = "smooth" }, { 23.90, pose = "TS_STRAIN", ease = "smooth" }, { 24.10, pose = "TS_HOLD", ease = "smooth" },
      { 25.30, pose = "TS_HOLD", ease = "hold" }, { 25.40, pose = "ARMS_DROP", ease = "out" }, { 25.65, pose = "SLUMP", ease = "smooth" },
      { 26.10, pose = "SLUMP", ease = "hold" }, { 26.30, pose = "LOOK_BACK", ease = "smooth" }, { 26.40, pose = "LOOK_BACK", ease = "hold" },
      { 26.55, pose = "STRAIGHTEN", ease = "smooth" }, { 26.80, pose = "HERO_EASE", ease = "smooth" }, { 27.40, pose = "SALUTE_UP", ease = "out" },
      { 27.60, pose = "SALUTE_OUT", ease = "smooth" }, { 27.95, pose = "HERO_EASE", ease = "smooth" } } },
    { kind = "noise", t0 = 22.25, t1 = 24.95, blendIn = 0.10, blendOut = 0.05, joints = { "Root", "Right", "Left" }, amp = 0.6, hz = 9, seed = 41 },
    { kind = "clip", src = "TacPack323/HurtIdle", t0 = 25.50, t1 = 26.30, from = 0, speed = 1, blendIn = 0.15, blendOut = 0.15, mask = "upper", weight = 0.7 },
    { kind = "noise", t0 = 25.65, t1 = 26.20, blendIn = 0.10, blendOut = 0.10, joints = { "Root" }, amp = 1.2, hz = 0.6, seed = 53 },
  },
  cons = {
    { kind = "hand", hand = "Right", at = { space = "city", pos = { -23.92, 200.0, 371.29 } }, t0 = 0.00, t1 = 2.25, weightKeys = { { 0, 1 }, { 2.20, 1 }, { 2.25, 0 } } },
    { kind = "plant", foot = "RLeg", witness = "sole", space = "city", at = "auto", t0 = 0.00, t1 = 2.65 },
    { kind = "plant", foot = "LLeg", witness = "sole", space = "city", at = "auto", t0 = 0.00, t1 = 2.65 },
    { kind = "plant", foot = "RLeg", witness = "toe_R", space = "city", at = "auto", t0 = 2.65, t1 = 2.70, blendOut = 0.0167 },
    { kind = "look", at = { space = "train", pos = { 0, 0, 34 } }, t0 = 1.85, t1 = 2.60, lead = 4, maxYaw = 60, maxPitch = 45, rootShare = 0 },
    -- W-A at C4's x 25.0 (brief §4.6 step 4 sets the final anchor)
    { kind = "hand", hand = "Left", at = { space = "city", pos = { 25.0, 140, 290 } }, t0 = 4.2167, t1 = 4.9333, weightKeys = { { 4.2167, 0 }, { 4.25, 1 }, { 4.90, 1 }, { 4.9333, 0 } } },
    -- C-04: no constraint during the declared skid (5.10-5.25, slides row); then hold at the skid-end points
    { kind = "hand", hand = "Right", at = { space = "train", pos = { 0.34, 0.32, 35.09 } }, t0 = 5.25, t1 = 5.50, weightKeys = { { 5.25, 1 }, { 5.40, 1 }, { 5.50, 0 } } },
    { kind = "plant", foot = "LLeg", witness = "sole", space = "train", at = { -0.90, 0.22, 36.20 }, t0 = 5.25, t1 = 5.4833 },
    { kind = "plant", foot = "RLeg", witness = "sole", space = "train", at = { 0.10, 0.25, 36.35 }, t0 = 5.25, t1 = 5.35 },
    -- the stance (= the M1 stance at the jab root): L_J and R_J
    { kind = "plant", foot = "RLeg", witness = "sole", space = "train", at = { -0.29, 0.15, 36.89 }, t0 = 5.4667, t1 = 8.6167 },
    { kind = "plant", foot = "LLeg", witness = "sole", space = "train", at = { -1.14, 0.15, 35.41 }, t0 = 5.60, t1 = 10.00 },
    { kind = "look", at = { actor = "target", witness = "head" }, t0 = 5.40, t1 = 8.15, lead = 4, maxYaw = 50, maxPitch = 25, rootShare = 0.15 },
    { kind = "look", at = { actor = "target", witness = "fist_R" }, t0 = 8.15, t1 = 9.05, lead = 2, maxYaw = 60, maxPitch = 30, rootShare = 0 },
    { kind = "plant", foot = "RLeg", witness = "sole", space = "train", at = { -0.29, 0.15, 36.89 }, t0 = 9.2833, t1 = 10.1333 },
    { kind = "plant", foot = "LLeg", witness = "sole", space = "train", at = { -0.88, 0.15, 34.93 }, t0 = 10.1167, t1 = 10.85 },
    { kind = "plant", foot = "RLeg", witness = "sole", space = "train", at = { -0.03, 0.15, 36.41 }, t0 = 10.65, t1 = 10.92 },
    { kind = "plant", foot = "LLeg", witness = "sole", space = "train", at = { -0.17, 0.15, 33.70 }, t0 = 11.00, t1 = 12.95 },
    { kind = "plant", foot = "RLeg", witness = "sole", space = "train", at = { 0.68, 0.15, 35.18 }, t0 = 11.05, t1 = 12.95 },
    -- Spider-Man strike constraints owned by C3 (pasted from C3 §8), C2 keeps the clip layers
    { kind = "strike", limb = "Left", witness = "fist_L", at = { actor = "target", witness = "forearm_R" }, t = 9.40, window = 0.08, hold = 0, t0 = 9.30, t1 = 9.50 },
    { kind = "strike", limb = "Right", witness = "fist_R", at = { actor = "target", witness = "guardCentre" }, t = 9.70, window = 0.08, hold = 0, t0 = 9.60, t1 = 9.80 },
    { kind = "strike", limb = "RLeg", witness = "sole_R", at = { actor = "target", witness = "forearmMid_R" }, t = 10.40, window = 0.10, hold = 2, t0 = 10.25, t1 = 10.55 },
    { kind = "strike", limb = "Right", witness = "fist_R", at = { actor = "target", witness = "chinLine_L" }, t = 11.25, window = 0.10, hold = 2, t0 = 11.10, t1 = 11.35 },
    { kind = "strike", limb = "Left", witness = "fist_L", at = { actor = "target", witness = "chinLine_R" }, t = 11.25, window = 0.10, hold = 2, t0 = 11.10, t1 = 11.35 },
    { kind = "strike", limb = "RLeg", witness = "sole_R", at = { actor = "target", witness = "chest_R" }, t = 17.00, window = 0.12, hold = 3, t0 = 16.85, t1 = 17.10 },
    { kind = "strike", limb = "LLeg", witness = "sole_L", at = { actor = "target", witness = "chest_L" }, t = 17.00, window = 0.12, hold = 3, t0 = 16.85, t1 = 17.10 },
    { kind = "hand", hand = "Right", at = { actor = "target", witness = "chest" }, t0 = 10.6833, t1 = 10.85, weightKeys = { { 10.6833, 0 }, { 10.70, 1 }, { 10.8333, 1 }, { 10.85, 0 } } },
    { kind = "look", at = { actor = "target", witness = "chest" }, t0 = 11.55, t1 = 12.95, lead = 3, maxYaw = 40, maxPitch = 50, rootShare = 0.1 },
    -- C-16 is held by the hang segment itself; this row keeps the arm aimed while the root is solved
    { kind = "hand", hand = "Left", at = { space = "train", pos = { "ROOF_HW-0.30", 0, 34.40 } }, t0 = 13.25, t1 = 883 / 60, weightKeys = { { 13.25, 0 }, { 13.30, 1 }, { 14.70, 1 }, { 883 / 60, 0 } } },
    { kind = "look", at = { actor = "target", witness = "head" }, t0 = 13.60, t1 = 14.50, lead = 3, maxYaw = 40, maxPitch = 50, rootShare = 0 },
    -- W-V at C4's (-17.9, 86, 59.1); the line stretches 48.4 -> 55.7 while taut (section 7)
    { kind = "hand", hand = "Right", at = { space = "city", pos = { -17.9, 86, 59.1 } }, t0 = 14.50, t1 = 15.25, weightKeys = { { 14.50, 0 }, { 14.55, 1 }, { 15.1833, 1 }, { 15.25, 0 } } },
    -- C-20a/b: C3's side-wall points, two frames each (C3 names a strike; a 2-frame plant is the same constraint in C7's schema)
    { kind = "plant", foot = "RLeg", witness = "sole", space = "train", at = { "CAR_HW", -2.30, 34.85 }, t0 = 14.7833, t1 = 14.8167, blendIn = 0.0167, blendOut = 0.0167 },
    { kind = "plant", foot = "LLeg", witness = "sole", space = "train", at = { "CAR_HW", -1.20, 35.20 }, t0 = 14.8833, t1 = 14.9167, blendIn = 0.0167, blendOut = 0.0167 },
    -- C-21..C-23
    { kind = "plant", foot = "LLeg", witness = "sole", space = "train", at = { -1.10, 0.05, 42.10 }, t0 = 15.60, t1 = 16.3167 },
    { kind = "plant", foot = "RLeg", witness = "sole", space = "train", at = { -0.10, 0.0, 41.90 }, t0 = 15.60, t1 = 16.2167 },
    { kind = "hand", hand = "Right", at = { actor = "target", witness = "chest_R" }, t0 = 16.0167, t1 = 16.20, weightKeys = { { 16.0167, 0 }, { 16.05, 1 }, { 16.1833, 1 }, { 16.20, 0 } } },
    { kind = "hand", hand = "Left", at = { actor = "target", witness = "chest_L" }, t0 = 16.0167, t1 = 16.20, weightKeys = { { 16.0167, 0 }, { 16.05, 1 }, { 16.1833, 1 }, { 16.20, 0 } } },
    { kind = "plant", foot = "RLeg", witness = "sole", space = "train", at = { 0.00, 0.10, 41.30 }, t0 = 16.30, t1 = 16.45 },
    { kind = "plant", foot = "LLeg", witness = "sole", space = "train", at = { -0.90, 0.10, 40.60 }, t0 = 16.45, t1 = 16.5667 },
    { kind = "plant", foot = "LLeg", witness = "toe_L", space = "train", at = { -0.90, 0, 40.10 }, t0 = 16.5667, t1 = 16.60, blendOut = 0.0167 },
    -- C-26 (pose-derived, within 0.1 of C3's points)
    { kind = "hand", hand = "Right", at = { space = "train", pos = { 0.38, 0.32, 36.66 } }, t0 = 17.30, t1 = 17.60, weightKeys = { { 17.30, 1 }, { 17.55, 1 }, { 17.60, 0 } } },
    { kind = "plant", foot = "LLeg", witness = "sole", space = "train", at = { -0.86, 0.22, 37.77 }, t0 = 17.30, t1 = 19.10 },
    { kind = "plant", foot = "RLeg", witness = "sole", space = "train", at = { 0.14, 0.25, 37.92 }, t0 = 17.30, t1 = 19.00 },
    { kind = "look", at = { space = "train", pos = { 0, 2, 0 } }, t0 = 17.95, t1 = 19.00, lead = 4, maxYaw = 30, maxPitch = 30, rootShare = 0.15 },
    -- the run (stances 3-5 frames); C-28 is the left toe at 19.95
    { kind = "plant", foot = "RLeg", witness = "sole", space = "train", at = { 0.15, 0.10, 36.60 }, t0 = 1147 / 60, t1 = 1150 / 60 },
    { kind = "plant", foot = "LLeg", witness = "sole", space = "train", at = { -0.50, 0.10, 35.00 }, t0 = 1156 / 60, t1 = 1159 / 60 },
    { kind = "plant", foot = "RLeg", witness = "sole", space = "train", at = { 0.70, 0.10, 32.20 }, t0 = 1165 / 60, t1 = 1168 / 60 },
    { kind = "plant", foot = "LLeg", witness = "sole", space = "train", at = { 0.00, 0.10, 28.70 }, t0 = 1174 / 60, t1 = 1177 / 60 },
    { kind = "plant", foot = "RLeg", witness = "sole", space = "train", at = { 1.15, 0.10, 24.70 }, t0 = 1183 / 60, t1 = 19.80 },
    { kind = "plant", foot = "LLeg", witness = "sole", space = "train", at = { 0.40, 0.10, 21.30 }, t0 = 1192 / 60, t1 = 1195 / 60 },
    { kind = "plant", foot = "LLeg", witness = "toe_L", space = "train", at = { 0.40, 0, 20.80 }, t0 = 1195 / 60, t1 = 19.95, blendOut = 0.0167 },
    { kind = "hand", hand = "Right", at = { space = "train", pos = { 0, 0, 0.84 } }, t0 = 19.95, t1 = 20.30, weightKeys = { { 19.95, 0 }, { 1198 / 60, 1 }, { 20.2833, 1 }, { 20.30, 0 } } },
    { kind = "hand", hand = "Left", at = { actor = "target", witness = "chest" }, t0 = 20.10, t1 = 20.20, weightKeys = { { 20.10, 0 }, { 1207 / 60, 1 }, { 20.1667, 1 }, { 20.20, 0 } } },
    -- C-29
    { kind = "plant", foot = "RLeg", witness = "sole", space = "train", at = { 0.5, 0.05, 0.80 }, t0 = 20.30, t1 = 20.35 },
    { kind = "plant", foot = "LLeg", witness = "sole", space = "train", at = { -0.5, 0.05, 0.80 }, t0 = 20.30, t1 = 20.35 },
    { kind = "plant", foot = "RLeg", witness = "sole", space = "train", at = sp(0.85, 0, 0), t0 = 20.60, t1 = 28.50 },
    { kind = "plant", foot = "LLeg", witness = "sole", space = "train", at = sp(-0.85, 0, 0), t0 = 20.60, t1 = 28.50 },
    { kind = "look", at = { space = "train", pos = { 0, 1.5, 16 } }, t0 = 26.10, t1 = 26.50, lead = 3, maxYaw = 70, maxPitch = 40, rootShare = 0.3 },
  },
}
```

Notes on this data:
- **Not shown inline.** The ten stitch `hand` rows are generated from C4's `webs` table by one loop in the child module: hand = the strand's wrist, at = its anchor, t0 = fire − 1/60, t1 = fire + 5/60, weight 0→1→0. They are not repeated here.
- **Spec-level rows** (C7 §2.4):
  - `snaps = { {"spider", "Right", 11.1833, 11.2333} }`;
  - `slides`: C-04 1.2 dir (0, 0, −1), 5.10–5.30; C-30 0.4, 22.30–23.05;
  - spins: the ballistic `spin` rows at 4.90–5.10, 14.95–15.60 and the M3 window 10.25–10.7167 (clip, torso yaw 314°), declared for QA-ANI-03.
- **Two schema details to confirm (⟂C7).**
  - The C-30 sliding plant uses the declared `slides` row while the root keys carry the body, so a plant with a moving `at` is not needed.
  - The `sp()` helper expects C7's loader to substitute `consts.standPoint` (a plain table works if the loader accepts a function-built literal; otherwise Phase C writes the numbers).

## Open questions for the lead

1. **Swing model.** Accept the authored swoop with a true catch (§5) instead of a simulated pendulum? *Default:* yes; the alternative has no landing solution.
2. **g_c.** The leap needs about 84 (the brief allows up to 120); other airborne arcs use 60. *Default:* per-segment g as in the data (C7's `ballistic.g`); one global g would force the vault and kick arcs to be re-solved.
3. **Target spacing at the jab and cross (⟂C3).** Rigid reach needs about 2.85 root-to-root at a guard contact. *Default:* the target recovers to z ≈ 32.0, and the root keys above follow C3's final witnesses by the §4.4 rule.
4. **Jab hand.** `Spider316_M1` is a left jab and M2 a right cross. *Default:* keep the clips and swap C-10/C-11 hands in C3's ledger; mirroring would flip the stance to southpaw for two strikes only.
5. **Web A anchor and the hand.** The solved anchor (23.9, 140, 290) replaces the brief's guess (23.9, 185, 312), whose low point is 40 studs above the roof. The left wrist works with the solved route, since the anchor is on his left at the fire. *Default:* adopt; C4 updates W-A.
6. **Web V.** The brief's anchor lengthens the line while attached. *Default:* an elastic-reading W-V (C4 eases tension after 14.95); the alternative is a solver search for a non-growing V.
7. **Run clip.** *Default:* `LocoPack322/Run` at 1.6× instead of Run2, whose own swing is 37.8°/frame.
8. **QA-ANI-09 measurement (⟂C8).** The heel spin lives in the Root joint (clip M3), not the HRP. *Default:* C8 measures the Torso part's world yaw.
9. **Hang facing.** *Default:* facing south along the car side, left side to the car (the brief's "body along the car side"), so his right hand is behind and free to fire W-V north of the target.
10. **The brief's anchor angles** (Root X −18 perch, −30 landing, hip +80 kick) are replaced by solved values: −45, −40 and 55 with root pitch +15. *Default:* chapter 2 owns the numbers (§7.4 "style anchors").

## Ledger adoptions

To be added in the reconciliation pass (02 §6). It will list every ledger entry whose "how it applies" line names C2, marked "adopted" (and where) or "rejected" (and why).

## Reference receipts

| Id | Source | Time / file | Review mode | Taken | Not taken | Limitation |
|---|---|---|---|---|---|---|
| R1 | Marvel Rivals *Friendly Neighborhood* trailer, traced sheet | `04 Characters and Pop Culture/SMASH Roster/Media/Spider 319/ref - Marvel Rivals trailer 18.3-20.8 s swing (traced).jpg` | sampled frames (0.1 s) | 18.3–18.8 body hanging below a near-vertical line, legs together trailing; 19.0 tuck at the bottom; 19.2 the reach to the next line; 20.0–20.6 spread arms into a strike | its route, camera, flare colours | stylised game; no physics; trailer cuts |
| R2 | same trailer | `…14.8-16.9 s combat (traced).jpg` | sampled frames | 15.5–15.7 high kick with the torso leaning far back as a counterweight; punches turning the whole torso | the hit sparks and graphic overlay at 16.8–16.9 (comic-style, banned) | feet often cropped |
| R3 | same trailer | `…25.8-27.3 s kick (traced).jpg` | sampled frames | 26.4–26.7 airborne kick silhouette, torso back, kicking leg forward, the other tucked: the C-25 read (we use two feet) | the opponent and the camera whip | one-leg kick |
| R4 | same trailer | `…34.2-36.6 s hang (traced).jpg` | sampled frames | inverted hang from a vertical line with legs together, then a held pose | the card text and graphic layout (a character insert, not motion) | not an edge hang |
| R5 | Marvel's Spider-Man 2 gameplay reveal | `01 Cutscenes/Cinematic Atlas/Showcase staging studies/Frames/ZRhJT2nmvA4/00120.000s.jpg` | single frame | a launch from a rooftop edge, one arm thrown high, from behind: the LAUNCH_COIL → STEP_OFF arm action | the suit (Miles) | not a crouch; the brief's "perch" label for 120 s is a launch |
| R6 | same | `…/00084.000s.jpg` | single frame | low grounded weight forward over a defeated enemy, clear space to the next one | — | symbiote Peter; gameplay camera |
| R7 | same | `…/00434.000s.jpg`, `…/00438.000s.jpg` | single frames | a long, thin, straight web line; a tight airborne tuck with arms flung out (SWING_LOW, FLIP_TUCK) | the green effects (a different power set) | stills only |
| R8 | same | `…/00566.000s.jpg` | single frame | a body thrown low along a surface, one leg raised: the HIT_HAMMER / KNOCKED_SIDE read | the pier set | Miles |
| R9 | owner reference | `91 Shared References/Reference Collections/owner-screenshots/r6-crouch-tucked-leg-20261017.png` | image | one leg near-vertical, one pitched forward, both tops inside the torso | — | front view only |
| R10 | Game clips | `SpiderClips316`, `HitPack323`, `MovePack323`, `TacPack323`, `LocoPack322` (recovery save) | decoded rows, measured | every clip value in §2 and the clip-derived poses | — | not rendered |
| R11 | M1 *Spider-Man 2* (2004), elevated-train fight | — | memory | being thrown off the side of the car and dragged along it; fighting on the roof at speed | any shot or line | no footage in the vault |
| R12 | M2 same film, the train stop | — | memory | braced at the front, arms spread back, strain, strands parting, the exhausted slump | any shot or line | memory |
| R13 | M3 *Into the Spider-Verse* (2018), leap of faith | — | memory | a held swan pose in a long fall, the catch by the first web | stepped animation, comic overlays | memory |
| R14 | M4 *The Amazing Spider-Man 2* (2014), spider-sense slow motion | — | memory | the head reading the danger first, a calm slip | — | memory |
| R15 | M7 *Spider-Man* (2002), rooftop perches | — | memory | the gargoyle crouch high over the city | — | memory |

Vault notes applied, with where:
- §1, §3: [01 Classic R6 is a rigid silhouette system](../../../../02%20R6%20Animation/R6%20Production/Mechanics/01%20Classic%20R6%20is%20a%20rigid%20silhouette%20system.md), poses as rigid shapes.
- §4.4 contact ledger and surface witnesses:
  - [02 Plan support before moving the root](../../../../02%20R6%20Animation/R6%20Production/Mechanics/02%20Plan%20support%20before%20moving%20the%20root.md);
  - [A contact ledger for changing support](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/A%20contact%20ledger%20for%20changing%20support.md);
  - [Contact witnesses belong on surfaces rather than object centers](../../../../02%20R6%20Animation/Cinematic%20Atlas/Support%20and%20contact%20lab/Contact%20witnesses%20belong%20on%20surfaces%20rather%20than%20object%20centers.md).
- §2 one owner per joint: [03 Diagnose twitching by separating animation owners](../../../../02%20R6%20Animation/R6%20Production/Mechanics/03%20Diagnose%20twitching%20by%20separating%20animation%20owners.md).
- §2 quaternion clips, no Euler re-composition, the teardown's 179° flip designed out:
  - [04 Preserve rotation and contact across Blender export](../../../../02%20R6%20Animation/R6%20Production/Mechanics/04%20Preserve%20rotation%20and%20contact%20across%20Blender%20export.md);
  - [More animation keys can amplify a rotation discontinuity](../../../../02%20R6%20Animation/Cinematic%20Atlas/Dense%20motion%20bake%20lab/More%20animation%20keys%20can%20amplify%20a%20rotation%20discontinuity.md).
- §4.4 purposeful steps, a stance carried into the next strike, the skip: [05 Fighting steps pivots and stops need contact intent](../../../../02%20R6%20Animation/R6%20Production/Mechanics/05%20Fighting%20steps%20pivots%20and%20stops%20need%20contact%20intent.md).
- §1.5, §2 time-based clips and speed keys: [06 Use time-based rhythm without smoothing away impact](../../../../02%20R6%20Animation/R6%20Production/Mechanics/06%20Use%20time-based%20rhythm%20without%20smoothing%20away%20impact.md).
- §4.4 the reach check: [Fixed-length reach makes impossible targets visible](../../../../02%20R6%20Animation/Cinematic%20Atlas/Support%20and%20contact%20lab/Fixed-length%20reach%20makes%20impossible%20targets%20visible.md).
- §4.6 dominant beat and recovery: [R6 combo contact and recovery staging](../../../../03%20VFX/R6%20Production/Direction%20and%20VFX/R6%20combo%20contact%20and%20recovery%20staging.md).
- §6 held, purposeful states: [Anime rhythm on a rigid R6 body](../../../../03%20VFX/R6%20Production/Direction%20and%20VFX/Anime%20rhythm%20on%20a%20rigid%20R6%20body.md).
- §2 the noise cap: [Preserving snap when smoothing noisy motion](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Preserving%20snap%20when%20smoothing%20noisy%20motion.md).
- §2 clip cross-fades between equal poses: [Blend windows that preserve contact poses](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Blend%20windows%20that%20preserve%20contact%20poses.md).
- §4.6, §5.3 one-direction spins and the catch reversal: [Rotation continuity through turns and spins](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Rotation%20continuity%20through%20turns%20and%20spins.md).
- §2 the M3 0.70× recovery, keeping the contact time: [Retiming an action without moving its meaning](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Retiming%20an%20action%20without%20moving%20its%20meaning.md).
- §4.7 sway settling in 0.5 s: [Secondary motion with an explicit settling deadline](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Secondary%20motion%20with%20an%20explicit%20settling%20deadline.md).
- §4.4 C3 hand-off: [Two-actor contact as a shared spatial solve](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Two-actor%20contact%20as%20a%20shared%20spatial%20solve.md), [Scale variants without stretching contact logic](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Scale%20variants%20without%20stretching%20contact%20logic.md).
- §1.3, §3 the tucked-leg cheat (`MovePack323/Crouch` does the same): [Movement pack 322](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Movement%20pack%20322.md), [Game/Animations 323](../../../../02%20R6%20Animation/SMASH%20Production/Animations%20323.md).
- §8 the brace as an opposing force, from the push/pull lesson: [12 Real reference to R6 force and recovery](../../../../02%20R6%20Animation/Directed%20Production/Eclipse%20and%20Animation/12%20Real%20reference%20to%20R6%20force%20and%20recovery.md).
- §5, §7 web anchors as spatial contracts, the head leading the route: [05 Spider-Man - web anchors and action handoffs](../../../Directed%20Production/Character%20Direction/05%20Spider-Man%20-%20web%20anchors%20and%20action%20handoffs.md), [Spider-Man - elastic routes and readable acrobatics](../../../Motion%20Atlas/Character%20Combat%20Profiles/Spider-Man%20-%20elastic%20routes%20and%20readable%20acrobatics.md).
- §4.9 counter-rotation and a supported return: [03 Critique rigid-leg kicks through support and return](../../../../02%20R6%20Animation/Development%20Encyclopedia/Combat%20Animation%20Studies/Animation%20Direction/03%20Critique%20rigid-leg%20kicks%20through%20support%20and%20return.md), [Production Lab 02](../../../../02%20R6%20Animation/Development%20Encyclopedia/Combat%20Animation%20Studies/Production%20Lab/02%20Design%20rigid-leg%20R6%20kicks%20without%20imaginary%20knees.md).

## Conflicts with the master brief

| # | Brief | Finding | C2 default |
|---|---|---|---|
| 1 | §4.6, §6 S04, §7.1, §9.3: the swing is a pendulum simulated with g_c from a dive at 60 | Energy and geometry make a train-speed, straight-skid landing impossible (§5.1) | true parabola + declared catch + authored non-lengthening swoop; g_c 84 |
| 2 | §7.2 "the body's long axis stays within 20° of the line" (4.40–4.90) | the catch rotation needs 4.40–4.5333; the flip squaring departs in 4.85–4.90 | within 20° on 4.5333–4.85 |
| 3 | S04 skid 5.10–5.25 vs C-04 5.10–5.30 vs "≤ 8 studs/s relative" | 1.2 studs in 0.15 s needs 16 studs/s | 1.2 over 5.10–5.30 at 13 studs/s |
| 4 | §7.2 the vault is a pendulum around V; the brief's V | a city anchor on a 36 studs/s train lengthens the line or yanks him 20+ back | authored arc; W-V reads elastic (C4) |
| 5 | §7.3 C-10 right fist, C-11 left fist | `Spider316_M1` is a left jab, M2 a right cross (measured) | keep the clips; C3 swaps the hands |
| 6 | S12b "Run2 legs" | Run2 steps 37.8°/frame at 1.0× (QA-ANI-01 fail) | BZ1 Run at 1.6× + keyed legs with plants |
| 7 | QA-ANI-09 as C8 measures it (HRP yaw) | clip spins live in the Root joint | measure the Torso world yaw (⟂C8) |
| 8 | §7.5 blocking 9.25–9.70 (4.0–4.8 apart) | rigid jab reach needs ≈ 2.85 at a guard contact | target recovers to z ≈ 32.0 (⟂C3) |
| 9 | §7.4 anchor values (perch Root X −18, landing −30, kick hips +80) | the palm cannot reach the stone at −18/−1.4; a +80 hip points the soles 25° above the chest | −45/−1.5, −40/−1.6, hips 55 with root pitch +15 |
| 10 | S02 perch facing ESE | the solvable leap heads ENE (toward the oncoming train) | the torso turns 38° during the rise; the root yaw swaps at the push-off |
