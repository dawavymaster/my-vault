---
title: "Battle Beast Ultimate 324 — C2 Battle Beast body animation"
tags: [battle-beast, ultimate, cutscene, phase-b, chapter, animation, r6, update-324]
date: 2026-10-24
status: phase-b-chapter
implementation: false
---

# C2 — Battle Beast body animation

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [C1 Camera](C1%20Camera%20direction.md) · [C3 Opponent and contact](C3%20Opponent%20and%20two-actor%20contact.md) · [C4 VFX](C4%20VFX%20and%20lighting.md) · [C7 Technical](C7%20Technical%20implementation%20and%20data.md) · [C8 QA](C8%20QA%20and%20acceptance.md) · precedent [323 C2](../../Spider-Man%20Ultimate%20323/chapters/C2%20Spider-Man%20body%20animation.md) · [R6 crouches and kicks owner standard](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)

This chapter specifies Battle Beast's whole performance, 0.00–18.00 s real (τ 0–15.9708), as data the 323 composer copy can run: nine root segments covering every frame exactly once, twenty body layers, thirty-three constraints and 56 poses, in the 323 spec schema with the brief §9.3 deltas. It covers the vault and the three-point landing on his mace, the release, the sprint and load, the launch, the slow-motion rise onto `BB_RISE_PUNCH`, K-05 and K-06, the recoil fall, the palm landing, the stalk to the rim, the roar and the final stance. Every number comes from an offline FK model of his measured rig and a Python port of the composer's layer, root and blend arithmetic; none of it has been seen on a dressed double.

## 0. Basis, evidence and limits

- **No Studio.** Facts come from the recovery save (`rbxl.py`, Python `-I`, scratch `%LOCALAPPDATA%\Temp\claudeb324\c2`), the staged 323 sources and the read-only patches `patch324h_bb.py`, `patch324s_bb.py`, `patch324s_pack.py` (the save predates the 324s MaceGrip135F work).
- **Read from the save:** the template `Roster134Assets.B.BattleBeast."Battle Beast"` (Motor6Ds, the hidden `Mace` part), `Catalog134B/135F`, `Motion134B/135F`, `MotionKit135`, `Wardrobe134B`, `Pack135F`, `BlenderClips177/178.BattleBeast`, `LocoPack322`, `MovePack323`, `HitPack323`, `TacPack323`.
- **Computed** (scratch scripts): `fk.py` (R6 FK at any scale, the composer's `root·C0pos·joint·K`); `clips.py` (84-byte row and 323 pack decoders, per-frame steps); `gen2.py`/`layers2.py` (the performance as data; §9 is emitted from it by `emit.py`); `evalc2.py` (a port of `Lay.apply`, `Seg.eval` and the τ map, run on every real frame for both mace variants); `checks2.py` (plant and hand residuals, contacts, splash positions, mace clearance, ground penetration, hip roll); `caps.py` (the 281 arcade caps from `ruins.py`, seeded `Random(281)`).
- **Not done:** nothing rendered or played; constraints were not simulated, only the correction each must make. QA-VIS is Phase C's. Values owned elsewhere are marked ⟂C1/⟂C3/⟂C4/⟂C7.

Vault guidance applied throughout: [02 Plan support before moving the root](../../../../02%20R6%20Animation/R6%20Production/Mechanics/02%20Plan%20support%20before%20moving%20the%20root.md) ("revise an impossible root path instead of silently extending legs" decided the stalk and the sprint stances), [05 Fighting steps pivots and stops need contact intent](../../../../02%20R6%20Animation/R6%20Production/Mechanics/05%20Fighting%20steps%20pivots%20and%20stops%20need%20contact%20intent.md) and [06 Use time-based rhythm without smoothing away impact](../../../../02%20R6%20Animation/R6%20Production/Mechanics/06%20Use%20time-based%20rhythm%20without%20smoothing%20away%20impact.md).

## 1. The rig, the convention and his scale

### 1.1 Measured rig

The template's Motor6Ds are the classic R6 rig scaled uniformly by **1.1803**:

| Joint | C0 position | C1 position | Pivot in torso space at sB |
|---|---|---|---|
| RootJoint | (0, 0, 0) | (0, 0, 0) | HRP centre |
| Neck | (0, 1.1803, 0) | (0, −0.5901, 0) | (0, 1, 0)·sB |
| Right Shoulder | (1.1803, 0.5901, 0) | (−0.5901, 0.5901, 0) | (1, 0.5, 0)·sB |
| Left Shoulder | (−1.1803, 0.5901, 0) | (0.5901, 0.5901, 0) | (−1, 0.5, 0)·sB |
| Right Hip | (1.1803, −1.1803, 0) | (0.5901, 1.1803, 0) | (1, −1, 0)·sB |
| Left Hip | (−1.1803, −1.1803, 0) | (−0.5901, 1.1803, 0) | (−1, −1, 0)·sB |

The HRP sits 3.5408 above the feet (3·1.1803). The composer's `rigFrom(model)` reads these Motor6Ds unchanged; its `scaleOf` should return 1.18 from `Torso.Size.Y/2` (G1 confirms the part size). Arm pivot to fist 1.866, hip pivot to sole 2.433. The mane is a rigid accessory: it only "streams" through head motion and C4's particles.

### 1.2 Sign table (facing −z, torso-space degrees; brief §9.5, verified by FK)

| Joint | +X | +Y | +Z |
|---|---|---|---|
| Root | leans back | turns to his own left | leans to his left |
| Neck | chin up | head turns left | head tilts left |
| Right | arm forward/up (90 horizontal, 180 up) | twist | arm out to his right |
| Left | arm forward/up | twist | arm across his body (−Z raises it out to the left) |
| RLeg / LLeg | leg forward | twist (unused) | RLeg out / LLeg in (owner cap 20° in crouches) |

Pose translations are studs at sB = 1, multiplied by sB in the composer; leg `y` > 0 tucks the leg into the torso, Root `y` < 0 drops the torso.

### 1.3 Worked examples

**`BB_FERAL_LAND`** (the mace three-point, τ 1.50, HRP (−0.80, 3.54, 55.40)): Root (−42, 0, 0) with drop −1.10 (1.30 studs), Neck +48, Right (90, −15, 55), Left (−20, 0, −50), RLeg 23.75° tucked 1.329, LLeg 31.81° tucked 1.335. FK: soles on their touchdown spots R (−0.002, 55.895) and L (−1.598, 55.562), lowest corners at 0.000; the fist at (1.938, 2.114, 54.969); the mace head centre at (2.615, 0.157, 55.650), its tip 0.20 under the sand; head at y 3.5, level and forward. Thighs are 6° of roll: the drop comes from torso pitch and the tuck, not from splaying.

**`BB_RISE_PUNCH`** (the splash, τ 6.6667): Root (14, −25, 0): the chest is open and arched back 14° and the torso is turned 25° to his right, so the left shoulder leads and the right is cocked; Left (105, 0, −14) reaching up-forward at the diving rival; Right (−70, 0, 42) drawn far back and out; Neck (24, 22, 0) holding the rival in view against the torso turn; RLeg −24 trailing, LLeg 38 with the knee driven up (tuck 0.38). At the splash HRP (0.19, 21.41, 8.61) the lead fist is at (−1.15, 22.67, 6.44) and the cocked fist at (2.36, 21.46, 10.59): a 5.5-stud diagonal from his cocked fist to his lead fist, pointing up the rival's line.

**The mace.** Pack135F's `MaceGrip135F` Motor6D has C0 = `CFrame.new(0, −arm.Size.Y/2 + 0.22, −0.02)` (= (0, −0.96, −0.02) at sB 1.18) and its C1 aims the shaft along the motor's −Z (patch324s_pack). Motion135F's convention: with Weapon = identity the head points straight out of the fist along the arm's forward axis; Weapon `rx` tilts it in the sagittal plane, mace angle = arm X + W X (0 forward, 90 up, −90 down). `A.MACE324` gives pommel 0.70 behind the grip, head 0.8 long ending 2.58 from the grip, radius 0.4, haft 0.1. I use one constant **W = (−140, 0, 0)** for the whole time he holds it (§6): in the vault (Right X 125) the mace points forward out of the raised fist, at the top of the slam (Right X 158) it is raised 18° above forward, and in `BB_FERAL_LAND` the shaft runs (0.31, −0.898, 0.312), 26° off vertical, head in the sand. Witness offsets in the data (sB = 1 units): `maceGrip` Right Arm (0, −0.8136, −0.017), `maceHead` (0, −2.001, 1.398), `maceTip` (0, −2.219, 1.658).

### 1.4 His scale sB (⟂C7)

- **Measured:** sB = **1.18**, not the brief's 1.5 (§9.6; conflict 1); he stands 7.0 studs tall.
- **Unverified:** `Catalog135F` lists `scale = 1.12`, and Bloodlust (Pack135F line 595) grows him 1.12× for 8 s, so a double could be 1.32 or more. G1 measures the live double.
- **Authoring:** everything is generated by `gen2.py` from `consts.sB` = 1.18; ground root height 3.0·sB = 3.54.
- **Runtime rule (default, one line in the composer copy):** at Bind, dy = 3·(sB_live − consts.sB) is added to the y of every beast root position (keys and explicit `p0`s); plant and hand points stay on the sand. Grounded poses then keep their soles down for sB 1.0–1.5 (the tuck and the foot lock absorb the rest); airborne fist offsets change by sB_live/1.18 and the K-05/K-06 strikes re-aim (at 1.32 the lead fist lands 0.25 further out). If G1 measures a stable value other than 1.18, Phase C reruns `gen2.py` instead (the 323 `gen_data.py` practice).

### 1.5 Clocks and the τ grid

Body data is in τ. After 8.75 real every key sits at the τ of a real frame: τ = t − 1.9125 (8.75–9.00), frozen 7.0875 (9.00–9.05), t − 1.9625 (9.05–9.30), frozen 7.3375 (9.30–9.3667), t − 2.029167 after. Those values sit a quarter frame off the 1/60 grid (e.g. 8.670833) and are written to four decimals, which `snapT` leaves alone.

| Event | Real t | τ |
|---|---|---|
| vault apex / over the arcade | 0.389 / 0.50 | same |
| land1 feet (K-01) / mace head | 1.4333 / 1.50 | same |
| maceRelease | 1.80 | 1.80 |
| headSnap | 2.25 | 2.25 |
| sprint start / launch | 3.40 / 6.20 | same |
| slowIn / slowFull | 6.40 / 6.60 | 6.40 / 6.51 |
| splash pose reached | 8.167 | 6.6667 |
| splash window | 8.10–8.40 | 6.660–6.690 |
| slowOut / realtime | 8.50 / 8.75 | 6.70 / 6.8375 |
| K-05 strike frames / contact | 8.9333–9.00 | 7.0208–7.0875 |
| K-06 strike frames / contact | 9.1833–9.30 | 7.2208–7.3375 |
| recoil apex | 9.758 | 7.729 |
| land2 (K-08) | 10.70 | 8.6708 |
| rise2 | 11.20–11.75 | 9.1708–9.7208 |
| steps K-09 / K-10 / K-11 | 11.95 / 12.45 / 12.95 | 9.9208 / 10.4208 / 10.9208 |
| stop / inhale | 13.10 | 11.0708 |
| roar / roarEnd | 13.30 / 14.20 | 11.2708 / 12.1708 |
| foeStir (C3) / the nod | 15.50 / 15.78 | 13.4708 / 13.75 |
| end | 18.00 | 15.9708 |

## 2. Clip inventory

Max step is the worst joint's rotation per 60 Hz frame at 1.0×, measured from the decoded rows.

| Clip | T | Max step | Used | Why |
|---|---|---|---|---|
| `LocoPack322/Run` | 0.667 loop | 15.9 | **yes**, τ 3.50–5.4667, `from` 0.6, speed 4/3, mask {Root, Neck, Right, Left} | The game's own run for him (brutes are rebased on it). At 4/3 the arms peak 21.2°/frame and right contacts fall at 3.55, 4.05, 4.55, 5.05 with my keyed legs. Its Root adds ±18.8° twist, −16.7° lean and a 0.37–0.53 drop. |
| `LocoPack322/Run2` | 0.55 loop | 38.9 (RLeg) | no | Fails QA-ANI-01 alone (the 323 finding, re-measured; conflict 4). |
| `LocoPack322/Walk` | 0.867 loop | 4.7 | no | His rim walk is three deliberate planted steps, not a cycle. |
| `MovePack323/Land` | 0.633 | 42.1 (Right) | no | First frames step 42°; the landings are keyed around the mace. |
| `MovePack323/Jump`, `Fall`, `Crouch` | — | 7.7 / 3.5 / 0.1 | receipts | `Crouch` tucks the legs into the torso: the pack's own practice. |
| `HitPack323/*` | — | 11.9–38.1 | no | Those are the foe's (C3). |
| `BlenderClips177.BattleBeast/*` | 0.83–1.63 | 0.1–2.3 | no | No library branch in the composer, and every clip carries the mace on his shoulder. |
| `BlenderClips178.BattleBeast/*` | 0.52–1.30 | 3.1–22.7 | no | Superseded for him by LocoPack322 (owner 2026-10-21). |

**His own performances as receipts.** `Motion135F` was read as data, not played: the shoulder idle and its Weapon convention, `BB135Pounce` (tucked crouch, mace raised in the air, a dropped mace-first landing) and `BB135Roar` (chest fill, then arms back and out with a five-key shudder). They set the identity numbers of the landings and the roar.

**Engine facts found while measuring (⟂C7).**
1. A noise layer may name at most **three** joints (27 seeded phases, 9 per joint; a fourth indexes `nil`). The roar tremor is two rows.
2. `v0 = "auto"` uses a one-sided difference (0.125 studs/s low under g 60; 0.11 high after 0.87 s). Every ballistic here has an explicit `v0`.
3. Override layers hand over on top of each other: an outgoing full layer with a blendOut drags the body through the rest pose (323's 89° pop). Every outgoing layer here keeps blendOut 0 until the next is fully in.

## 3. The pose library

The full table is §9.1. Every grounded pose was solved by FK so that both soles sit on their plant spots (lowest corner within ±0.02) at the HRP of its key; the leg X and tuck in the data are those solutions, not guesses.

### 3.1 Vault and the mace landing (B0–B1)

| Pose | τ | Description | Receipt |
|---|---|---|---|
| `BB_VAULT` | 0.00–0.30 | Arms flung forward and wide (125/118, Z ±40), mace pointing forward out of the raised right fist, chest arched 10, legs tucked hard (80/96, tuck 0.7–0.8): a big cat clearing a wall | brief §7.4; M2 flight sheet 271.50 s (knees tucked, arms forward) |
| `BB_VAULT_CREST` | 0.55 | Arms opening wider (Z ±58–60) and chest higher (14) as he passes over the arcade: the silhouette beat | brief S01 |
| `BB_DROP` | 1.00 | Unfolding: the mace hand rises to 150 (mace 10° above forward), the left arm swings out-down for balance (50, Z −70), legs open to 38/26 | `BB135Pounce` leap (mace over the head in the air) |
| `BB_LAND_REACH` | 1.35 | The slam cocked: right arm 158 with the mace up and back, left arm forward-out, legs reaching for the sand (16/24) | `BB135Pounce` |
| `BB_TOUCH` | 1.4333 | Feet touch at standing height; the slam is already moving (Right 128) | — |
| `BB_FERAL_LAND` | 1.50–1.55 | The three-point on the mace head (§1.3): torso −42, head up 48, left arm back and out | owner tucked-leg image; brief §7.4; `BB135Pounce` land |
| `BB_FERAL_SETTLE` | 1.75 | The lion lifts a little (Root −38, drop −1.0) and glances (Neck Y −10); hand still on the grip | `Motion135F` idle "sniff" (a head shift, not a twitch) |
| `BB_RISE_L1` | 2.10 | Upright over the same wide footprint, right arm hanging back (−8, Z 8) clear of the haft | — |
| `BB_LOOKUP` | 2.25–2.72 | Chest lifts 4, head up 30; the look constraint takes the head to the rival (§4.2) | — |
| `BB_TOUCH_P`, `BB_FERAL_LAND_P`, `BB_FERAL_SETTLE_P` | fallback | The same landing with the right palm on the sand (Right (70, 0, 0) dropped 0.5, torso −40, drop −1.45, legs tucked 1.72–1.78) | 323 THREE_POINT_LAND (structure) |

### 3.2 The set, the sprint, the load (B2–B3)

| Pose | τ | Description |
|---|---|---|
| `BB_SET_STEP`, `BB_SET_STEP2` | 2.95, 3.20 | Two steps forward-left out of the landing footprint, away from the planted mace; torso dropping to −16 and −24 |
| `BB_SPRINT_SET` | 3.35–3.40 | Sprinter's set, left foot forward: torso −34, drop −0.6, right arm back (−45), left arm forward (60), front thigh 57° tucked 0.65 |
| `BB_DRIVE` | 3.5167 | The first drive: torso −30, arms reversing, the front leg still under him as he leans past it |
| `BB_RUN_R` / `BB_RUN_L` | each touchdown | Contact leg 38° tucked 0.65 so the sole lands 0.45 ahead of the hip with its corner on the sand; trailing leg −38 with a high heel kick (tuck 0.95) |
| `BB_RUN_R_OFF` / `BB_RUN_L_OFF` | each toe-off | Stance leg pushed back to 14° (tuck 0.75); swing leg tucked high (30°, tuck 1.0) passing under him |
| `BB_BRAKE_IN`, `BB_BRAKE` | 5.3667, 5.52 | The braking step: torso comes up to −8 with the arms out (Z ±30) as the right foot plants ahead |
| `BB_PLANT2` | 5.72 | Both feet down side by side, torso −16, drop −0.8 |
| `BB_LOAD` | 5.85–6.00 | Deep tucked crouch: torso −30, drop −1.2 (1.42 studs), arms swept back (−40), thighs tucked 1.25–1.30, head up 40 at the rival |
| `BB_LAUNCH_EXT` | 6.20 | Full extension at toe-off: torso up 6, arms thrown up-forward (120), legs straight and angled back (−18/−14) |

The brute carriage is an additive Root lean of −8° and a −0.2 drop over the run clip (τ 3.55–5.40), the Movement pack note's "heavier lean, shorter stride".

### 3.3 The rise, the clash, the blow, the fall (B4–B7)

| Pose | τ | Description | Receipt |
|---|---|---|---|
| `BB_RISE` | 6.40 | Rising out of the launch: arms coming down and forward, the left arm leading (120), the left knee driving up | M2 flight sheet 272.00 s (two airborne fighters, arm extended, legs trailing) |
| `BB_RISE_PUNCH` | 6.6667 | **The splash**: chest open, right arm drawn far back, left arm forward (§1.3) | M1 comic (description); M2 approach sheet 108.00 s (the arm drawn back, the turned shoulder) |
| `BB_RISE_PUNCH_DEEP` | 6.80–7.0208 | The coil at its deepest: right arm −78, the left fist pulled in to 88 to load the jab | — |
| `BB_CLASH_L` | 7.0875 | **K-05**: left fist thrust up-forward at 38.5° elevation, torso turned 30° right behind it | M2 109.00 s (the arm extended across the shot) |
| `BB_CLASH_RECOIL` | 7.1542 | The shock drives his left arm back (96, Z −26); the torso starts to unwind | brief §7.1 |
| `BB_HAYMAKER_LOAD` | 7.2208 | The unwinding: Root Y −6, right arm out wide (−40, Z 58) | — |
| `BB_HAYMAKER` | 7.3375 | **K-06**: torso turned 34° left, the right fist driven over-and-through to the chest (112, Z −6), left arm pulled back (10, Z −48) | M2 110.00 s (the fist driving through) |
| `BB_FOLLOW` | 7.4208 | Follow-through: torso to 42°, the arm continues down-across | — |
| `BB_RECOIL` | 7.55 | Thrown up and back by the blow: chest arched 14, arms flung out | — |
| `BB_FALL_TUCK`, `BB_FALL_REACH` | 7.95, 8.50 | Tucked while falling (legs 55/70) then unfolding, the right arm reaching for the sand | 323 FLIP_TUCK / LAND_REACH structure |
| `BB_TOUCH2`, `BB_FERAL_LAND_PALM` | 8.6708, 8.7375 | The feral palm three-point at L2: torso −40, drop −1.5, right palm on the sand (Right (60, 0, 10) dropped 0.5), legs tucked 1.84–1.85 | owner tucked-leg image |
| `BB_FERAL_SETTLE2`, `BB_RISE_L2`, `BB_STAND_L2` | 9.05–9.7208 | He lifts, glances at the crater (Neck Y −14), rises into a low stalking stance (Root −14, drop −0.3) | — |

### 3.4 The stalk, the roar, the final image (B8–B9)

| Pose | τ | Description | Receipt |
|---|---|---|---|
| `BB_STALK_L1`, `BB_STALK_R1`, `BB_STALK_L2` | 9.9208, 10.4208, 10.9208 | Contact poses of the three steps: torso −16 and dropped 0.35 (a lowered, predatory walk, the thighs reading as bent knees), the torso yawing ±6 with each step, arms swinging opposite | 281 `B_WALK` (Root −16, forward hunch); Battle Beast dossier ("a forward lean can suggest predatory intent without collapsing the spine") |
| `BB_PUSH_R1`, `BB_PUSH_L1`, `BB_PUSH_R2` | 10.1208, 10.6208, 10.9458 | The lift-off pose of the trailing foot, solved so that foot is still on its spot | — |
| `BB_STAND_RIM` | 11.0708, 12.5708–13.55 | On the rim, chest level, head down at the beaten rival (Neck −16) | — |
| `BB_INHALE` | 11.2208–11.2708 | The chest fills: Root +6, chin down −8, arms out-forward 14 (Z ±26) | `BB135Roar` fill |
| `BB_ROAR` → `BB_ROAR_PEAK` | 11.3542 → 11.75–12.1708 | The roar to the sky: chest up 18 → 22, head back 40 → 46, arms back and down (−38 → −46, Z ±30–34), knees bent (drop −0.45 → −0.50, thighs tucked 0.60–0.67) | `BB135Roar`; brief §7.4 `BB_ROAR` |
| `BB_ROAR_END` | 12.40 | Head comes down level, breathing hard | — |
| `BB_NOD` | 13.75 | The respect nod (Neck −30) answering the rival's stir | 281 `B_NOD`; dossier ("appraisal rather than only a permanent open-mouthed roar") |
| `BB_SUN` | 14.75–15.97 | He turns to the sun: Root Y 20, Neck (24, 45): 65° to his left (A −x) and 24° up | brief §7.1 |

The library holds 56 entries: 54 `BB_` poses (every §7.4 name that is Battle Beast's, plus intermediates) and two additive step lifts (`LIFT_L`, `LIFT_R`). `BB_SPRINT` of §7.4 is the run pair `BB_RUN_R`/`BB_RUN_L` with the clip's torso; `BB_STAND_RIM` and `BB_LOOKUP` keep their brief names.

## 4. Beat-by-beat performance

All coordinates are arena space A (brief §4.1), times τ with real t in brackets where they differ.

### 4.1 B0–B1 The vault and the three-point landing on the mace (0.00–1.80)

**Root.** One ballistic segment from τ 0.00 to 1.4333 (86/60), so there is no velocity step at the cut-in at 0.30:

| Item | Value |
|---|---|
| p0 at τ 0 | (−0.80, 31.693, 98.999), outside the wall under black |
| v0 | (0, 23.357, −30.0), g (0, −60, 0) |
| P0 at 0.30 | (−0.80, 36.00, 90.00): brief P0 within F ±2 (x −0.8) |
| apex | 0.389, y 36.24 |
| over the arcade (r 84) | 0.50, y 35.87 |
| touchdown | 1.4333 at (−0.80, 3.54, 56.00): L1 with x −0.8 (F ±1); velocity (0, −62.6, −30) |
| orientation | rot0 pitch −20 (diving over the wall), spin about X +20° smooth3, upright at touchdown; at 0.50 the pitch is −14.4 |

**Clearance over the arcade.** On the x = 0 line the vault crosses arcade segment 36 (A (0, 84) = R (−46.6, 69.9), azimuth 326°). Its cap, reproduced from `ruins.py`, is **30.46** (35 and 37 are 30.0 and 26.9; the "38" in the brief is the intact segments' height). At 0.50 his root is at 35.87 and his lowest point (tucked legs) about 34.3: 3.8 of clearance. The tiers (top 21.4 at r 82, falling inward) and the podium wall (r 60–63, height 7) pass 9–14 below him. ⟂C1 confirms the cap with the G1 raycast.

**Layers.** Vault keys τ 0–1.40 (`BB_VAULT` held through black to 0.30, `BB_VAULT_CREST` 0.55, `BB_DROP` 1.00, `BB_LAND_REACH` 1.35, all smooth), then the variant landing layer 1.35–2.15 on top (blendIn 0.05): `BB_TOUCH` at 1.4333 (linear), `BB_FERAL_LAND` at 1.50 (`out`), held to 1.55, `BB_FERAL_SETTLE` 1.75 (smooth), `BB_RISE_L1` 2.10 (smooth).

**The impact.** At touchdown he falls at 62.6 studs/s and travels at 30. Both are absorbed through the contact instead of stopping dead (the 323 landing rule):
- the Root joint drops 1.30 studs over the 4 frames 1.4333–1.50 on an `out` ease, whose initial rate (3 × 1.30 / 0.0667 = 58 studs/s) continues his fall;
- the HRP carries on 0.60 forward over the planted feet in the same 4 frames (`out`, initial 27 studs/s); the rigid legs pitch back under him to stay on their spots.

Feet touch at 1.4333; the mace head bites at 1.50 at the bottom of the sink. Two beats, four frames apart: "boom-BAM", feet then weapon.

**Constraints.** Plants on both soles from 1.4333 (explicit, the touchdown spots): R (−0.002, 0.243, 55.895) to 2.95, L (−1.598, 0.165, 55.562) to 2.72. The hand on the grip (mace variant) and the mace itself are §6.


### 4.2 B1–B2 Rise, the head snap, two steps into the set (1.75–3.40)

**Root** (keys, τ 1.50–3.40): held at (−0.80, 3.54, 55.40) to 2.72; (−1.05, 3.54, 55.10) at 2.95 (smooth); (−1.70, 3.54, 54.95) at 3.20 (smooth); held to 3.40.

**Layers.** `BB_RISE_L1` 2.10 → `BB_LOOKUP` 2.25 (`out`) → held to 2.72 → `BB_SET_STEP` 2.95 → `BB_SET_STEP2` 3.20 → `BB_SPRINT_SET` 3.35 (all smooth) → held to 3.40. Additive step lifts: left 2.72–2.95 (peak 2.835, `LIFT_L` = +26° and 0.32 tuck), right 2.95–3.20 (peak 3.075). A breathing noise on the Root (0.6°, 0.5 Hz) runs 2.25–2.70 so the held look is alive without a twitch.

**The head snap (2.25).** A look at the rival's head, 2.22–2.75, lead 0, blendIn 3 frames, maxPitch 45: the head finds the rival (32.6° up, dead ahead) before the chest lifts with `BB_LOOKUP` over 9 frames. This is S02's cut motivation.

**Steps.** Two steps left-forward, not one straight ahead: the planted mace stands on his right with its pommel (1.72, 2.74, 54.75) leaning toward him, and a straight step would sweep his right arm through the haft (clearances in §6.3).

**Plants** (every one is explicit): R stays at its L1 spot to 2.95 (blendOut 2 frames); L lands at (−2.25, 0.306, 54.25) from 2.95 (the set's front foot, to the drive's toe-off at 3.5167); R lands at (−1.00, 0.187, 55.75) from 3.20 (the push foot, lifts at 3.40). Pre-constraint residuals: R ≤ 0.25, L 0.40 at landing (a 0.4 sideways placement over the 3-frame blend-in), 0.23 at toe-off; the set R 0.10.

### 4.3 B3 The sprint, the brake, the load and the launch (3.40–6.20)

**Root** (keys every 0.05 s from a speed profile, τ 3.40–6.20). Speed along −z:
- 3.40–4.15: 0 → 21.6 on an `out2` curve (the explosive start: 58 studs/s² at the first frame, 7.8 studs/s by the first touchdown);
- 4.15–4.95: 21.6 (the brief's "≈ 26": 26 does not fit 37 studs in 2.4 s with a stop at the end, conflict 5);
- 4.95–5.80: 21.6 → 2.5 (smooth) through the braking steps;
- 5.80–6.10: 2.5 → 0 over the planted feet;
- 6.20: the toe-off key at pL = (0.20, 3.572, 16.132), pitch −16, `in` ease. L = (0, 0, 16) with z inside F ±1.5.

Lateral path: x −1.70 to z 52.5, then smooth to 0 by z 46 (clear of the NW column: at z 45.7 his body spans x −2.45…2.57 against the column's surface at x −3.00; 0.55 of clearance), 0 under the lintel, then 0.2 at the launch. The root yaws with the path (up to −21.4° at z 49.3) so he never crabs sideways.

**Layers.** Drive keys 3.40–3.62 (`BB_SPRINT_SET` → `BB_DRIVE` 3.5167 smooth3); the run clip on the upper body from 3.50 (blendIn 0.10); keyed legs from 3.55 (blendIn 0.07): `BB_RUN_x` at each touchdown and `BB_RUN_x_OFF` at its toe-off (linear), `BB_RUN_y` at the next touchdown (smooth); the carriage additive; then the brake/load/launch layer from 5.3667 (blendIn 0.10, on top of the still-full run layers, which end at 5.4667).

**K-03 sprint plants** (`at = "auto"`: the contact pose's own sole at its touchdown; the resolved spots below are the offline values):

| Touchdown τ | Foot | Resolved sole (x, y, z) | Stance frames | Pre-constraint correction at toe-off |
|---|---|---|---|---|
| 3.55 | R | (−0.751, 0.253, 53.669) | 4 | 0.36 |
| 3.80 | L | (−2.328, 0.179, 50.430) | 3 | 0.33 |
| 4.05 | R | (0.983, 0.179, 45.828) | 3 | 0.37 |
| 4.30 | L | (−0.982, 0.179, 40.421) | 3 | 0.37 |
| 4.55 | R | (0.982, 0.179, 35.057) | 3 | 0.37 |
| 4.80 | L | (−0.982, 0.179, 29.657) | 3 | 0.37 |
| 5.05 | R | (0.982, 0.179, 24.282) | 3 | 0.35 |
| 5.30 | L | (−1.013, 0.257, 19.663) | 4 | 0.38 |

Each stance starts with zero correction; in its three frames the body travels 1.08, the toe-off pose takes the leg most of the way back, and the plant aim and the composer's foot lock (R-31 `rootReach`) close the rest (≤ 0.38) before a 2-frame release.

**The brake and K-04.** The right foot plants ahead at (0.956, 0.12, 17.531) at 5.52 (`BB_BRAKE`: the torso comes up to −8 and the arms go out to catch the mass); the left lands beside it at (−0.556, 0.12, 17.362) at 5.72 (`BB_PLANT2`); both hold through the load to 6.1167 (pre-constraint residual ≤ 0.40). `BB_LOAD` from 5.85, held to 6.00, then the extension to `BB_LAUNCH_EXT` 6.00–6.20 (linear, 12 frames, so the arms are still swinging up at toe-off). At 6.1167 each sole plant hands over to a toe plant at its toe point (0.956, 0, 16.941) and (−0.556, 0, 16.772) (hard handover at full weight, the 323 pass-2 practice); the toes release at 6.20. K-04 "plants, toe-off at 6.20": met.

**The launch.** The ballistic from 6.20 (impulse = true: the take-off is the declared velocity step, R-29) with v0 = (−0.028, 52.223, −16.128) and g 60. It is solved from the clash: his left fist must be at K = (0, 28, 0) at τ 7.0875 in `BB_CLASH_L`, so the root must be at (0.175, 26.290, 1.818). Rot0 pitch −16 spins +16° (smooth3) to upright at the clash. His vertical speed at the clash is −1.03 studs/s: **he meets the rival at the top of his leap**, the suspended moment the comic draws. Brief §7.1 suggested v0 ≈ (0, 58, −18); the solved value is the one that reaches K.

**Looks.** At the rival's head 3.40–6.15 (lead 4, maxPitch 45; the rival is 33–39° up through the sprint) and 6.20–7.03 (lead 2, maxYaw 50).


### 4.4 B4 The rise in slow motion (τ 6.20–7.0208; real 6.20–8.9333)

See §5. Root: the launch ballistic; layer: the air keys `BB_LAUNCH_EXT` → `BB_RISE` 6.40 → `BB_RISE_PUNCH` 6.6667 → `BB_RISE_PUNCH_DEEP` 6.80, held to 7.0208.

### 4.5 B5 The clash and the blow (τ 7.0208–7.55; real 8.9333–9.5792)

**Root.** The launch ballistic ends at the clash. A keys segment τ 7.0875–7.3375 (impulse) takes him from (0.175, 26.29, 1.818) to (0.333, 25.576, 1.095), pitch 0 → −10, `smooth`: the clash kills his momentum, and in the quarter second to K-06 he sinks 0.71 and drives 0.72 toward the rival as he throws the blow (gravity alone would sink him 1.9; the exchange holds him up). From K-06 the recoil ballistic (impulse) starts with v = (0.50, 23.473, −10.084).

**K-05 phase table** (left fist to the rival's right fist at K; ⟂C3 owns the witness and tolerance ≤ 0.2):

| Phase | τ | Real t | Frames | What moves |
|---|---|---|---|---|
| Anticipation | 6.40–7.0208 | 6.40–8.9333 | — | The whole slow rise is the wind-up: chest opens, right arm cocks to −78, the left fist is pulled in to 88 (§5) |
| Strike | 7.0208–7.0875 | 8.9333–9.00 | **4** | Linear: Left X 88 → 132 and Z −20 → +24 (60° of arm rotation, 15°/frame); Root Y −14 → −30 and Root X 16 → −4 (the torso turns behind the fist); Neck Y 14 → 28 keeps the eyes on the fist |
| Contact | 7.0875 | 9.00 | — | Offline the fist is at K to 0.001 |
| Hold | τ frozen | 9.00–9.05 | 3 | No body moves (QA-ANI-19) |
| Recovery = reaction | 7.0875–7.1542 | 9.05–9.1167 | 4 | `out2`: the shock drives the arm back to 96 and out (Z −26); the torso starts to unwind (Root Y −30 → −20) |

**K-06 phase table** (right fist to the rival's chest; DamageAt; ⟂C3 owns the receiver and tolerance ≤ 0.2):

| Phase | τ | Real t | Frames | What moves |
|---|---|---|---|---|
| Anticipation | 7.0875–7.2208 | 9.05–9.1833 | 8 | The left arm's recoil pulls the left shoulder back and unwinds the torso (Root Y −30 → −20 → −6); the right arm stays cocked and opens wide (−62 → −40, Z 48 → 58); the root starts its drive |
| Strike | 7.2208–7.3375 | 9.1833–9.30 | **7** | Linear: Right X −40 → 112 and Z 58 → −6 (the haymaker comes round and through, 21.7°/frame); Root Y −6 → +34 and Root X −4 → −12; Left 60 → 10 (counter-pull); root 0.71 down and 0.72 forward |
| Contact | 7.3375 | 9.30 | — | Offline the fist is at the nominal chest (0.70, 25.90, −1.50) to 0.000 |
| Hold | τ frozen | 9.30–9.3667 | 4 | No body moves |
| Follow-through | 7.3375–7.4208 | 9.3667–9.45 | 5 | `out`: torso to 42°, the arm continues down-across (92, Z −28); the recoil arc starts |
| Recovery | 7.4208–7.55 | 9.45–9.5792 | 8 | Into `BB_RECOIL`: chest arched 14, arms flung out |


**Constraints.**
- K-05 `strike` Left, `fist_L` → target `fist_R`, t 7.0875, window 0.10, hold 0, t0 6.99, t1 7.16.
- K-06 `strike` Right, `fist_R` → target `chest`, t 7.3375, window 0.12, hold 0, t0 7.22, t1 7.43.
- Hold 0 because τ itself is frozen during the hit-stops; the composer's contact-frame correction (323 pass 3) keeps the authored swing. These rows are C3's; they are written here so the beast data is complete.

**Receiver geometry assumed (⟂C3).** At K-06 the rival's chest has come down to (0.70, 25.90, −1.50): his dive momentum carries his body past his stopped fist toward Battle Beast, so the haymaker meets it at shoulder height and drives it down along −z (brief §7.1's 50° knock-down). If C3 moves it: root at K-06 = chest − (0.367, 0.324, −2.595), then re-solve the recoil v0 (§4.6).

### 4.6 B6–B7 Recoil, fall and the feral landing at L2 (τ 7.3375–9.7208; real 9.3667–11.75)

**Root.**

| Segment | τ | Values |
|---|---|---|
| ballistic | 7.3375–7.80 | p0 auto, v0 (0.50, 23.473, −10.084), g 60, rot0 pitch −10, spin +25° (`out`): thrown up and back by the blow |
| ballistic | 7.80–8.6708 | p0 (0.5646, 30.0151, −3.5685), v0 (0.50, −4.2771, −10.084): the same parabola, written explicitly; spin −15° (smooth3): upright at touchdown |
| keys | 8.6708–16.00 | touchdown (1.00, 3.54, −12.35), then (1.00, 3.54, −12.60) at 8.7375 (`out`: 0.25 of follow-through; impact 56.5 down and 10.1 forward), hold to 9.6208, then the stalk (§4.7) |

v0 = ((L2 − p)/T, (3.54 − p_y + 30T²)/T), T = 8.670833 − 7.3375; apex 30.17 at τ 7.729 (real 9.758). Touchdown z −12.35 (inside L2's F ±1.5) keeps the walk's strides within rigid-leg reach (§4.7). C3's crash at X (10.20) happens while he is in the air; the look (7.40–8.45, at the rival's chest) keeps his face on it.

**Layers.** `BB_RECOIL` → `BB_FALL_TUCK` 7.95 → `BB_FALL_REACH` 8.50 → `BB_TOUCH2` 8.6708 → `BB_FERAL_LAND_PALM` 8.7375 (`out`; Root drop 1.77 studs in 4 frames, initial rate 80 against his 56.5 impact: the body keeps falling into the crouch and compresses hard) → held to 8.7875 (the brief's "2–4 frames of contact") → `BB_FERAL_SETTLE2` 9.05 → held to 9.1708 → `BB_RISE_L2` 9.45 → `BB_STAND_L2` 9.7208.

**K-08.** Soles R (1.798, 0.25, −12.455) to 10.1208, L (0.202, 0.172, −12.788) to 9.6208. Right palm on the sand at (3.068, 0.228, −13.161), weight 0 → 1 over 8.7042–8.7375 (the palm slaps down in 2 frames), held to 9.15, released by 9.25 as the rise starts. No skid: the brief allowed ≤ 0.4 declared; none is needed.

### 4.7 B8 The stalk to the rim and the roar (τ 9.6208–12.5708; real 11.65–14.60)

**The stalk.** Three planted steps on brief time and a stop, at 2.0–2.2 studs per step:

| Event | τ (real) | Foot / spot | HRP (x, z) |
|---|---|---|---|
| left lifts | 9.6208 (11.65) | — | (1.00, −12.60) |
| K-09 left lands | 9.9208 (11.95) | L at (−0.184, 0.416, −14.60) | (0.85, −13.50) |
| right lifts | 10.1208 (12.15) | — | (0.80, −13.70) |
| K-10 right lands | 10.4208 (12.45) | R at (1.784, 0.416, −16.30) | (0.75, −15.20) |
| left lifts | 10.6208 (12.65) | — | (0.72, −15.55) |
| K-11 left lands | 10.9208 (12.95) | L at (−0.41, 0.402, −18.05) | (0.62, −17.00) |
| right lifts | 10.9458 (12.975) | — | (0.62, −17.12) |
| stop: right lands | 11.0708 (13.10) | R at (1.544, 0.17, −18.55) | (0.62, −18.25) = Rim (0.6, −18.5) F ±1 |

The stalk is lowered (Root drop 0.35·sB), for character and because the rig needs it: a rigid leg under a hip 2.36 above the sand reaches only 0.57 forward, so 2-stud strides need the hips 0.4 lower. The body moves over the new foot only after it lands, and the trailing foot lifts when it is ≤ 1.25 behind the hip. Plants are `auto` (resolved above); corrections ≤ 0.45, except K-11's 0.73 while he twists toward the sun with both feet held.

**The stop and the roar.** "Stop 13.05" lands at 13.10 (F ±0.05). The roar layer runs from 11.0458 (blendIn 0.025):

| Phase | τ (real) | Pose and motion |
|---|---|---|
| inhale | 11.0708–11.2708 (13.10–13.30) | `BB_STAND_RIM` → `BB_INHALE` (smooth), held 3 frames: the chest fills and the chin drops as he gathers |
| roar snap | 11.2708–11.3542 (13.30–13.3833) | → `BB_ROAR` in 5 frames (`out`; worst 25.4°/frame): chest up 18, head back 40, arms thrown back and down, knees bent |
| roar push | 11.3542–11.75 | → `BB_ROAR_PEAK` (smooth): the push goes on, chest 22, head 46, arms −46 |
| sustain | 11.75–12.1708 (to 14.20) | held, with effort tremor: noise Root/Right/Left 1.2° at 7 Hz and Neck 1.0° at 5 Hz, blendOut 0.15 |
| release | 12.1708–12.40 | → `BB_ROAR_END` (smooth): the head comes down |
| settle | 12.40–12.5708 (to 14.60) | → `BB_STAND_RIM` |

The roar is whole-body and braced: both soles held (K-12), the legs angled back under a torso that leans 22° back (legs −19/−30 with 0.64–0.67 tuck), so the pressure reads from the feet up. Nothing covers his face (FX-ROAR hugs the ground, ⟂C4).

### 4.8 B9 The final image (τ 12.5708–15.9708; real 14.60–18.00)

`BB_STAND_RIM` held, breathing noise on the Root (0.8°, 0.35 Hz). The look at the rival runs 12.50–14.10 (lead 6, maxPitch 55): his head is held down on the beaten foe. C3's weak head lift at 15.50 real (τ 13.4708) is answered 0.28 s later by `BB_NOD` (τ 13.55–13.95; real 15.58–15.98), a slow 14° dip and return. Then the turn to the sun, τ 14.15–14.75 (real 16.18–16.78, smooth over 0.6 s): Root Y 20 and Neck (24, 45) bring his face 65° to his left and 24° up into the sun, the mane against the light, held to the end cover (17.50) and under black to 18.00. The sun bearing (A (−0.891, 0.454, −0.023), 90° to his left) is turned through 65°, so the camera on +x (C1 S09) still sees a three-quarter rear profile and not only the back of his head (⟂C1).

Triumph, then respect, then the warrior looking for the next worthy fight.

## 5. The slow-motion performance (B4)

The world runs at 0.1 from 6.60 to 8.50 real. His body is authored in τ and the launch parabola is physical in τ, so in real time he rises only 5.3 studs in the 1.9 s of full slow (y 16.9 → 22.2) while the camera arcs at real speed (⟂C1). What moves is chosen so the splash is reached early and then held:

| τ | Real t | Done (RISE → RISE_PUNCH) | Right arm | Left arm | Torso | Legs | Root |
|---|---|---|---|---|---|---|---|
| 6.20 | 6.20 | launch | 120 (thrown up) | 120 | X 6 | straight, −18/−14 | (0.20, 3.57, 16.13) |
| 6.40 | 6.40 | `BB_RISE` | 60, out 35 (coming down) | 120 leading | X 10, Y −10 | left knee up 30 | (0.19, 12.82, 12.91) |
| 6.51 | 6.60 | 36 % | 16 (swinging back) | 115 | X 11, Y −15 | 33 | y 16.9 |
| 6.55 | 7.00 | 63 % | −20 (drawing back) | 111 | X 12, Y −19 | 35 | y 18.2 |
| 6.60 | 7.50 | 90 % | −57 | 107 | X 14, Y −23 | 37 | y 19.7 |
| 6.65 | 8.00 | 99.8 % | −70 | 105 | X 14, Y −25 | 38 | y 21.0 |
| **6.6667** | **8.167** | **`BB_RISE_PUNCH`** | −70, Z 42 | 105, Z −14 | X 14, Y −25 | 38 / −24 | (0.19, 21.41, 8.61) |
| 6.69 | 8.40 | 2.7 % toward DEEP | −70 | 105 | — | — | (0.19, 21.96, 8.23) |
| 6.80 | 8.71 | `BB_RISE_PUNCH_DEEP` | −78, Z 46 | 88 (fist pulled in to load) | X 16, Y −14 | 42 | — |
| 6.8375–7.0208 | 8.75–8.9333 | held coil | — | — | — | — | real speed again |

- **The splash frame lands on `BB_RISE_PUNCH`** (reached at 8.167, unchanged to 8.40; QA-CAM-10's window 8.10–8.40 sees one pose). Positions for C1's composition: torso (0.19, 21.41, 8.61) → (0.19, 21.96, 8.23), head (0.09, 23.09, 9.02), lead fist (−1.15, 22.67, 6.44), cocked fist (2.36, 21.46, 10.59). He is rising toward −z and up; the rival is upper right in C1's +x lens.
- **QA-ANI-19.** Per τ-frame the worst joint step in τ 6.40–6.8375 is 15.1° (right shoulder, τ 6.52–6.55, the draw-back), half the 30° limit; per real frame that is 1.5°. During both hit-stop holds τ is frozen and nothing moves.
- **The mane** is rigid; its streaming is C4's slowed wind (TimeScale = rate) and the head's 22° of yaw and 24° of lift.
- **The coil before the jab.** The deep coil is reached as time snaps back (8.71) and held 13 frames into S05 (to 8.9333): the last readable shape before the 4-frame jab.

## 6. The mace

### 6.1 Ownership sequence ([Hand and weapon ownership](../../../../14%20Studio%20Production/Knowledge/Concepts/Hand%20and%20weapon%20ownership.md), [Prop release and handoff without a jump](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Prop%20release%20and%20handoff%20without%20a%20jump.md))

| τ | Owner | State |
|---|---|---|
| 0.00–1.50 | the right fist | On `MaceGrip135F` at the constant Weapon W = (−140, 0, 0): forward in the vault, raised over his head at 1.35, slammed down in 4 frames (Right 128 → 90, 12.5°/frame) |
| 1.50 | the sand | The head bites: centre (2.615, 0.157, 55.650), tip (2.739, −0.202, 55.775) 0.20 deep. **The double's mace is detached and anchored here**, at exactly the pose it has |
| 1.50–1.80 | the sand, the hand on it | `hand` Right at (2.107, 1.981, 54.920) (the palm witness 0.19·sB under the grip); the body settles over it (residual ≤ 0.21, the fist slipping a little on the haft as he lifts) |
| 1.80–1.8667 | release | The hand's weight 1 → 0 over 4 frames; the arm follows `BB_RISE_L1` down and back off the grip |
| ≥ 1.8667 | the sand | The mace stands alone, leaning 26° (pommel (1.721, 2.743, 54.751)), in the background of S03 and S09 (⟂C1, ⟂C4) |

### 6.2 What C7 and C4 implement (⟂C7, ⟂C4)

1. **Weapon angle.** The composer drives the six R6 joints only. At dress, the director sets the double's `MaceGrip135F.Transform = CFrame.Angles(math.rad(-140), 0, 0)` once (nothing else animates that motor on a double; Pack135F's mace-clearing hook runs only on live heroes). No composer change.
2. **Detach at τ 1.50, as a pure function of τ.** At bind, compute M = `C.PartCF("beast", "Right Arm", 1.50) * motor.C0 * W * motor.C1:Inverse()`. Each frame: if τ < 1.50 the mace is on its motor; else it is anchored at M (motor disabled, part re-parented under the stage). Scrubbing back re-attaches it (QA-FPS-03). Check values for M: grip (1.938, 2.114, 54.969), shaft (0.310, −0.898, 0.312).
3. **Variant.** `consts.maceMode = "plant" | "palm"`, decided at bind; layers and constraints tagged `variant` are compiled only for the matching mode (a one-line filter in `Lay`/constraint compile).
4. **C4** bursts sand at the head point and both soles at 1.4333–1.50 (FX-LAND1), and treats the mace as a static prop after 1.50.

### 6.3 Release clearance

Mace (haft radius 0.1, head 0.4) to his body boxes after the detach: −0.47 at 1.80, −0.39 at 1.8667, −0.30 at 1.90, −0.15 at 1.95 (the fist sliding up off the grip, the intended contact), +0.03 at 2.00, +0.15 at 2.10, +0.03 at 2.30–2.60 (his hanging right arm passes 0.03 from the pommel), +0.38 at 3.00, ≥ +0.75 from 3.20. ⟂C8: QA-ANI-12 exempts the hand on the grip through 1.95.

### 6.4 Why the detach is at the contact, not at the release

Brief §7.4 detaches at the release. Anchoring at the bite (1.50) shows the same picture (the hand stays on the grip to 1.80) and makes "the mace head stays put" exact: attached, a 1° settle at the shoulder would move the head 0.08. Conflict 3.

### 6.5 The fallback (mace hidden)

If the detach cannot pass QA, the director hides the mace on the double for the whole scene and selects `variant = "palm"`: the same vault (the raised right arm is a fist), `BB_TOUCH_P` → `BB_FERAL_LAND_P` (the right palm slaps the sand at (0.970, 0.296, 54.515) in the same 4 frames), `BB_FERAL_SETTLE_P`, the same rise. Plants, roots, everything else are shared. Measured: 0 frames over 30°/frame (worst 26.6°), identical to the mace variant elsewhere. The two-steps-left set is kept (harmless without the mace).

## 7. Secondary motion and the final stance

Noise rows are 0.6–1.2° (cap 2°), each with a settling deadline ([Secondary motion with an explicit settling deadline](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Secondary%20motion%20with%20an%20explicit%20settling%20deadline.md)): the breath while looking up, the roar tremor (gone by 14.20 real) and the final breathing. None competes with a contact.

## 8. Owner-standard proofs and offline QA

**Crouches** (hip roll ≤ 20° whenever the root drops more than 0.6; QA-ANI-08). Every crouch drops the Root and tucks the thighs:

| Pose | Root drop (studs) | Hip roll R / L | Tuck R / L |
|---|---|---|---|
| `BB_FERAL_LAND` | 1.30 | 6 / 6 | 1.33 / 1.34 |
| `BB_FERAL_SETTLE` | 1.18 | 6 / 6 | 1.19 / 1.18 |
| `BB_FERAL_LAND_P` | 1.71 | 6 / 6 | 1.72 / 1.78 |
| `BB_SPRINT_SET` | 0.71 | 5 / 5 | 0.69 / 0.65 |
| `BB_PLANT2` | 0.94 | 6 / 6 | 0.95 / 0.95 |
| `BB_LOAD` | 1.42 | 6 / 6 | 1.25 / 1.30 |
| `BB_FERAL_LAND_PALM` | 1.77 | 6 / 6 | 1.84 / 1.85 |
| `BB_FERAL_SETTLE2` | 1.53 | 6 / 6 | 1.55 / 1.51 |

No pose splays a leg past 10°; no splits anywhere. The owner image (the front leg near-vertical, the other pitched forward, both tops buried in the torso) is the shape of `BB_SPRINT_SET`, `BB_LOAD` and both feral landings.

**Strikes** (phases in §4.5): K-05 4 strike frames with a 16° torso turn and a 20° chest drop; K-06 7 frames with a 40° torso turn and the other arm pulling back; the mace slam 4 frames with the torso pitching 34°; the roar snap 5 frames. Each has anticipation and a recovery into a planned state; he throws no kicks.

**Airborne legs.** No scissoring: the vault keeps both thighs tucked (80/96 → 86/100), the rise holds one knee up and one trailing as a single shape, the fall tucks both (55/70) and opens both. The legs alternate only while running, and there every foot has a plant.

**Offline QA** (`evalc2.py`, both variants, every real frame 0–18.00, pre-constraint):

| Measure | Result |
|---|---|
| Joint steps > 30°/frame (QA-ANI-01) | **0** (mace and palm) |
| Worst steps | 28.0° Right Shoulder at 1.45 (the slam); 26.6° Left at 9.067 (the clash reaction); 25.4° both shoulders at 13.317 (the roar snap) |
| Steps > 20°/frame | 35 (the slam, the jab reaction, the haymaker's 7 frames at 22.3°, the run's swing legs at 22.7°, the roar) |
| Root (HRP) rotation > 10°/frame | 0 (no spins to declare) |
| QA-ANI-19 slow window per τ-frame | 15.1° worst |
| K-05 / K-06 fist gaps at s_t = 1 | 0.001 / 0.000 (C3's nominal witnesses) |
| Mace vs body while held (0–1.50) | 0 samples within 0.12 |
| Free legs below the sand > 0.05 | 22 frames, all ≤ 0.12, all in the 2-frame plant release at a sprint toe-off |
| Plant/hand corrections the constraints must make | ≤ 0.25 at L1 and L2; sprint toe-offs ≤ 0.38; set front foot 0.40 at landing; K-08 palm 0.41 at the slap; K-11 0.73 while planted (no release) |

Plants were measured, not simulated; QA-ANI-05 runs on the real composer in Phase C.

## 9. Complete data (C7 schema with the brief §9.3 deltas)

Conventions this data relies on (⟂C7): `space = "arena"`; actor `beast` (mapped to the composer's internal `spider`); target witnesses `head`, `chest`, `fist_R` are C3's; `variant` tags (§6.2); key times after 8.75 real are written at real-frame τ (§1.5); the run clip's `from` is its `start`.

### 9.1 `poses` (Battle Beast part)

```lua
return {
    BB_VAULT = { Root = { 10, 0, 0 }, Neck = { 24, 0, 0 }, Right = { 125, 0, 40 }, Left = { 118, 0, -42 }, RLeg = { 80, 0, 8, 0, 0.7, 0 }, LLeg = { 96, 0, -8, 0, 0.8, 0 } },
    BB_VAULT_CREST = { Root = { 14, 0, 0 }, Neck = { 28, 0, 0 }, Right = { 110, 0, 58 }, Left = { 104, 0, -60 }, RLeg = { 86, 0, 8, 0, 0.75, 0 }, LLeg = { 100, 0, -8, 0, 0.85, 0 } },
    BB_DROP = { Root = { -2, 0, 0 }, Neck = { 8, 0, 0 }, Right = { 150, 0, 22 }, Left = { 50, 0, -70 }, RLeg = { 38, 0, 6, 0, 0.35, 0 }, LLeg = { 26, 0, -6, 0, 0.25, 0 } },
    BB_LAND_REACH = { Root = { -6, 0, 0 }, Neck = { 14, 0, 0 }, Right = { 158, 0, 16 }, Left = { 40, 0, -62 }, RLeg = { 16, 0, 5, 0, 0.1, 0 }, LLeg = { 24, 0, -5, 0, 0.12, 0 } },
    BB_TOUCH = { Root = { -8, 0, 0 }, Neck = { 20, 0, 0 }, Right = { 128, -8, 32 }, Left = { 20, 0, -58 }, RLeg = { 14, 0, 5, 0, 0.112, 0 }, LLeg = { 22, 0, -5, 0, 0.13, 0 } },
    BB_FERAL_LAND = { Root = { -42, 0, 0, 0, -1.1, 0 }, Neck = { 48, 0, 0 }, Right = { 90, -15, 55 }, Left = { -20, 0, -50 }, RLeg = { 23.75, 0, 6, 0, 1.329, 0 }, LLeg = { 31.81, 0, -6, 0, 1.335, 0 } },
    BB_FERAL_SETTLE = { Root = { -38, 0, 0, 0, -1, 0 }, Neck = { 40, -10, 0 }, Right = { 89, -15, 55 }, Left = { -18, 0, -44 }, RLeg = { 22.73, 0, 6, 0, 1.192, 0 }, LLeg = { 31.1, 0, -6, 0, 1.176, 0 } },
    BB_TOUCH_P = { Root = { -8, 0, 0 }, Neck = { 20, 0, 0 }, Right = { 112, 0, 8 }, Left = { 20, 0, -58 }, RLeg = { 14, 0, 5, 0, 0.112, 0 }, LLeg = { 22, 0, -5, 0, 0.13, 0 } },
    BB_FERAL_LAND_P = { Root = { -40, 0, 0, 0, -1.45, 0 }, Neck = { 48, 0, 0 }, Right = { 70, 0, 0, 0, -0.5, 0 }, Left = { -20, 0, -50 }, RLeg = { 14.34, 0, 6, 0, 1.723, 0 }, LLeg = { 21.83, 0, -6, 0, 1.777, 0 } },
    BB_FERAL_SETTLE_P = { Root = { -36, 0, 0, 0, -1.3, 0 }, Neck = { 40, -10, 0 }, Right = { 68, 0, 0, 0, -0.45, 0 }, Left = { -18, 0, -44 }, RLeg = { 14.92, 0, 6, 0, 1.536, 0 }, LLeg = { 22.82, 0, -6, 0, 1.559, 0 } },
    BB_RISE_L1 = { Root = { -8, 0, 0, 0, -0.12, 0 }, Neck = { 10, 0, 0 }, Right = { -8, 0, 8 }, Left = { 10, 0, -16 }, RLeg = { -0.91, 0, 6, 0, 0.259, 0 }, LLeg = { 7.23, 0, -6, 0, 0.212, 0 } },
    BB_LOOKUP = { Root = { 4, 0, 0, 0, -0.08, 0 }, Neck = { 30, 0, 0 }, Right = { -10, 0, 10 }, Left = { 6, 0, -18 }, RLeg = { -17.39, 0, 6, 0, 0.231, 0 }, LLeg = { -9.4, 0, -6, 0, 0.209, 0 } },
    BB_SET_STEP = { Root = { -16, 0, 0, 0, -0.3, 0 }, Neck = { 26, 0, 0 }, Right = { -16, 0, 10 }, Left = { 30, 0, -12 }, RLeg = { 1.42, 0, 5, 0, 0.416, 0 }, LLeg = { 42.11, 0, -5, 0, 0.363, 0 } },
    BB_SET_STEP2 = { Root = { -24, 0, 0, 0, -0.4, 0 }, Neck = { 30, 0, 0 }, Right = { -30, 0, 12 }, Left = { 44, 0, -10 }, RLeg = { 10.58, 0, 5, 0, 0.495, 0 }, LLeg = { 47.54, 0, -5, 0, 0.459, 0 } },
    BB_SPRINT_SET = { Root = { -34, 0, 0, 0, -0.6, 0 }, Neck = { 34, 0, 0 }, Right = { -45, 0, 14 }, Left = { 60, 0, -10 }, RLeg = { 19.73, 0, 5, 0, 0.685, 0 }, LLeg = { 56.78, 0, -5, 0, 0.651, 0 } },
    LIFT_L = { LLeg = { 26, 0, 0, 0, 0.32, 0 } },
    LIFT_R = { RLeg = { 26, 0, 0, 0, 0.32, 0 } },
    BB_RUN_R = { Root = { -18, 0, 0, 0, -0.25, 0 }, Neck = { 24, 0, 0 }, RLeg = { 38, 0, 4, 0, 0.65, 0 }, LLeg = { -38, 0, -4, 0, 0.95, 0 } },
    BB_RUN_R_OFF = { Root = { -18, 0, 0, 0, -0.25, 0 }, Neck = { 24, 0, 0 }, RLeg = { 14, 0, 4, 0, 0.75, 0 }, LLeg = { 30, 0, -4, 0, 1, 0 } },
    BB_RUN_L = { Root = { -18, 0, 0, 0, -0.25, 0 }, Neck = { 24, 0, 0 }, RLeg = { -38, 0, 4, 0, 0.95, 0 }, LLeg = { 38, 0, -4, 0, 0.65, 0 } },
    BB_RUN_L_OFF = { Root = { -18, 0, 0, 0, -0.25, 0 }, Neck = { 24, 0, 0 }, RLeg = { 30, 0, 4, 0, 1, 0 }, LLeg = { 14, 0, -4, 0, 0.75, 0 } },
    BB_DRIVE = { Root = { -30, 0, 0, 0, -0.45, 0 }, Neck = { 32, 0, 0 }, Right = { 30, 0, 12 }, Left = { -25, 0, -12 }, RLeg = { 45, 0, 4, 0, 0.45, 0 }, LLeg = { 44.71, 0, -4, 0, 0.508, 0 } },
    BB_LAUNCH_EXT = { Root = { 6, 0, 0 }, Neck = { 30, 0, 0 }, Right = { 120, 0, 22 }, Left = { 120, 0, -22 }, RLeg = { -18, 0, 4 }, LLeg = { -14, 0, -4 } },
    BB_BRAKE_IN = { Root = { -22, 0, 0, 0, -0.35, 0 }, Neck = { 28, 0, 0 }, Right = { 30, 0, 20 }, Left = { 20, 0, -20 }, RLeg = { 24, 0, 4, 0, 0.9, 0 }, LLeg = { -6, 0, -4, 0, 0.7, 0 } },
    BB_BRAKE = { Root = { -8, 0, 0, 0, -0.5, 0 }, Neck = { 30, 0, 0 }, Right = { 30, 0, 30 }, Left = { 30, 0, -30 }, RLeg = { 16.2, 0, 5, 0, 0.626, 0 }, LLeg = { -30, 0, -5, 0, 0.7, 0 } },
    BB_PLANT2 = { Root = { -16, 0, 0, 0, -0.8, 0 }, Neck = { 34, 0, 0 }, Right = { -10, 0, 24 }, Left = { -10, 0, -24 }, RLeg = { -0.24, 0, 6, 0, 0.948, 0 }, LLeg = { 3.89, 0, -6, 0, 0.95, 0 } },
    BB_LOAD = { Root = { -30, 0, 0, 0, -1.2, 0 }, Neck = { 40, 0, 0 }, Right = { -40, 0, 18 }, Left = { -40, 0, -18 }, RLeg = { -4.18, 0, 6, 0, 1.246, 0 }, LLeg = { -0.33, 0, -6, 0, 1.3, 0 } },
    BB_RISE = { Root = { 10, -10, 0 }, Neck = { 28, 10, 0 }, Right = { 60, 0, 35 }, Left = { 120, 0, -15 }, RLeg = { -12, 0, 6 }, LLeg = { 30, 0, -6, 0, 0.3, 0 } },
    BB_RISE_PUNCH = { Root = { 14, -25, 0 }, Neck = { 24, 22, 0 }, Right = { -70, 0, 42 }, Left = { 105, 0, -14 }, RLeg = { -24, 0, 8 }, LLeg = { 38, 0, -8, 0, 0.38, 0 } },
    BB_RISE_PUNCH_DEEP = { Root = { 16, -14, 0 }, Neck = { 22, 14, 0 }, Right = { -78, 0, 46 }, Left = { 88, 0, -20 }, RLeg = { -26, 0, 8 }, LLeg = { 42, 0, -8, 0, 0.42, 0 } },
    BB_CLASH_L = { Root = { -4, -30, 0 }, Neck = { 12, 28, 0 }, Right = { -62, 0, 48 }, Left = { 132, 0, 24 }, RLeg = { -22, 0, 8 }, LLeg = { 34, 0, -8, 0, 0.34, 0 } },
    BB_CLASH_RECOIL = { Root = { 2, -20, 0 }, Neck = { 14, 20, 0 }, Right = { -60, 0, 50 }, Left = { 96, 0, -26 }, RLeg = { -24, 0, 8 }, LLeg = { 38, 0, -8, 0, 0.38, 0 } },
    BB_HAYMAKER_LOAD = { Root = { -4, -6, 0 }, Neck = { 16, 8, 0 }, Right = { -40, 0, 58 }, Left = { 60, 0, -40 }, RLeg = { -26, 0, 8 }, LLeg = { 40, 0, -8, 0, 0.4, 0 } },
    BB_HAYMAKER = { Root = { -12, 34, 0 }, Neck = { 14, -26, 0 }, Right = { 112, 0, -6 }, Left = { 10, 0, -48 }, RLeg = { -30, 0, 8 }, LLeg = { 44, 0, -8, 0, 0.4, 0 } },
    BB_FOLLOW = { Root = { -16, 42, 0 }, Neck = { 10, -30, 0 }, Right = { 92, 0, -28 }, Left = { -4, 0, -54 }, RLeg = { -30, 0, 8 }, LLeg = { 46, 0, -8, 0, 0.42, 0 } },
    BB_RECOIL = { Root = { 14, 20, 0 }, Neck = { 4, -10, 0 }, Right = { 60, 0, 50 }, Left = { -30, 0, -60 }, RLeg = { -10, 0, 10 }, LLeg = { 40, 0, -10, 0, 0.4, 0 } },
    BB_FALL_TUCK = { Root = { -6, 0, 0 }, Neck = { -12, 0, 0 }, Right = { 40, 0, 55 }, Left = { 30, 0, -55 }, RLeg = { 55, 0, 8, 0, 0.5, 0 }, LLeg = { 70, 0, -8, 0, 0.6, 0 } },
    BB_FALL_REACH = { Root = { -6, 0, 0 }, Neck = { 10, 0, 0 }, Right = { 70, 0, 30 }, Left = { 30, 0, -60 }, RLeg = { 16, 0, 5, 0, 0.1, 0 }, LLeg = { 24, 0, -5, 0, 0.12, 0 } },
    BB_TOUCH2 = { Root = { -8, 0, 0 }, Neck = { 16, 0, 0 }, Right = { 70, 0, 30 }, Left = { 10, 0, -60 }, RLeg = { 14, 0, 5, 0, 0.112, 0 }, LLeg = { 22, 0, -5, 0, 0.13, 0 } },
    BB_FERAL_LAND_PALM = { Root = { -40, 0, 0, 0, -1.5, 0 }, Neck = { 46, 0, 0 }, Right = { 60, 0, 10, 0, -0.5, 0 }, Left = { -25, 0, -50 }, RLeg = { 21.08, 0, 6, 0, 1.839, 0 }, LLeg = { 29.1, 0, -6, 0, 1.849, 0 } },
    BB_FERAL_SETTLE2 = { Root = { -34, 0, 0, 0, -1.3, 0 }, Neck = { 34, -14, 0 }, Right = { 58, 0, 10, 0, -0.45, 0 }, Left = { -18, 0, -44 }, RLeg = { 21.91, 0, 6, 0, 1.545, 0 }, LLeg = { 30.52, 0, -6, 0, 1.507, 0 } },
    BB_RISE_L2 = { Root = { -16, 0, 0, 0, -0.35, 0 }, Neck = { 14, 0, 0 }, Right = { 16, 0, 16 }, Left = { 8, 0, -18 }, RLeg = { 16.97, 0, 6, 0, 0.43, 0 }, LLeg = { 24.58, 0, -6, 0, 0.474, 0 } },
    BB_STAND_L2 = { Root = { -14, 0, 0, 0, -0.3, 0 }, Neck = { 8, 0, 0 }, Right = { 10, 0, 12 }, Left = { 6, 0, -14 }, RLeg = { 14.75, 0, 6, 0, 0.382, 0 }, LLeg = { 22.4, 0, -6, 0, 0.427, 0 } },
    BB_STALK_L1 = { Root = { -16, 6, 0, 0, -0.35, 0 }, Neck = { 20, -6, 0 }, Right = { 18, 0, 14 }, Left = { -14, 0, -14 }, RLeg = { -7.32, 0, 6, 0, 0.455, 0 }, LLeg = { 52.18, 0, -6, 0, 0.3, 0 } },
    BB_PUSH_R1 = { Root = { -16, 6, 0, 0, -0.35, 0 }, Neck = { 20, -6, 0 }, Right = { 18, 0, 14 }, Left = { -14, 0, -14 }, RLeg = { -12.28, 0, 6, 0, 0.414, 0 }, LLeg = { 45.71, 0, -6, 0, 0.384, 0 } },
    BB_STALK_R1 = { Root = { -16, -6, 0, 0, -0.35, 0 }, Neck = { 20, 6, 0 }, Right = { -14, 0, 14 }, Left = { 18, 0, -14 }, RLeg = { 52.18, 0, 6, 0, 0.3, 0 }, LLeg = { 3.61, 0, -6, 0, 0.487, 0 } },
    BB_PUSH_L1 = { Root = { -16, -6, 0, 0, -0.35, 0 }, Neck = { 20, 6, 0 }, Right = { -14, 0, 14 }, Left = { 18, 0, -14 }, RLeg = { 41.29, 0, 6, 0, 0.427, 0 }, LLeg = { -4.99, 0, -6, 0, 0.469, 0 } },
    BB_STALK_L2 = { Root = { -16, 6, 0, 0, -0.35, 0 }, Neck = { 20, -6, 0 }, Right = { 18, 0, 14 }, Left = { -14, 0, -14 }, RLeg = { 1.15, 0, 6, 0, 0.487, 0 }, LLeg = { 50.49, 0, -6, 0, 0.324, 0 } },
    BB_PUSH_R2 = { Root = { -16, 6, 0, 0, -0.35, 0 }, Neck = { 20, -6, 0 }, Right = { 18, 0, 14 }, Left = { -14, 0, -14 }, RLeg = { -1.8, 0, 6, 0, 0.482, 0 }, LLeg = { 46.63, 0, -6, 0, 0.374, 0 } },
    BB_STAND_RIM = { Root = { -4, 0, 0, 0, -0.08, 0 }, Neck = { -16, 0, 0 }, Right = { 6, 0, 12 }, Left = { 6, 0, -12 }, RLeg = { 12.6, 0, 8, 0, 0.249, 0 }, LLeg = { 0.78, 0, -8, 0, 0.223, 0 } },
    BB_INHALE = { Root = { 6, 0, 0, 0, -0.15, 0 }, Neck = { -8, 0, 0 }, Right = { 14, 0, 26 }, Left = { 14, 0, -26 }, RLeg = { -0.93, 0, 8, 0, 0.302, 0 }, LLeg = { -12.77, 0, -8, 0, 0.31, 0 } },
    BB_ROAR = { Root = { 18, 0, 0, 0, -0.45, 0 }, Neck = { 40, 0, 0 }, Right = { -38, 0, 30 }, Left = { -38, 0, -30 }, RLeg = { -14.35, 0, 10, 0, 0.601, 0 }, LLeg = { -25.99, 0, -10, 0, 0.624, 0 } },
    BB_ROAR_PEAK = { Root = { 22, 0, 0, 0, -0.5, 0 }, Neck = { 46, 0, 0 }, Right = { -46, 0, 34 }, Left = { -46, 0, -34 }, RLeg = { -18.64, 0, 10, 0, 0.643, 0 }, LLeg = { -30.21, 0, -10, 0, 0.669, 0 } },
    BB_ROAR_END = { Root = { 8, 0, 0, 0, -0.25, 0 }, Neck = { 14, 0, 0 }, Right = { -12, 0, 22 }, Left = { -12, 0, -22 }, RLeg = { -3.23, 0, 8, 0, 0.398, 0 }, LLeg = { -15.05, 0, -8, 0, 0.409, 0 } },
    BB_NOD = { Root = { -6, 0, 0, 0, -0.1, 0 }, Neck = { -30, 0, 0 }, Right = { 6, 0, 12 }, Left = { 6, 0, -12 }, RLeg = { 15.28, 0, 8, 0, 0.269, 0 }, LLeg = { 3.5, 0, -8, 0, 0.235, 0 } },
    BB_SUN = { Root = { -2, 20, 0, 0, -0.08, 0 }, Neck = { 24, 45, 0 }, Right = { 4, 0, 12 }, Left = { 8, 0, -12 }, RLeg = { 2.55, 0, 8, 0, 0.208, 0 }, LLeg = { 5.86, 0, -8, 0, 0.225, 0 } },
}
```

### 9.2 `actors.beast`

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
    fist_R = { "Right Arm", { 0, -1, 0 } },
    fist_L = { "Left Arm", { 0, -1, 0 } },
    chest = { "Torso", { 0, 0.4, -0.5 } },
    back = { "Torso", { 0, 0.4, 0.5 } },
    head = { "Head", { 0, 0, 0 } },
    chin = { "Head", { 0, -0.5, -0.4 } },
    maceGrip = { "Right Arm", { 0, -0.8136, -0.017 } },
    maceHead = { "Right Arm", { 0, -2.001, 1.398 } },
    maceTip = { "Right Arm", { 0, -2.219, 1.658 } },
  },
  root = {
    -- B0-B1 the vault: P0 at 0.30, over the arcade at 0.50
    { kind = "ballistic", space = "arena", t0 = 0, t1 = 1.4333, p0 = { -0.8, 31.693, 98.999 }, v0 = { 0, 23.357, -30 }, g = { 0, -60, 0 }, rot0 = { 0, -20, 0 }, spin = { axis = { 1, 0, 0 }, turns = 0.0556, ease = "smooth3" }, orient = "spin" },
    -- K-01 landing: 0.6 of follow-through over the planted feet
    { kind = "keys", space = "arena", t0 = 1.4333, t1 = 1.5, impulse = true, keys = {
      { 1.4333, "auto", 0, 0, 0 }, { 1.5, { -0.8, 3.54, 55.4 }, 0, 0, 0, "out" }
    } },
    -- rise, look up, two steps left-forward into the set (clear of the planted mace)
    { kind = "keys", space = "arena", t0 = 1.5, t1 = 3.4, keys = {
      { 1.5, { -0.8, 3.54, 55.4 }, 0, 0, 0 }, { 2.72, { -0.8, 3.54, 55.4 }, 0, 0, 0, "hold" }, { 2.95, { -1.05, 3.54, 55.1 }, 0, 0, 0, "smooth" },
      { 3.2, { -1.7, 3.54, 54.95 }, 0, 0, 0, "smooth" }, { 3.4, { -1.7, 3.54, 54.95 }, 0, 0, 0, "hold" }
    } },
    -- K-03 sprint, K-04 brake and load
    { kind = "keys", space = "arena", t0 = 3.4, t1 = 6.2, keys = {
      { 3.4, { -1.7, 3.54, 54.95 }, 0, 0, 0 }, { 3.45, { -1.7, 3.54, 54.875 }, 0, 0, 0 }, { 3.5, { -1.7, 3.54, 54.666 }, 0, 0, 0 },
      { 3.55, { -1.7, 3.54, 54.332 }, 0, 0, 0 }, { 3.6, { -1.7, 3.54, 53.884 }, 0, 0, 0 }, { 3.65, { -1.7, 3.54, 53.33 }, 0, 0, 0 },
      { 3.7, { -1.7, 3.54, 52.681 }, -0.3, 0, 0 }, { 3.75, { -1.665, 3.54, 51.945 }, -8.7, 0, 0 }, { 3.8, { -1.506, 3.54, 51.133 }, -15.8, 0, 0 },
      { 3.85, { -1.231, 3.54, 50.254 }, -20.1, 0, 0 }, { 3.9, { -0.877, 3.54, 49.318 }, -21.4, 0, 0 }, { 3.95, { -0.5, 3.54, 48.334 }, -19.1, 0, 0 },
      { 4, { -0.18, 3.54, 47.312 }, -12.4, 0, 0 }, { 4.05, { -0.008, 3.54, 46.262 }, -1.1, 0, 0 }, { 4.1, { 0, 3.54, 45.193 }, 0, 0, 0 },
      { 4.15, { 0, 3.54, 44.114 }, 0, 0, 0 }, { 4.2, { 0, 3.54, 43.034 }, 0, 0, 0 }, { 4.25, { 0, 3.54, 41.954 }, 0, 0, 0 },
      { 4.3, { 0, 3.54, 40.874 }, 0, 0, 0 }, { 4.35, { 0, 3.54, 39.794 }, 0, 0, 0 }, { 4.4, { 0, 3.54, 38.714 }, 0, 0, 0 },
      { 4.45, { 0, 3.54, 37.67 }, 0, 0, 0 }, { 4.5, { 0, 3.54, 36.59 }, 0, 0, 0 }, { 4.55, { 0, 3.54, 35.51 }, 0, 0, 0 },
      { 4.6, { 0, 3.54, 34.43 }, 0, 0, 0 }, { 4.65, { 0, 3.54, 33.35 }, 0, 0, 0 }, { 4.7, { 0, 3.54, 32.27 }, 0, 0, 0 },
      { 4.75, { 0, 3.54, 31.19 }, 0, 0, 0 }, { 4.8, { 0, 3.54, 30.11 }, 0, 0, 0 }, { 4.85, { 0, 3.54, 29.03 }, 0, 0, 0 },
      { 4.9, { 0, 3.54, 27.95 }, 0, 0, 0 }, { 4.95, { 0, 3.54, 26.87 }, 0, 0, 0 }, { 5, { 0, 3.54, 25.793 }, 0, 0, 0 },
      { 5.05, { 0, 3.54, 24.735 }, 0, 0, 0 }, { 5.1, { 0, 3.54, 23.711 }, 0, 0, 0 }, { 5.15, { 0, 3.54, 22.737 }, 0, 0, 0 },
      { 5.2, { 0, 3.54, 21.822 }, 0, 0, 0 }, { 5.25, { 0, 3.54, 20.978 }, 0, 0, 0 }, { 5.3, { 0, 3.54, 20.21 }, -0.1, 0, 0 },
      { 5.35, { 0.019, 3.54, 19.524 }, -5, 0, 0 }, { 5.4, { 0.08, 3.54, 18.921 }, -6.8, 0, 0 }, { 5.45, { 0.141, 3.54, 18.403 }, -6, 0, 0 },
      { 5.5, { 0.182, 3.54, 17.965 }, -3.6, 0, 0 }, { 5.55, { 0.199, 3.54, 17.605 }, -0.5, 0, 0 }, { 5.6, { 0.2, 3.54, 17.314 }, 0, 0, 0 },
      { 5.65, { 0.2, 3.54, 17.084 }, 0, 0, 0 }, { 5.7, { 0.2, 3.54, 16.902 }, 0, 0, 0 }, { 5.75, { 0.2, 3.54, 16.756 }, 0, 0, 0 },
      { 5.8, { 0.2, 3.54, 16.627 }, 0, 0, 0 }, { 5.85, { 0.2, 3.54, 16.506 }, 0, 0, 0 }, { 5.9, { 0.2, 3.54, 16.401 }, 0, 0, 0 },
      { 5.95, { 0.2, 3.54, 16.323 }, 0, 0, 0 }, { 6, { 0.2, 3.54, 16.276 }, 0, 0, 0 }, { 6.05, { 0.2, 3.54, 16.256 }, 0, 0, 0 },
      { 6.1, { 0.2, 3.54, 16.252 }, 0, 0, 0 }, { 6.2, { 0.2, 3.572, 16.132 }, 0, -16, 0, "in" }
    } },
    -- launch L -> K (slow motion lives in tau)
    { kind = "ballistic", space = "arena", t0 = 6.2, t1 = 7.0875, impulse = true, p0 = "auto", v0 = { -0.028, 52.223, -16.128 }, g = { 0, -60, 0 }, rot0 = { 0, -16, 0 }, spin = { axis = { 1, 0, 0 }, turns = 0.0444, ease = "smooth3" }, orient = "spin" },
    -- K-05 clash stops him; he drives into the haymaker
    { kind = "keys", space = "arena", t0 = 7.0875, t1 = 7.3375, impulse = true, keys = {
      { 7.0875, "auto", 0, 0, 0 }, { 7.3375, { 0.333, 25.576, 1.095 }, 0, -10, 0, "smooth" }
    } },
    -- K-06 recoil: thrown up and back by the blow
    { kind = "ballistic", space = "arena", t0 = 7.3375, t1 = 7.8, impulse = true, p0 = "auto", v0 = { 0.5, 23.473, -10.084 }, g = { 0, -60, 0 }, rot0 = { 0, -10, 0 }, spin = { axis = { 1, 0, 0 }, turns = 0.0694, ease = "out" }, orient = "spin" },
    -- the fall to L2, squaring up
    { kind = "ballistic", space = "arena", t0 = 7.8, t1 = 8.6708, p0 = { 0.5646, 30.0151, -3.5685 }, v0 = { 0.5, -4.2771, -10.084 }, g = { 0, -60, 0 }, rot0 = "auto", spin = { axis = { 1, 0, 0 }, turns = -0.0417, ease = "smooth3" }, orient = "spin" },
    -- K-08 landing, the stalk to the rim, the roar, the final stance
    { kind = "keys", space = "arena", t0 = 8.6708, t1 = 16, impulse = true, keys = {
      { 8.6708, "auto", 0, 0, 0 }, { 8.7375, { 1, 3.54, -12.6 }, 0, 0, 0, "out" }, { 9.6208, { 1, 3.54, -12.6 }, 0, 0, 0, "hold" },
      { 9.9208, { 0.85, 3.54, -13.5 }, 0, 0, 0, "smooth" }, { 10.1208, { 0.8, 3.54, -13.7 }, 0, 0, 0, "smooth" }, { 10.4208, { 0.75, 3.54, -15.2 }, 0, 0, 0, "smooth" },
      { 10.6208, { 0.72, 3.54, -15.55 }, 0, 0, 0, "smooth" }, { 10.9208, { 0.62, 3.54, -17 }, 0, 0, 0, "smooth" }, { 10.9458, { 0.62, 3.54, -17.12 }, 0, 0, 0, "smooth" },
      { 11.0708, { 0.62, 3.54, -18.25 }, 0, 0, 0, "out" }, { 16, { 0.62, 3.54, -18.25 }, 0, 0, 0, "hold" }
    } },
  },
  body = {
    -- B1 vault (common)
    { kind = "keys", t0 = 0, t1 = 1.4, blendIn = 0, blendOut = 0, mask = "full", keys = {
      { 0, pose = "BB_VAULT" }, { 0.3, pose = "BB_VAULT", ease = "hold" }, { 0.55, pose = "BB_VAULT_CREST", ease = "smooth" },
      { 1, pose = "BB_DROP", ease = "smooth" }, { 1.35, pose = "BB_LAND_REACH", ease = "smooth" }, { 1.4, pose = "BB_LAND_REACH", ease = "hold" }
    } },
    -- K-01 mace three-point
    { kind = "keys", t0 = 1.35, t1 = 2.15, blendIn = 0.05, blendOut = 0, mask = "full", variant = "mace", keys = {
      { 1.35, pose = "BB_LAND_REACH" }, { 1.4333, pose = "BB_TOUCH", ease = "linear" }, { 1.5, pose = "BB_FERAL_LAND", ease = "out" },
      { 1.55, pose = "BB_FERAL_LAND", ease = "hold" }, { 1.75, pose = "BB_FERAL_SETTLE", ease = "smooth" }, { 2.1, pose = "BB_RISE_L1", ease = "smooth" }
    } },
    -- K-01 fallback palm three-point
    { kind = "keys", t0 = 1.35, t1 = 2.15, blendIn = 0.05, blendOut = 0, mask = "full", variant = "palm", keys = {
      { 1.35, pose = "BB_LAND_REACH" }, { 1.4333, pose = "BB_TOUCH_P", ease = "linear" }, { 1.5, pose = "BB_FERAL_LAND_P", ease = "out" },
      { 1.55, pose = "BB_FERAL_LAND_P", ease = "hold" }, { 1.75, pose = "BB_FERAL_SETTLE_P", ease = "smooth" }, { 2.1, pose = "BB_RISE_L1", ease = "smooth" }
    } },
    -- B1-B2 rise, look up, two steps into the set
    { kind = "keys", t0 = 2.1, t1 = 3.45, blendIn = 0.05, blendOut = 0, mask = "full", keys = {
      { 2.1, pose = "BB_RISE_L1" }, { 2.25, pose = "BB_LOOKUP", ease = "out" }, { 2.72, pose = "BB_LOOKUP", ease = "hold" },
      { 2.95, pose = "BB_SET_STEP", ease = "smooth" }, { 3.2, pose = "BB_SET_STEP2", ease = "smooth" }, { 3.35, pose = "BB_SPRINT_SET", ease = "smooth" },
      { 3.4, pose = "BB_SPRINT_SET", ease = "hold" }
    } },
    -- B2 step lifts
    { kind = "keys", t0 = 2.72, t1 = 3.2, blendIn = 0, blendOut = 0, mask = { "LLeg", "RLeg" }, mode = "additive", keys = {
      { 2.72, pose = {  } }, { 2.835, pose = "LIFT_L", ease = "out" }, { 2.95, pose = {  }, ease = "in2" },
      { 3.075, pose = "LIFT_R", ease = "out" }, { 3.2, pose = {  }, ease = "in2" }
    } },
    -- B3 drive out of the set
    { kind = "keys", t0 = 3.4, t1 = 3.62, blendIn = 0, blendOut = 0, mask = "full", keys = {
      { 3.4, pose = "BB_SPRINT_SET" }, { 3.5167, pose = "BB_DRIVE", ease = "smooth3" }, { 3.55, pose = "BB_DRIVE", ease = "hold" }
    } },
    -- B3 sprint arms and torso
    { kind = "clip", src = "LocoPack322/Run", t0 = 3.5, t1 = 5.4667, from = 0.6, speed = 1.3333, loop = true, blendIn = 0.1, blendOut = 0, mask = { "Root", "Neck", "Right", "Left" } },
    -- B3 sprint legs (plants own the stance)
    { kind = "keys", t0 = 3.55, t1 = 5.4667, blendIn = 0.07, blendOut = 0, mask = "lower", keys = {
      { 3.55, pose = "BB_RUN_R" }, { 3.6167, pose = "BB_RUN_R_OFF", ease = "linear" }, { 3.8, pose = "BB_RUN_L", ease = "smooth" },
      { 3.85, pose = "BB_RUN_L_OFF", ease = "linear" }, { 4.05, pose = "BB_RUN_R", ease = "smooth" }, { 4.1, pose = "BB_RUN_R_OFF", ease = "linear" },
      { 4.3, pose = "BB_RUN_L", ease = "smooth" }, { 4.35, pose = "BB_RUN_L_OFF", ease = "linear" }, { 4.55, pose = "BB_RUN_R", ease = "smooth" },
      { 4.6, pose = "BB_RUN_R_OFF", ease = "linear" }, { 4.8, pose = "BB_RUN_L", ease = "smooth" }, { 4.85, pose = "BB_RUN_L_OFF", ease = "linear" },
      { 5.05, pose = "BB_RUN_R", ease = "smooth" }, { 5.1, pose = "BB_RUN_R_OFF", ease = "linear" }, { 5.3, pose = "BB_RUN_L", ease = "smooth" },
      { 5.3667, pose = "BB_RUN_L_OFF", ease = "linear" }
    } },
    -- B3 brute carriage: heavier lean
    { kind = "keys", t0 = 3.55, t1 = 5.4, blendIn = 0.15, blendOut = 0.15, mask = { "Root" }, mode = "additive", keys = {
      { 3.55, pose = { Root = { -8, 0, 0, 0, -0.2, 0 } } }, { 5.4, pose = { Root = { -8, 0, 0, 0, -0.2, 0 } }, ease = "hold" }
    } },
    -- B3 brake, load (K-04), launch
    { kind = "keys", t0 = 5.3667, t1 = 6.25, blendIn = 0.1, blendOut = 0, mask = "full", keys = {
      { 5.3667, pose = "BB_BRAKE_IN" }, { 5.52, pose = "BB_BRAKE", ease = "smooth" }, { 5.72, pose = "BB_PLANT2", ease = "smooth" },
      { 5.85, pose = "BB_LOAD", ease = "smooth" }, { 6, pose = "BB_LOAD", ease = "hold" }, { 6.2, pose = "BB_LAUNCH_EXT", ease = "linear" }
    } },
    -- B4-B5 rise, splash, K-05, K-06, follow-through
    { kind = "keys", t0 = 6.2, t1 = 7.6, blendIn = 0, blendOut = 0, mask = "full", interp = "squad", keys = {
      { 6.2, pose = "BB_LAUNCH_EXT" }, { 6.4, pose = "BB_RISE", ease = "smooth" }, { 6.6667, pose = "BB_RISE_PUNCH", ease = "smooth" },
      { 6.8, pose = "BB_RISE_PUNCH_DEEP", ease = "smooth" }, { 7.0208, pose = "BB_RISE_PUNCH_DEEP", ease = "hold" }, { 7.0875, pose = "BB_CLASH_L", ease = "linear" },
      { 7.1542, pose = "BB_CLASH_RECOIL", ease = "out2" }, { 7.2208, pose = "BB_HAYMAKER_LOAD", ease = "smooth" }, { 7.3375, pose = "BB_HAYMAKER", ease = "linear" },
      { 7.4208, pose = "BB_FOLLOW", ease = "out" }, { 7.55, pose = "BB_RECOIL", ease = "smooth" }
    } },
    -- B6-B7 recoil, fall, K-08 landing
    { kind = "keys", t0 = 7.55, t1 = 8.8, blendIn = 0.05, blendOut = 0, mask = "full", keys = {
      { 7.55, pose = "BB_RECOIL" }, { 7.95, pose = "BB_FALL_TUCK", ease = "smooth" }, { 8.5, pose = "BB_FALL_REACH", ease = "smooth" },
      { 8.6708, pose = "BB_TOUCH2", ease = "smooth" }, { 8.7375, pose = "BB_FERAL_LAND_PALM", ease = "out" }, { 8.8, pose = "BB_FERAL_LAND_PALM", ease = "hold" }
    } },
    -- B7 settle and rise
    { kind = "keys", t0 = 8.75, t1 = 9.8, blendIn = 0.05, blendOut = 0, mask = "full", keys = {
      { 8.75, pose = "BB_FERAL_LAND_PALM" }, { 8.7875, pose = "BB_FERAL_LAND_PALM", ease = "hold" }, { 9.05, pose = "BB_FERAL_SETTLE2", ease = "smooth" },
      { 9.1708, pose = "BB_FERAL_SETTLE2", ease = "hold" }, { 9.45, pose = "BB_RISE_L2", ease = "smooth" }, { 9.7208, pose = "BB_STAND_L2", ease = "smooth" }
    } },
    -- B8 the stalk: three planted steps and the stop
    { kind = "keys", t0 = 9.6, t1 = 11.1, blendIn = 0.05, blendOut = 0, mask = "full", keys = {
      { 9.6208, pose = "BB_STAND_L2" }, { 9.9208, pose = "BB_STALK_L1", ease = "smooth" }, { 10.1208, pose = "BB_PUSH_R1", ease = "smooth" },
      { 10.4208, pose = "BB_STALK_R1", ease = "smooth" }, { 10.6208, pose = "BB_PUSH_L1", ease = "smooth" }, { 10.9208, pose = "BB_STALK_L2", ease = "smooth" },
      { 10.9458, pose = "BB_PUSH_R2", ease = "linear" }, { 11.0708, pose = "BB_STAND_RIM", ease = "smooth" }
    } },
    -- B8 step lifts
    { kind = "keys", t0 = 9.6208, t1 = 11.0708, blendIn = 0, blendOut = 0, mask = { "LLeg", "RLeg" }, mode = "additive", keys = {
      { 9.6208, pose = {  } }, { 9.7708, pose = "LIFT_L", ease = "out" }, { 9.9208, pose = {  }, ease = "in2" },
      { 10.1208, pose = {  }, ease = "hold" }, { 10.2708, pose = "LIFT_R", ease = "out" }, { 10.4208, pose = {  }, ease = "in2" },
      { 10.6208, pose = {  }, ease = "hold" }, { 10.7708, pose = "LIFT_L", ease = "out" }, { 10.9208, pose = {  }, ease = "in2" },
      { 10.9458, pose = {  }, ease = "hold" }, { 11.0083, pose = { RLeg = { 14, 0, 0, 0, 0.2, 0 } }, ease = "out" }, { 11.0708, pose = {  }, ease = "in2" }
    } },
    -- B8 inhale, roar, settle; B9 final stance
    { kind = "keys", t0 = 11.0458, t1 = 16, blendIn = 0.025, blendOut = 0, mask = "full", keys = {
      { 11.0708, pose = "BB_STAND_RIM" }, { 11.2208, pose = "BB_INHALE", ease = "smooth" }, { 11.2708, pose = "BB_INHALE", ease = "hold" },
      { 11.3542, pose = "BB_ROAR", ease = "out" }, { 11.75, pose = "BB_ROAR_PEAK", ease = "smooth" }, { 12.1708, pose = "BB_ROAR_PEAK", ease = "hold" },
      { 12.4, pose = "BB_ROAR_END", ease = "smooth" }, { 12.5708, pose = "BB_STAND_RIM", ease = "smooth" }, { 13.55, pose = "BB_STAND_RIM", ease = "hold" },
      { 13.75, pose = "BB_NOD", ease = "smooth" }, { 13.95, pose = "BB_STAND_RIM", ease = "smooth" }, { 14.15, pose = "BB_STAND_RIM", ease = "hold" },
      { 14.75, pose = "BB_SUN", ease = "smooth" }, { 16, pose = "BB_SUN", ease = "hold" }
    } },
    -- roar effort tremor (noise rows carry at most three joints: 27 phases)
    { kind = "noise", t0 = 11.3542, t1 = 12.1708, blendIn = 0.08, blendOut = 0.15, joints = { "Root", "Right", "Left" }, amp = 1.2, hz = 7, seed = 31 },
    -- roar: the head shakes with the sound
    { kind = "noise", t0 = 11.3542, t1 = 12.1708, blendIn = 0.08, blendOut = 0.15, joints = { "Neck" }, amp = 1, hz = 5, seed = 37 },
    -- breathing
    { kind = "noise", t0 = 12.45, t1 = 16, blendIn = 0.3, blendOut = 0, joints = { "Root" }, amp = 0.8, hz = 0.35, seed = 43 },
    -- breath while looking up
    { kind = "noise", t0 = 2.25, t1 = 2.7, blendIn = 0.1, blendOut = 0.1, joints = { "Root" }, amp = 0.6, hz = 0.5, seed = 17 },
  },
  cons = {
    -- K-01/K-02a right sole at L1
    { kind = "plant", foot = "RLeg", witness = "sole", space = "arena", at = { -0.002, 0.243, 55.895 }, t0 = 1.4333, t1 = 2.95, blendIn = 0.0167, blendOut = 0.0333 },
    -- K-01/K-02a left sole at L1
    { kind = "plant", foot = "LLeg", witness = "sole", space = "arena", at = { -1.598, 0.165, 55.562 }, t0 = 1.4333, t1 = 2.72, blendIn = 0.0167, blendOut = 0.05 },
    -- K-01 the fist on the planted mace grip; release 1.80
    { kind = "hand", hand = "Right", at = { space = "arena", pos = { 2.107, 1.981, 54.92 } }, t0 = 1.4833, t1 = 1.8667, weightKeys = { { 1.4833, 0 }, { 1.5, 1 }, { 1.8, 1 }, { 1.8667, 0 } }, variant = "mace" },
    -- K-01 fallback: right palm on the sand
    { kind = "hand", hand = "Right", at = { space = "arena", pos = { 0.97, 0.296, 54.515 } }, t0 = 1.4833, t1 = 1.9, weightKeys = { { 1.4833, 0 }, { 1.5, 1 }, { 1.8, 1 }, { 1.9, 0 } }, variant = "palm" },
    -- headSnap 2.25: the head finds the rival first
    { kind = "look", at = { actor = "target", witness = "head" }, t0 = 2.22, t1 = 2.75, lead = 0, maxYaw = 40, maxPitch = 45, rootShare = 0, blendIn = 0.05, blendOut = 0.1 },
    -- set: right (push) foot
    { kind = "plant", foot = "RLeg", witness = "sole", space = "arena", at = { -1, 0.187, 55.75 }, t0 = 3.2, t1 = 3.4, blendIn = 0.05, blendOut = 0.0167 },
    -- set: left foot forward; toe-off 3.52 as the drive leans past it
    { kind = "plant", foot = "LLeg", witness = "sole", space = "arena", at = { -2.25, 0.306, 54.25 }, t0 = 2.95, t1 = 3.5167, blendIn = 0.05, blendOut = 0.0333 },
    -- K-03 sprint stance
    { kind = "plant", foot = "RLeg", witness = "sole", space = "arena", at = "auto", t0 = 3.55, t1 = 3.6167, blendIn = 0.0167, blendOut = 0.0333 },
    -- K-03 sprint stance
    { kind = "plant", foot = "LLeg", witness = "sole", space = "arena", at = "auto", t0 = 3.8, t1 = 3.85, blendIn = 0.0167, blendOut = 0.0333 },
    -- K-03 sprint stance
    { kind = "plant", foot = "RLeg", witness = "sole", space = "arena", at = "auto", t0 = 4.05, t1 = 4.1, blendIn = 0.0167, blendOut = 0.0333 },
    -- K-03 sprint stance
    { kind = "plant", foot = "LLeg", witness = "sole", space = "arena", at = "auto", t0 = 4.3, t1 = 4.35, blendIn = 0.0167, blendOut = 0.0333 },
    -- K-03 sprint stance
    { kind = "plant", foot = "RLeg", witness = "sole", space = "arena", at = "auto", t0 = 4.55, t1 = 4.6, blendIn = 0.0167, blendOut = 0.0333 },
    -- K-03 sprint stance
    { kind = "plant", foot = "LLeg", witness = "sole", space = "arena", at = "auto", t0 = 4.8, t1 = 4.85, blendIn = 0.0167, blendOut = 0.0333 },
    -- K-03 sprint stance
    { kind = "plant", foot = "RLeg", witness = "sole", space = "arena", at = "auto", t0 = 5.05, t1 = 5.1, blendIn = 0.0167, blendOut = 0.0333 },
    -- K-03 sprint stance
    { kind = "plant", foot = "LLeg", witness = "sole", space = "arena", at = "auto", t0 = 5.3, t1 = 5.3667, blendIn = 0.0167, blendOut = 0.0333 },
    -- K-04 brake step, then the load
    { kind = "plant", foot = "RLeg", witness = "sole", space = "arena", at = { 0.956, 0.12, 17.531 }, t0 = 5.52, t1 = 6.1167, blendIn = 0.0167, blendOut = 0 },
    -- K-04 load
    { kind = "plant", foot = "LLeg", witness = "sole", space = "arena", at = { -0.556, 0.12, 17.362 }, t0 = 5.72, t1 = 6.1167, blendIn = 0.0167, blendOut = 0 },
    -- K-04 toe-off
    { kind = "plant", foot = "RLeg", witness = "toe_R", space = "arena", at = { 0.956, 0, 16.941 }, t0 = 6.1167, t1 = 6.2, blendIn = 0, blendOut = 0.0167 },
    -- K-04 toe-off
    { kind = "plant", foot = "LLeg", witness = "toe_L", space = "arena", at = { -0.556, 0, 16.772 }, t0 = 6.1167, t1 = 6.2, blendIn = 0, blendOut = 0.0167 },
    -- eyes on the diving rival
    { kind = "look", at = { actor = "target", witness = "head" }, t0 = 3.4, t1 = 6.15, lead = 4, maxYaw = 40, maxPitch = 45, rootShare = 0, blendIn = 0.15, blendOut = 0.1 },
    -- the rise: eyes on the rival
    { kind = "look", at = { actor = "target", witness = "head" }, t0 = 6.2, t1 = 7.03, lead = 2, maxYaw = 50, maxPitch = 45, rootShare = 0, blendIn = 0.1, blendOut = 0.06 },
    -- K-05 fist to fist at K (C3 owns the witness)
    { kind = "strike", limb = "Left", witness = "fist_L", at = { actor = "target", witness = "fist_R" }, t = 7.0875, window = 0.1, hold = 0, t0 = 6.99, t1 = 7.16 },
    -- K-06 DamageAt (C3 owns the witness)
    { kind = "strike", limb = "Right", witness = "fist_R", at = { actor = "target", witness = "chest" }, t = 7.3375, window = 0.12, hold = 0, t0 = 7.22, t1 = 7.43 },
    -- watches the rival fall
    { kind = "look", at = { actor = "target", witness = "chest" }, t0 = 7.4, t1 = 8.45, lead = 3, maxYaw = 50, maxPitch = 55, rootShare = 0, blendIn = 0.1, blendOut = 0.1 },
    -- K-08 right sole at L2
    { kind = "plant", foot = "RLeg", witness = "sole", space = "arena", at = { 1.798, 0.25, -12.455 }, t0 = 8.6708, t1 = 10.1208, blendIn = 0.0167, blendOut = 0.05 },
    -- K-08 left sole at L2
    { kind = "plant", foot = "LLeg", witness = "sole", space = "arena", at = { 0.202, 0.172, -12.788 }, t0 = 8.6708, t1 = 9.6208, blendIn = 0.0167, blendOut = 0.05 },
    -- K-08 right palm on the sand
    { kind = "hand", hand = "Right", at = { space = "arena", pos = { 3.068, 0.228, -13.161 } }, t0 = 8.7042, t1 = 9.25, weightKeys = { { 8.7042, 0 }, { 8.7375, 1 }, { 9.15, 1 }, { 9.25, 0 } } },
    -- K-09
    { kind = "plant", foot = "LLeg", witness = "sole", space = "arena", at = "auto", t0 = 9.9208, t1 = 10.6208, blendIn = 0.05, blendOut = 0.05 },
    -- K-10
    { kind = "plant", foot = "RLeg", witness = "sole", space = "arena", at = "auto", t0 = 10.4208, t1 = 10.9458, blendIn = 0.05, blendOut = 0.05 },
    -- K-11, then K-12
    { kind = "plant", foot = "LLeg", witness = "sole", space = "arena", at = "auto", t0 = 10.9208, t1 = 16, blendIn = 0.05, blendOut = 0 },
    -- the stop, then K-12
    { kind = "plant", foot = "RLeg", witness = "sole", space = "arena", at = "auto", t0 = 11.0708, t1 = 16, blendIn = 0.05, blendOut = 0 },
    -- walks to the rim watching the beaten rival
    { kind = "look", at = { actor = "target", witness = "head" }, t0 = 9.45, t1 = 11.05, lead = 4, maxYaw = 40, maxPitch = 50, rootShare = 0, blendIn = 0.15, blendOut = 0.15 },
    -- looks down at the rival; the nod answers the stir
    { kind = "look", at = { actor = "target", witness = "head" }, t0 = 12.5, t1 = 14.1, lead = 6, maxYaw = 40, maxPitch = 55, rootShare = 0, blendIn = 0.25, blendOut = 0.2 },
  },
}
```

### 9.3 Spec-level rows

```lua
-- holds come from the brief (real t, frames); body data never keys inside them
events.holds = { { 9.00, 3 }, { 9.30, 4 } }
-- no declared snaps, slides or spins for Battle Beast: no frame exceeds 30 deg, no planted foot is meant to slide,
-- and the HRP never turns faster than 10 deg per frame
snaps = {}
slides = {}
spins = { beast = {} }
consts.sB = 1.18
consts.maceMode = "plant"
-- the mace prop (C4/C7): W on MaceGrip135F for the whole hold; anchored at the arm's tau-1.50 pose; released by the hand at 1.80
mace = { W = { -140, 0, 0 }, detach = 1.50, release = 1.80, headAt = { 2.615, 0.157, 55.650 }, gripAt = { 1.938, 2.114, 54.969 }, dir = { 0.310, -0.898, 0.312 } }
```

## Conflicts and open questions for the lead

| # | Brief | Finding | C2 default |
|---|---|---|---|
| 1 | §9.6 sB nominal 1.5 | The template's Motor6Ds are 1.1803 (7.0 studs tall); `Catalog135F` scale 1.12 and Bloodlust's 1.12× growth are unverified offline | Author at 1.18; G1 measures; one-line runtime height shift dy = 3·(sB − 1.18) (§1.4) |
| 2 | §4.3 P0 y 36 vs "arcade top 38" | On the x = 0 line the arcade is segment 36, capped at 30.46 (reproduced from `ruins.py`) | P0 (−0.8, 36, 90) kept; 3.8 of clearance; ⟂C1 confirms by raycast |
| 3 | §7.4 the mace detaches "at the release frame" | Anchoring at the contact (1.50) makes the head drift exactly 0; the hand stays on the grip to 1.80 | Detach 1.50, release 1.80 |
| 4 | §7.1, §7.4 "LocoPack322 Run2 legs" | Run2 steps 38.9°/frame (QA-ANI-01 fail); the game runs him on Run | `LocoPack322/Run` (4/3) on the upper body, keyed legs with 3–4-frame plants |
| 5 | §7.1 sprint ≈ 26 studs/s | 37 studs in 2.4 s with a dead stop for the 0.35 s load allows a 21.6 cruise | 21.6 cruise, out2 start |
| 6 | §7.1 launch v ≈ (0, 58, −18); "recoil arc … falling to L2" | With g 60 the clash at K at τ 7.0875 needs v0 (−0.028, 52.2, −16.1), arriving at the apex (vy −1.0); landing at 10.70 needs a 23.5 studs/s upward recoil after K-06 (apex 30.2 at 9.76 real) | Solved values; the blow throws him up and back (⟂C1 frames it in S06) |
| 7 | §4.3 L1 (0, 0, 56), L2 (1.0, 0, −11.5) | The mace stands on his right, so he lands at x −0.8 and steps left; the stalk needs strides ≤ 2.2, so L2 is z −12.35 | Both inside their F tolerances |
| 8 | S04b "fists 0.5 studs apart at 8.40–8.75" | At τ 6.69–6.84 the two are still ~20 studs apart (0.4 τ-s before contact at a ~50 studs/s closing speed) | ⟂C1: S04b cannot be a near-contact profile at those times |

Open questions with defaults: (a) the K-06 chest nominal (0.70, 25.90, −1.50) at s_t = 1 (⟂C3; the §4.5 rule re-solves it); (b) the final turn to the sun at 65° rather than 90°, so the +x camera keeps a three-quarter profile (default 65°, ⟂C1). Also noted, no decision needed: no skid at K-01 or K-08 (the absorption is in the HRP over planted feet), and the respect nod at 15.78 real follows C3's stir.

## Reference receipts

| Id | Source | Time / file | Review mode | Taken | Not taken | Limitation |
|---|---|---|---|---|---|---|
| R1 | M1 the comic splash | — | description (the lead's words) | rising from lower left, the punching arm drawn back, the other forward, chest open | blood, captions | no image |
| R2 | M2 Invincible vs Omni-Man | `01 Cutscenes/Cinematic Atlas/Character motion evidence/Frames/R7N_dKZyetI-approach-1.jpg` (108.00–110.75 s) | sampled frames (sheet viewed) | 108.00 the arm drawn back with the shoulder turned; 109.00 the arm extended across; 110.00 the fist driving through | blood, the white streak frame (110.50) | quarter-second samples |
| R3 | same | `…/R7N_dKZyetI-flight-1.jpg` (270–275.5 s) | sampled frames (sheet viewed) | 271.50 an airborne figure with knees tucked and an arm drawn; 272.00 two airborne fighters, one punching, legs trailing; 274.00 a thin ring at the punch | the cape, blood | sampled |
| R4 | owner reference | `91 Shared References/Reference Collections/owner-screenshots/r6-crouch-tucked-leg-20261017.png` | image viewed | the front leg near-vertical, the other pitched forward, both tops inside the torso | — | front view only |
| R5 | his game performances | `Motion135F` Battle Beast block, `Motion134B` lines 12 and 89–93 (recovery save) | read as data | the shoulder idle and its W convention; `BB135Pounce` crouch, air and mace-first landing; `BB135Roar` fill, arms-back roar and shudder | his clips as played layers (mace on the shoulder) | not rendered |
| R6 | the 281 attempt | `Blender/BattleBeast281/anim/bb_poses.py`, `anim/previs/fluid_final.json`, `fluid_fix3.json`, `anim/run.log` | read | `B_WALK` hunch, `B_NOD`, `B_ROAR`; what failed: 87° leg pops in the mace combos, the mace through his own neck in 40 frames, 131° mace rotation steps, plant drift 0.27 | its animation | the 281 rig convention matches ours |
| R7 | the clip packs | LocoPack322, MovePack323, HitPack323, TacPack323, BlenderClips177/178.BattleBeast | decoded, measured | §2 | — | not rendered |
| R8 | the 323 precedent | 323 C2, 05 Build sheet, 06 Build log passes 1–3, `SpiderChoreography323.lua`, `data/spider.lua` | read | the layer handover rule, the foot lock and tuck, contact-frame strike corrections, toe handovers, the landing absorption | the train | — |
| R9 | the 281 set | `env/ruins.py` lines 76–88, `out/BB281_Ruins_manifest.json` | read, recomputed | the arcade caps and the column positions used for clearance | — | caps reproduced from the seed, not raycast |

Vault notes applied are linked where they changed a value (§0, §4, §6, §7, §1.4) plus [Support contacts and root motion](../../../../14%20Studio%20Production/Knowledge/Concepts/Support%20contacts%20and%20root%20motion.md), [Anticipation within responsive combat](../../../../14%20Studio%20Production/Knowledge/Concepts/Anticipation%20within%20responsive%20combat.md), [Signature motion and power shape](../../../../14%20Studio%20Production/Knowledge/Concepts/Signature%20motion%20and%20power%20shape.md), [Weapon arcs and motion spacing](../../../../14%20Studio%20Production/Knowledge/Concepts/Weapon%20arcs%20and%20motion%20spacing.md), [Scale variants without stretching contact logic](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Scale%20variants%20without%20stretching%20contact%20logic.md) and [Movement pack 322](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Movement%20pack%20322.md).

Reading scope: read in full were the brief, the plan, the rules, the owner standard, the 323 C2 and build log, the hero note, the dossier and the notes linked above; the remaining reading-list folders were surveyed by title and heading (the 02 ledgers cover them).

## Ledger adoptions

To be filled in reconciliation (04).
