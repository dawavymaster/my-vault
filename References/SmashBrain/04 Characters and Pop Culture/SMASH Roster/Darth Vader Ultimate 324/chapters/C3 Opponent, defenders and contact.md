---
title: "Darth Vader Ultimate 324 — C3 Opponent, defenders and contact"
tags: [darth-vader, ultimate, cutscene, phase-b, chapter, update-324, animation, contact, choreography, r6]
date: 2026-10-24
status: phase-b-chapter
implementation: false
---

# C3 — Opponent, defenders and contact

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [C2 Darth Vader body animation](C2%20Darth%20Vader%20body%20animation.md) · [C7 Technical implementation and data](C7%20Technical%20implementation%20and%20data.md) · precedents [323 C3](../../Spider-Man%20Ultimate%20323/chapters/C3%20Target%20and%20two-actor%20contact.md), [Battle Beast 324 C3](../../Battle%20Beast%20Ultimate%20324/chapters/C3%20Opponent%20and%20two-actor%20contact.md)

**Purpose.** This chapter owns every body in the hallway that is not Darth Vader. It makes the opponent (the real hit player's double) a frightened last defender who still chooses to attack, and it makes the five background defenders T1–T5 the measure of his power: they fire, they fail, they are lifted, thrown and knocked down, and they never die on screen. It also owns every contact of the cut: the bolt table (twenty bolts, five of them turned aside by the blade), the Force catch K-01, the stroke K-05 and the expanded ledger K-01…K-12, with witnesses, tolerances and the declared slides, snaps, spins and impulses. Every contact is solved for opponent scales 0.8, 1.0, 1.3, 1.6 and 2.0, and reported at 2.3 and 2.65.

Under brief §11.4 the contacts and timing written here win over C2. Vader's own motion belongs to C2; wherever this chapter needs one of his values it uses a nominal and marks it ⟂C2. The binding requirements on C2 are collected in §5.4.

None of the positions below were estimated by eye. They were solved offline with an R6 forward-kinematics model written in the exact convention of `SpiderChoreography323` (§0), checked against the measured `StarterPlayer.StarterCharacter` Motor6Ds, and tested against an axis-aligned model of the hall built from `VaderStage120._buildHall` with the +3 offset of brief §4.1.

## 0. Conventions, sources and constants

**Space.** Everything is in hall space H (brief §4.1): floor top y 0, x ±8 at the inner wall structure, the corridor along z, Vader advancing toward +z, the door at z 43.0. H is static, so there is no platform term and plants are plain hall points.

**Facing.** Yaw 0 faces −z; positive yaw turns an actor to its own left (Root +Y). The opponent and every trooper face −z (toward Vader), so **their right side is +x**. Vader faces +z (yaw 180), so **his right side is −x**. A body lying on its back with yaw 0 and root pitch +90 has its head toward +z and its back on the floor; pitch −90 is face down with the head toward −z.

**Clocks.** Body data is in τ (brief §8.2). Every table gives real t and τ.

| Real t | τ | Rule |
|---|---|---|
| ≤ 12.85 | = t | real speed |
| 12.85–13.00 | 12.85 + ∫ rate (1 → 0.2, smootherstep) | ramp in; τ(13.00) = 12.94 |
| 13.00–13.70 | 12.94 + 0.2·(t − 13.00) | slow |
| 13.70–13.90 | ramp out; τ(13.90) = 13.20 | ramp out |
| 13.90–14.05 | t − 0.70 | real speed |
| 14.05–14.10 | 13.35 (held) | K-01 hold |
| 14.10–19.30 | t − 0.75 | real speed |
| 19.30–19.3667 | 18.55 (held) | K-05 hold |
| ≥ 19.3667 | t − 0.8167 | real speed |

Worked conversions used below: τ 13.05 ↔ real 13.55; τ 13.07 (leap apex) ↔ 13.65; τ 13.25 ↔ 13.95; τ 13.9333 ↔ 14.6833; τ 14.25 ↔ 15.00; τ 14.60 ↔ 15.35; τ 15.45 ↔ 16.20; τ 16.15 ↔ 16.90; τ 17.85 ↔ 18.60; τ 18.55 ↔ 19.30; τ 19.2833 ↔ 20.10. Times that are not multiples of 0.05 are written as n/60 in the data.

**How the numbers were produced (offline, no Studio).** Pure-Python scripts in `%LOCALAPPDATA%\Temp\claude\vader324\c3\` (run with `-I`, no numpy):
- `r6.py`: R6 FK in the composer's convention, with the `StarterCharacter` Motor6D values read from the recovery save:
  - root = `T(p)·fromEulerAnglesYXZ(pitch, yaw, roll)`;
  - joint = `T(t·s)·CFrame.Angles` in torso space;
  - part = torso·T(pivot·s)·joint·T(−C1·s).

  It reproduces the brief's sign table.
- `hall.py`: 140 hall boxes from the v120 builder (+3 y), with their inner faces:

  | Part | Inner face / extent |
  |---|---|
  | ribs, every 4 studs at z ≡ 2 mod 4 | \|x\| 7.445 |
  | wall panels | 7.86 |
  | rail | 7.70, y 4.06–4.34 |
  | kick plate | 7.675, y 0–1.3 |
  | crossbeams | underside 13.50 |
  | trough | 13.65, \|x\| ≤ 2.7 |
  | light panels | 13.57 |
  | ceiling plate | 14.0 |
  | bulkhead beam | 12.90, z 16.6–17.8 |

  It also holds the console, the door and the crates. A ray caster in it finds every bolt impact.
- Other scripts: the bolt and lane solvers and the body solvers (`opp`, `kneel`, `k05*`, `catch`, `arcs`, `throw`, `troopers`, `slump`).
- Clip names and lengths come from the place file. Per-frame clip speeds are 323's measured values.

**R6 constants (multiply every length by s).** Root above the soles standing 3.0 (2.93 in a guard stagger); shoulder pivot torso (±1, 0.5, 0); fist = Arm (0, −1, 0), 1.581 from the pivot; sole = Leg (0, −1, 0), 2.062 from the hip pivot; torso depth 1.0; the R6 Head part is 2×1×1 (its 1.25 mesh overhangs the torso back plane by 0.125·s, which is visual only: every floor and ceiling number below uses part boxes, as the 323 probes do).

**Vader nominals used here (all ⟂C2).** Scale sV 1.0; walk V0 z 2.0 → VA 11.5 with root z(t) ≈ 2.0 + 2.714·(t − 6.45) over 6.45–9.95; VB 13.4 from 11.20; VS **26.74** (solved, §5.3); blade grip-to-emitter 1.15 and blade 2.80 (the v264 `meta.bladeLength` and `emitter`), so the blade runs 1.15–3.95 from the grip; the left palm at the catch nominally (1.72, 3.66, 14.58).

**Lessons carried from the 323 build log and Battle Beast 324 C3:**
- reaction clips blend in over 0.06–0.10; `Middle` plays at 0.65×;
- strike corrections are frozen at the contact frame and released on a bell; `hold = 0`, because the hit-stops freeze τ;
- impulses only where declared; looks blend over 0.10–0.20;
- no key pair is more than 150° apart.

## 1. Who the opponent is

### 1.1 Identity rules

The opponent is the actual target (brief §3.3, locked): `CinematicActors104.new(payload.target)` clones the hit character, and this chapter poses the double. Its costume, cape, armour and held weapon are kept (brief §9.2: "the opponent's costume kept").
- **Witnesses use the six R6 parts only.** Props, capes and accessories are excluded from contact and overlap probes, as in 323 and Battle Beast 324. They are recorded in the visual scale review (§6.6) and never hidden to pass a probe.
- **One performance for every hero.** No data branches on the hero. A non-flier's leap is a leap; for a flier the same arc reads as a flying lunge, because the body is already airborne when it is caught. A weapon in the right hand rides the cocked strike and, at K-05, sits in front of the raised fists, so the stroke meets weapon and guard together (a better read, not a problem).
- **Look-alikes.** Two realistic cases:
  - *A Stormtrooper target.* Stormtrooper is a playable hero (`04 Characters and Pop Culture/SMASH Roster/Stormtrooper.md`, white armour). That is one reason the background defenders are dark rebel silhouettes built from `StarterCharacter`, not from `WardrobeTemplates089.Stormtrooper` (§3.1): a white target must never be lost in a white squad.
  - *A Darth Vader target (mirror match).* The target's double keeps its own costume, including its unlit costume saber model. Ours is the only lit blade, the only aura and the only figure that travels left → right on lateral shots. In every two-shot after 12.25 the target is the airborne, thrown or kneeling body.
- **Scale.** s comes from `C.Bind` (GetScale, or Torso.Size.Y / 2), clamped to 0.8–2.65 as in the 323 pass-3 composer. Bodies below 0.8 (shrink abilities reach 0.38) are posed as 0.8 (323 FOUND 5, flagged, not asked for).

### 1.2 What the opponent wants, beat by beat

The vault's rule for a cinematic receiver is that it must explain the hero's achievement: it tracks the threat, commits, redirects, has a plan, and its reactions follow visible causes (`01 Cutscenes/Cinematic Atlas/Cutscene direction/Preserving the opponent as a believable participant.md`). In this cut the opponent's arc is fear → resolve → defiance → defeat, and every change is caused by something it sees.

| Beat (real) | It wants | How it moves | Winning |
|---|---|---|---|
| B1 (0.30–3.30) | to hold the door | guard stance at TG0, back to the door, head scanning the dying lights, breathing hard; it freezes at the first breath (2.80) | nobody yet |
| B2 (3.30–6.40) | to survive what it sees | recoils half a step from the ignition (4.40), guard tightens, eyes locked on the red light | Vader |
| B3–B4 (6.40–12.05) | to see him stopped | holds the door while the line fires; flinches when D3 smashes C2 (8.0833); looks up at T3 lifted (10.45); flinches when T4 passes it in the air (11.90) | Vader |
| decision (12.05–12.25) | to end it itself | head drops, weight loads, right arm draws back: the last real fighter decides | the opponent |
| B5 (12.25–14.05) | to land one blow | two driving strides, a leap with the strike cocked, rising through the slow motion | the opponent, until the catch |
| K-01 (14.05) | — | stopped dead one blade-length from him; whiplash, then straining against nothing | Vader |
| B6 (14.10–18.40) | to get up | thrown, lands, skids, lies dazed; rises to one knee, retreating, watching him come | Vader |
| B7 (18.40–20.10) | to survive the blow | raises its fists over its face; the stroke lands on the guard; it is driven down | Vader, decisively |
| end (20.10–25.00) | — | on its back, still; one weak breath at 21.80 (alive, beaten, no injury detail) | — |

The defenders' panic is the scale of his power (brief §3.2): every Force effect lands on a trooper first, so the opponent's leap is the one act of defiance in the hallway and the catch is its answer.

## 2. The opponent's performance

### 2.1 At the door: guard, recoil, decision (0.00–12.25, τ = t)

**Stance.** `TG_GUARD` at TG0: root (0.6, 2.93, 39.0), yaw 0. The left foot leads (toward −z). FK plant points: right sole (1.35, 0, 39.75), left sole (0.05, 0, 38.80). Fists at chin height (1.29, 3.95, 37.45) and (−0.25, 3.80, 37.42); head top 5.26. Its heels are 2.75 from the door face (z 43.0), so the door spill rims it from behind in S01.

**Fear, not idling** (noise under 2°, brief §7.1):
- Breathing on Root: 0.8° at 0.55 Hz. From the first breath (2.80) it drops to 0.4° at 0.35 Hz, because it holds its breath when it hears him.
- Root roll keys of ±1.5° shift its weight while the feet stay planted.
- A keyed head scan follows the dying banks: Neck yaw +14 at 1.20, −10 at 1.95, +6 at 2.45, then 0 at 2.80, where it stares down the hall. The scan never exceeds 0.7°/frame.

**Recoil at the ignition (4.30).** The reaction starts at 4.40, 6 frames after the cause. The front (left) foot steps back half a step (lift 265/60, plant 4.60 at (0.15, 0, 39.30)) and the root eases back to z 39.25. The guard tightens (`TG_GUARD_TIGHT`). From 4.30 a `look` holds its eyes on the light.

**Flinches, each two or more frames after its cause (QA-ANI-18).**
- 485/60: a flinch (`TG_FLINCH`) from the D3 rebound striking C2 (8.05).
- 10.45: it looks up at T3 being torn off the floor (`TG_LOOK_UP`, with the look on T3's head).
- 11.90: a smaller flinch as T4 flies past.

**Decision and load (12.05–12.25).** The head drops, then `TG_LOAD`: torso forward 18°, the striking arm drawn back, root down to 2.72. It is the owner's anticipation and the charge's "startup threat" (`14 Studio Production/Knowledge/Concepts/Startup threat and recovery as promises.md`).

### 2.2 The charge and take-off (12.25–12.75, τ = t)

Two driving strides and a bound, each a planted support change (K-09):

| Event | Real = τ | Foot | Point (H) | Root key |
|---|---|---|---|---|
| load complete | 12.25 | both planted | R (1.35, 0, 39.75), L (0.15, 0, 39.30) | (0.6, 2.72, 39.25), v = 0 |
| right lifts | 736/60 (12.2667) | R | — | — |
| right plants | 746/60 (12.4333) | R | (0.85, 0, 37.40) | (0.70, 2.80, 37.85) |
| left lifts | 12.45 | L | — | — |
| left plants (take-off foot) | 755/60 (12.5833) | L | (0.10, 0, 34.60) | (0.45, 2.66, 35.65) |
| right lifts | 12.60 | R | — | — |
| left toe-off | 763/60 (12.7167) | L, toe witness | — | ≈ (0.41, 2.95, 34.0) |
| take-off | 12.75 | none | — | (0.40, 3.05, 33.50), vel (−0.17, 19.17, −24.83) |

**Checks.**
- Leg reach: hip to sole is 2.04–2.07 at the plants and 2.15 at toe-off. The composer's `rootReach` absorbs the extra 0.03.
- Continuity: a `vel` on the last key makes the take-off velocity equal the ballistic's (validator rule 7).
- Motion: the strides alternate `TG_CHARGE_R` / `TG_CHARGE_L`, with a worst step of 11°/frame.
- The second stride is a 4.7-stud bound: a sprinting lunge.

### 2.3 The leap (τ 12.75–13.35, real 12.75–14.05)

**Root.** Ballistic in τ with gCine 60 (brief §7.2), from p0 (0.40, 3.05, 33.50) to KC. `solveV0 = "KC"`: v0 = (KC − p0 + ½gT²ŷ)/T with T = 0.60 τ-s. At s = 1, v0 = (−0.17, 19.17, −24.83); the apex is root (0.35, 6.11, 25.57) at τ 13.07 (real 13.65, inside the full slow motion), and the highest body part there is 8.17 (5.3 under the crossbeams).

| τ | Real | Root (s = 1) | What the viewer sees |
|---|---|---|---|
| 12.75 | 12.75 | (0.40, 3.05, 33.50) | take-off |
| 12.85 | 12.85 | (0.38, 4.67, 31.02) | slowIn |
| 12.94 | 13.00 | (0.37, 5.61, 28.78) | full slow: 3.5 studs/s on screen |
| 13.07 | 13.65 | (0.35, 6.11, 25.57) | apex, red light across the face (C4) |
| 13.08 | 13.70 | (0.35, 6.11, 25.31) | slowOut |
| 13.20 | 13.90 | (0.33, 5.60, 22.33) | real speed again, 0.5 studs/frame |
| 13.35 | 14.05 | (0.30, 3.75, 18.60) | **K-01** |

The brief's "apex ≈ 4.5" is read as the hip line (5.1). With gCine 60 and the locked times, the root itself rises 2.7 above the chord.

**Pose in the air.**
- Take-off, `TG_LEAP_STRIKE`: the strike arm is cocked over the shoulder and the lead arm aims.
- τ 13.05, `TG_LEAP_COCKED`: the arm coils 12° further back during the slow motion.
- τ 13.25: the arm starts forward.
- The worst step is 3.6° per τ-frame, which is 0.7° per real frame in the slow window (QA-ANI-19).
- A look at his head runs through the flight.

### 2.4 K-01: the Force catch (real 14.05–14.6833, τ 13.35–13.9333)

**Stopped dead.** At τ 13.35 the root reaches KC = **(0.30, 3.75, 18.60)**. That is the brief's KC raised 0.55 (inside its F ± 0.6), so the dangling feet are 0.60 off the floor. Next comes a hold segment with `impulse = true` inside the hit-stop (the R-29 case); the root stays at KC (≤ 0.05) until the throw.

**How the body stops (declared snap).** The root stops and the limbs carry the momentum. The hold frames show `TG_LEAP_STRIKE`; then the body whips into `TG_CAUGHT_OVER` (real 14.1167) and settles to `TG_CAUGHT` by 14.15. The worst step is the Root joint at 23°/frame. This is the plan's 2-frame overshoot-and-settle, declared as a snap (§5.5) and carried by the joints, so the root keeps K-01's tolerance.

**The strain (real 14.15–14.6833).** In `TG_CAUGHT` the back is arched, the strike arm is still cocked and the left hand claws toward him. Over it runs the declared tremor: 1.5° at 6 Hz on Root, Neck and both arms, ≤ 1.0° per frame, so it trembles without twitching. Meanwhile the head lifts 10° to meet his mask.

**Clearances (s = 1, nominal Vader).**
- Palm to the nearest part: 3.25.
- Fist to palm: 4.73 (the limit is ≥ 2.0).
- Feet: 0.60 above the floor.
- Hall: every part ≥ 3.9 from the hall.
- Blade: the clearances depend on C2's pose and are covered by R1 (§5.4).

### 2.5 The throw (τ 13.9333–14.60, real 14.6833–15.35)

**Cause, then response.** The flick peaks at the locked 14.65 (⟂C2). The opponent leaves KC two frames later (real 14.6833, τ 836/60), which follows the dossier's cause-then-response and QA-ANI-18.

**Flight: ballistic with declared drag.** From KC to TL in T = 0.3167 τ-s, g 60, and a horizontal drag k:
- z(t) = z0 + (vz0/k)(1 − e^(−kt)); y(t) = y0 + vy0·t − 30t²; x linear.
- At s = 1: v0 = (0.95, −0.76, 60.57) and k = 2.99 /s. The body leaves at 1.0 stud per frame and touches down at vz 23.5 and vy −19.8.
- **Touchdown (K-06)** at real 15.00: the root is at **TL = (0.6, 0.5, 31.0)**, at the brief's F + 1. It sits there because the K-05 geometry places the kneel at z 32.6 (§5.3).
- **Impact friction.** The landing is a declared ground impulse. Friction of μ 0.9 times the vertical speed leaves 5.71 studs/s, exactly the start speed of the 1.0-stud `out2` skid, so the skid continues the landing.
- **Skid.** The body slides to its rest at **(0.6, 0.5, 32.0)** (real 15.35).

**Rotation.** A declared spin pitches the body 0 → +90 (`out`), so it lands flat on its back, head toward the door. The worst step is 7.8°/frame.

**Pose.** The sequence runs `TG_THROWN` → `TG_DOWN_PRE` (2 frames before touchdown) → `TG_DOWN` → `TG_DOWN_JOLT` → `TG_DOWN`. The pre-landing pose puts the limbs in the floor plane, the 323/BB landing-prep lesson. The flight clears the hall by ≥ 1.79.

### 2.6 Down, dazed, and rising (real 15.35–18.60, τ 14.60–17.85)

**Dazed (real 15.35–16.20).**
- `HitPack323/Stunned` plays on the head at 0.4: the lying loll of 323 and Battle Beast 324.
- Breathing noise runs on the body.
- At real 15.85 it stirs: the head turns toward his footsteps (a look at weight 0.5). That gives it an attention task (`…Betrayed - keeping aftermath active through searching attention.md`).

**The rise to one knee (τ 15.45–16.15, real 16.20–16.90, F ± 0.10).** It sits up and scrambles back onto a knee while watching him:

| τ | Real | Root (s = 1) | Pitch | Pose | Support |
|---|---|---|---|---|---|
| 15.45 | 16.20 | (0.6, 0.5, 32.0) | 90 | `TG_DOWN` | back |
| 15.70 | 16.45 | (0.45, 1.05, 32.35) | 45 | `TG_SIT_UP` | hips + right palm on the floor (hand plant at the palm's own position, 15.62–15.95) |
| 15.95 | 16.70 | (0.15, 1.55, 32.55) | 12 | `TG_KNEEL_RISE` | right knee down, left foot planted, right palm pushing |
| 16.15 | 16.90 | **(0.0, 1.80, 32.625)** | 0 | `TG_KNEEL` | rear knee and front foot (corner plants, §5.2) |

- **Pitch:** 90 → 0 over 42 frames, at most 2.9°/frame.
- **Retreat:** the hips move 1.6 backward, so it pushes itself away from him as it rises.
- **Owner standard:** the legs pitch into the torso (tuck 1.26) with 4° of hip roll.

**Kneeling (real 16.90–18.60).** `TG_KNEEL` breathes hard and keeps its eyes on his mask. Its plants at s = 1 are the rear knee (0.64, 0, 33.04) and the front foot (−0.64, 0, 32.26).

### 2.7 The guard and K-05 (real 18.60–19.3667, τ 17.85–18.55)

**The guard rises (real 18.60–18.85).** Nine frames after the wind-up begins, it raises both fists side by side in front of its brow, knuckles up and forward, head ducked (`TG_GUARD_LOW`). The rise peaks at 8.3°/frame.

**The contact.** At τ 18.55 (real 19.30 = DamageAt) the blade's **outer end** lands on the right fist's knuckle face: the witness `fist_R` = Right Arm (0, −1, 0) is at W = **(0.5, 3.204, 31.421)**, on Vader's blade 3.75 from his grip (the tip is 0.20 beyond it). Section 5.3 explains why (Conflict 1). Measured at s = 1:
- the tip region enters the fist box by **0.18** (≤ 0.25), and the blade never reaches the far side of the arm (arm depth 1.0);
- the blade passes **0.22** above the head (measured to a 1.25 box around the head mesh, the conservative case), **0.60** in front of the torso, **0.46** from the left forearm, **1.29** from the legs;
- the blade meets the knuckle face 29° off its inward normal: a square blow on the guard, not a graze.

**Reaction (τ 18.55–19.2833, real 19.30–20.10).** It begins on the contact frame, and the 4-frame hold shows its first frame (QA-ANI-18):
- The arms and head play `HitPack323/Middle` at 0.65×, the game's own centre-blow reaction. `A.Pick` chooses the same clip, because Vader is dead in front (rx ≈ 0).
- Keys drive `TG_STRUCK` (the guard beaten open) and then `TG_COLLAPSED`.
- The collapse root falls back onto its back, from the kneel to (0.0, 0.5, 33.6) pitch 90 at real 20.10 (`in`, at most 4.1°/frame).

**After the hold.** His blade continues down and toward him (⟂C2) while the body falls away, so the follow-through never enters it (R6). The tip sparks on the floor in front of the knees.

### 2.8 Stillness (real 20.10–25.00, τ 19.2833–24.1833)

`TG_COLLAPSED` on its back, head toward the door, one knee raised, head turned 25° toward the wall, right arm thrown out. K-12: the back witness at y 0 ± 0.08, no slide. Breathing noise 0.4° at 0.25 Hz, plus **one weak breath** as keys: chest rise (Root −3°, Neck +2°) 21.80 → 22.20, fall by 22.60 (τ 20.9833–21.7833), placed between Vader's breaths at 20.60 and 22.40 (C5) so the two never compete. Alive, beaten; no blood, no wound, no torn costume.

## 3. The background defenders T1–T5

### 3.1 Rig and dressing (⟂C7 for the instance path)

**Source: `StarterPlayer.StarterCharacter`**, cloned five times. The troopers do not use `WardrobeTemplates089.Stormtrooper`, whose white Imperial set (Shirt 213967540, Pants 214602979, face decal, union helmet) would hide a Stormtrooper target and contradict the rebel defenders of brief §7.5.

**Dressing (stage, no uploads).**
- Strip `Animate`, the face decal and accessories.
- BodyColors: torso and arms (46, 48, 54), legs (26, 27, 31), head (20, 20, 22).
- Helmet: a 2.1 × 0.55 × 1.35 block over the head top, plus a 2.3 × 0.12 × 1.5 brim, both (52, 54, 60) Metal, welded to the Head.
- Carbine: a 0.30 × 0.35 × 2.40 Part (30, 31, 35) Metal, welded to the Right Arm from arm-local stock (−0.54, −0.25, −0.14) to muzzle (0.84, −2.22, −0.15). This is v120's `C.GunOffset` carbine re-expressed in the arm frame; both hands meet it in the aim pose.
- New witness `muzzle` = Right Arm (0.84, −2.22, −0.15).

They read as silhouettes, and they have no faces.

### 3.2 Stances and the firing lanes

| Trooper | Home (H) | Stance | Root y | Lane |
|---|---|---|---|---|
| T1 | (−5.3, 0, 32.8) behind C1 | `TR_AIM_KNEEL` (crouch-kneel: the gun arms clear the crate top 2.6) | 2.75 | −x wall lane only |
| T2 | (5.2, 0, 27.8) behind C2 | `TR_AIM_KNEEL` (crouch-kneel over the crate top 2.4; muzzle 3.0) | 2.50 | +x wall lane only |
| T3 | (−2.4, 0, 15.5) | `TR_AIM_STAND` (v120 `rAim` arms, bladed −24°) | 2.95 | clear (front-most) |
| T4 | (2.6, 0, 19.0) | `TR_AIM_STAND` | 2.95 | clear |
| T5 | (−3.0, 0, 21.0) | `TR_AIM_STAND` | 2.95 | blocked by T3 until 10.43 |

**The crates move 0.3 toward Vader (inside their F ± 0.5).** With brief §4.2's crates, the kneeling gun arms sit 0.21–0.36 inside the crate tops and T2's torso 0.31 inside C2. With C1 at (−5.3, 0, 30.7), C2 at (5.3, 0, 25.7) and kneel roots at 2.75 and 2.50, there is no penetration. All crate numbers below use the moved crates.

**The lane problem (Conflict 4).** The brief's positions put three defenders directly behind others. FK of each aim pose against each line of fire shows:
- T5's shots at Vader pass through T3 (at z 15.5 the line is at x −2.2, inside T3's body x −3.4…−1.4);
- T1's pass through T5;
- T2's pass through T4.

The positions are kept, and the lanes decide the acting:
- T3 and T4, the front line, fire every bolt that reaches the blade.
- T5 fires one wild shot, then holds its fire until T3 is torn away.
- T1 and T2 fire down their own wall lanes, with 1.9–2.0 of clearance past their comrades.

The result is a crossfire around him in which nobody shoots a comrade.

### 3.3 Performance timeline

All times τ = real (≤ 12.85), except T3's landing.

**B1–B2 (0.30–6.45).**
- Aim pose with fear noise; the heads scan the dying banks (±10°) and settle at the first breath.
- At the ignition each flinches (`TR_FLINCH`), staggered by distance: T3 at 260/60, T4 4.35, T5 262/60, T2 4.40, T1 265/60. Each recovers over 0.35 s.

**B3 (6.45–10.20): fire.**
- An additive torso-yaw layer tracks each shot's aim (§4.1), at ≤ 1.2°/frame.
- `TR_RECOIL` plays one frame after every shot.
- 482/60: T4 flinches from the D3 rebound passing 0.34 from its shoulder.
- 485/60: **T2 is blown back** by the crate impact (K-02). It falls onto its back behind C2 at **(5.4, 0.5, 30.4)** by 8.60, soles 0.7 behind the crate, and lies still (K-11).

**B4 (10.20–12.60): pin and push.**

*T3, the pin (K-03).*
- 620/60: seized (`TR_SEIZED`), 2 frames after the hand starts up at 10.30 (⟂C2).
- 623/60: the feet leave the floor.
- The lift (`in2`, so it slams): 10.45 (−2.3, 4.6, 15.2) → 10.50 (−2.0, 8.4, 13.4) → **10.55 (−1.6, 13.0, 10.0)**, pitch 0 → −90. It is pulled up and back over Vader, who stands beneath it at VA. The path keeps ≥ 1.86 from the hall until contact.
- Pinned 10.55–12.20, face down (`TR_PINNED`). The back witness sits **on the underside of the crossbeam at z 10** (y 13.50); the head and legs hang 0.07–0.15 under the dead panels and the trough.
- It struggles weakly, alternating `TR_PINNED_STRAIN` every 0.30 s at ≤ 3°/frame.
- 12.20: released, out of focus. It free-falls (g 60, small drift) and lands **prone at (−2.89, 0.5, 8.32)** at 12.8455 (a declared ground impulse), with its soles 1.5 behind Vader's heels. Its footprint is x −5.9…0.2, z 6.3…11.4, which S08 keeps clear (⟂C1).

*T4 and T5, the push (K-04).*
- They fire through the pin.
- The palm thrust peaks at 11.80 (⟂C2). The wave reaches T4 at 712/60 and T5 at 11.90 (C4's wave at about 80 studs/s).
- Each leaves the floor on a declared impulse into a ballistic arc (g 60), turns its back to the wall and hits the **rib faces**:
  - T4: from (2.6, 2.95, 19.0) to root **(6.945, 3.6, 23.2) at 12.05**, v0 (23.7, 9.05, 22.9);
  - T5: from (−3.0, 2.95, 21.0) to root **(−6.945, 3.6, 24.0) at 12.10**, v0 (−19.7, 9.3, 15.0).
- The back meets the rib inner face x ±7.445 with the arms close. A 4-stud R6 body cannot fit between ribs 3.4 apart.
- Each slides 2.02 down the ribs (a declared slide) into a seated slump at **(6.85, 1.58, 23.2)** and **(−6.85, 1.58, 24.0)** (`TR_SLUMP`). T4's legs end 0.15 short of C2.
- They stay there, still: "down at the sides" for S12.

*T1.* At 725/60, two frames after T4 hits the wall, it ducks behind C1 into `TR_COWER` (root (−5.3, 1.70, 33.6)) and stays there.

**Every reaction comes ≥ 2 frames after its cause** (QA-ANI-18).

### 3.4 What the defenders never do

They never die on screen, never take a blade, never show a face, never fire after they are lifted or thrown, and never fire through a comrade. No trooper is ever the target or a second player (brief §3.3).

## 4. The bolt table

### 4.1 Every bolt (τ = real t; nominal Vader ⟂C2)

Bolts are straight lines in τ (brief §7.2). Incoming speed **96 studs/s** (1.6 per frame: readable as a narrow red streak in the corridor study, slightly slower than v120's 110). A deflected bolt leaves at **122 studs/s** (the blade adds energy); the D3 rebound's speed is solved (120 studs/s at s = 1) so that it strikes C2 at exactly 8.05 (K-02). Muzzle = the trooper's `muzzle` witness at the fire time. Fire times of deflected bolts are back-solved (fire = deflect − |D − muzzle| / 96, two fixed-point passes, because the muzzle moves with the aim yaw).

| Id | Shooter | Fire | Muzzle (H) | Aim yaw | Kind | Deflect τ / point | Out dir | Impact (H), surface | End τ | Clearances |
|---|---|---|---|---|---|---|---|---|---|---|
| B01 | T4 | 6.4500 (fireOpen) | (2.87, 3.50, 16.40) | 0.7 | miss, high over his left shoulder | — | — | (1.33, 13.65, −29.67), trough far behind | 6.9417 | Vader 3.07 at 6.58; friends ≥ 3.4 |
| B02 | T3 | 6.5300 | (−2.08, 3.50, 12.90) | −0.4 | miss, low past his right | — | — | (−2.38, 0, −1.04), floor behind him | 6.6798 | Vader 2.30 at 6.641 |
| B03 | T5 | 6.5800 | (−3.54, 3.50, 18.44) | 18.4 | wild, past T3's outside | — | — | (−7.86, 3.38, 6.66), −x wall panel | 6.7107 | T3 1.15 |
| B04 | T4 | 6.8253 | (2.26, 3.50, 16.40) | 14.0 | **D1** | 6.95 / (−0.90, 2.00, 4.96) | (−0.883, 0.076, 0.462) | (−7.86, 2.60, 8.60), −x wall panel | 7.0146 | in ≥ 2.66, out ≥ 6.56 |
| B05 | T1 | 7.0500 | (−5.21, 3.25, 30.18) | 4.7 | −x lane | — | — | (−7.56, 2.92, 6.30), rib z 6 | 7.3000 | T5 1.86; Vader 7.8 |
| B06 | T3 | 7.2215 | (−1.59, 3.50, 13.01) | −11.5 | **D2** | 7.30 / (−0.40, 4.90, 5.71) | (−0.090, 0.977, −0.192) | (−1.20, 13.57, 4.00), dead panel z 4 | 7.3727 | in ≥ 5.54 |
| B07 | T2 | 7.4500 | (5.79, 3.00, 25.25) | −6.5 | +x lane | — | — | (7.52, 1.57, 6.30), rib z 6 | 7.6488 | T4 1.84 |
| B08 | T4 | 7.8059 | (2.63, 3.50, 16.38) | 5.9 | **D3** | 7.90 / (1.40, 3.30, 7.44) | (0.278, −0.056, 0.959), at 120 studs/s (solved) | **(6.40, 2.30, 24.70), C2 front face, 0.10 under its top edge (K-02)** | **8.0500** | in ≥ 3.12; out passes T4 at 0.34 (declared near miss) |
| B09 | T1 | 8.2500 | (−5.21, 3.25, 30.18) | 4.7 | −x lane, low | — | — | (−7.56, 0.95, 6.30), rib z 6 | 8.5011 | T5 1.98 |
| B10 | T3 | 8.4000 | (−2.17, 3.50, 12.89) | 1.5 | miss, high right | — | — | (−4.34, 14.0, −13.48), ceiling | 8.6966 | Vader 2.61 at 8.459 |
| B11 | T4 | 8.7000 | (2.88, 3.50, 16.40) | 0.5 | miss, low left | — | — | (2.35, 0, 5.25), floor behind him | 8.8219 | Vader 2.49 at 8.789 |
| B12 | T3 | 9.1225 | (−1.37, 3.50, 13.10) | −16.7 | **D4** | 9.15 / (−1.00, 2.20, 10.83) | (−0.897, −0.188, 0.400) | (−7.45, 0.85, 13.70), rib z 14 (kick height) | 9.2089 | in ≥ 5.35, out ≥ 2.18 |
| B13 | T4 | 9.4951 | (2.10, 3.50, 16.43) | 17.5 | **D5** | 9.55 / (0.30, 5.00, 11.71) | (0.807, 0.374, 0.458) | (7.86, 8.50, 16.00), +x upper panel | 9.6268 | in ≥ 2.38, out ≥ 3.03 |
| B14 | T3 | 9.8500 | (−2.30, 3.50, 12.88) | 4.3 | miss, high right (its last shot) | — | — | (−3.81, 14.0, 7.69), ceiling | 9.9730 | Vader 2.65 at 9.872 |
| B15 | T5 | 10.6200 | (−2.59, 3.50, 18.41) | −2.4 | miss, low right (lane open) | — | — | (−2.60, 0, 7.89), floor | 10.7355 | Vader 2.60 at 10.696 |
| B16 | T4 | 10.8500 | (2.90, 3.50, 16.40) | 0.0 | miss, high left | — | — | (1.59, 13.57, −4.39), dead panel | 11.0910 | Vader 2.59 at 10.909 |
| B17 | T5 | 11.1000 | (−2.60, 3.50, 18.41) | −2.3 | miss, high right | — | — | (−3.01, 13.53, −1.70), crossbeam | 11.3342 | Vader 2.71 at 11.161 |
| B18 | T4 | 11.3800 | (2.76, 3.50, 16.39) | 3.1 | miss, low left | — | — | (2.12, 0, 12.20), floor beside him | 11.4372 | Vader 2.27 at 11.425 |
| B19 | T5 | 11.6200 | (−2.50, 3.50, 18.43) | −4.5 | miss, low right (last bolt) | — | — | (−1.82, 0, −16.79), floor far behind | 11.9888 | Vader 2.40 at 11.673 |
| B20 | T1 | 10.9500 | (−5.21, 3.25, 30.18) | 4.7 | −x lane, high | — | — | (−7.56, 6.86, 6.30), rib z 6 | 11.2028 | T5 1.99 |

"Vader x at t" is the bolt's closest horizontal approach to his centre line (y 0–6.2) and the time it happens; "friends" is the smallest gap to another trooper's six part boxes. Every miss passes at least 2.27 from his centre line. Every bolt keeps ≥ 1.15 from every comrade, except the deliberate 0.34 pass of the D3 rebound beside T4's right shoulder, which T4 flinches from (482/60).

**Cadence.** T4 fires every 0.38–0.90 s, T3 every 0.7–0.9 s, T5 three times after 10.55, T1 every 1.2–2.7 s, T2 once. The burst density peaks at 6.45–7.45 (eight bolts in one second, the opening volley) and thins as the defenders lose heart: a performance arc, not a loop. No trooper fires within 0.3 s of its own previous shot.

**The deflections read as economy.** Each D point sits 1.3–1.6 in front of his root, between hip and helmet height, where a wrist-led blade turn intercepts it (`V_DEFLECT_LOW` for D1/D4, `V_DEFLECT_HIGH` for D2/D5, `V_DEFLECT_ACROSS` for D3, ⟂C2). Each outgoing direction leaves away from the defenders except D3, which goes straight back down the line into the cover of a man who did not fire it (T2). v120 sent one bolt back into its shooter; this cut sends it into cover, so nobody dies (no gore, brief §1.2).

### 4.2 Binding rule for the bolts (⟂C7)

At bind the composer:
1. evaluates C2's blade at each deflect τ and takes the blade point nearest the nominal D point, clamped to the segment from the emitter + 0.6 to the tip; that point is the actual D (the brief's "D1–D5 ≤ 0.15" is met by construction);
2. re-solves the fire time from the muzzle (two passes);
3. keeps every impact point fixed (C4's scorch props and sparks are placed there) and re-solves the outgoing direction as unit(impact − D);
4. for D3 only, re-solves the outgoing speed so the bolt still arrives at C2 at 8.05.

If C2's actual D lies more than 0.6 from the nominal, the harness reports `C3-BOLT-WARN Dk` and the bolt is still solved (the truthful fallback). Misses are fixed lines; C2 keeps the blade ≥ 0.4 from every miss line while it passes (requirement R4), so no bolt appears to pass through a blade that did not move.

### 4.3 Bolt presentation hand-offs (⟂C4)

- A muzzle flash on the fire frame (the first frame ≥ fire).
- The streak travels on τ.
- At each D point: a blade flare, sparks and the outgoing bolt starting at that exact point.
- At each impact point: a scorch (the existing `DarthVader189Assets.Scorch` as a prop, allowed by brief §2), sparks and smoke.
- The K-02 spark origin is on the crate face at (6.40, 2.30, 24.70) (≤ 0.1).

## 5. The contact ledger, expanded

**Columns.**
- Owner: the chapter whose motion must satisfy the row. C3 sets the witness, the position rule and the tolerance.
- Enforced by: the constraint or the bind solve.
- "Hold": ≤ 0.05 per frame and ≤ 0.10 total (QA-ANI-05).
- Witness offsets are part-local at s = 1 and scale with the actor.
- Times are τ, with real t where they differ.

### 5.1 The ledger (K-01…K-12, D1–D5)

| Id | τ (real) | Witness → receiver | Position (s = 1, H) | Tolerance | Enforced by | QA |
|---|---|---|---|---|---|---|
| **K-01** | 13.35 (14.05), hold 3; root held to 13.9333 (14.6833) | opponent root at KC; its `fist_R` vs his blade and `palm_L` | root (0.30, 3.75, 18.60) | root ≤ 0.05 drift every frame 13.35–13.9333 plus the declared tremor; fist ≥ 1.0 from the blade segment, ≥ 2.0 from the palm; every part ≥ 0.5 from the blade and ≥ 1.0 from the palm (s = 1 nominal: 3.25) | ballistic ends at KC (`solveV0 = "KC"`); hold segment with `impulse`; bind KC(s) (§6) | ANI-10, -19, CAM-10 |
| D1 | 6.95 | bolt B04 path → blade point | (−0.90, 2.00, 4.96) | ≤ 0.15 at 6.95; the outgoing bolt starts there | bind rule §4.2 | bolt-intercept probe |
| D2 | 7.30 | B06 → blade | (−0.40, 4.90, 5.71) | same | same | same |
| D3 | 7.90 | B08 → blade | (1.40, 3.30, 7.44) | same | same | same |
| D4 | 9.15 | B12 → blade | (−1.00, 2.20, 10.83) | same | same | same |
| D5 | 9.55 | B13 → blade | (0.30, 5.00, 11.71) | same | same | same |
| K-02 | 8.05 | B08 rebound → C2 face | (6.40, 2.30, 24.70) | spark origin on the crate surface ≤ 0.1; T2 reacts at 485/60 | D3 outgoing speed solve | ANI-18 |
| K-03 | 10.55–12.20 | T3 `back` = Torso (0, 0, 0.5) → crossbeam underside at z 10 | (−1.60, 13.50, 10.00) | gap ≤ 0.1, penetration ≤ 0.05, hold | T3 root keys (pinned hold) | ANI-05, -13 |
| K-04 | 12.05 / 12.10 | T4 / T5 `backHigh` = Torso (0, 0.6, 0.5) → rib inner faces x ±7.445 | (7.445, 4.20, 23.20) / (−7.445, 4.20, 24.00) | ≤ 0.1 penetration at the contact frame; then the declared slide down the ribs (2.02 over 0.40 s) and a still slump | ballistic ends at the wall; slide row | ANI-06, -13 |
| **K-05** | 18.55 (19.30), hold 4 = DamageAt | his blade point 3.75 from the grip (tip − 0.20) → opponent `fist_R` = Right Arm (0, −1, 0) of the raised guard | W = (0.50, 3.204, 31.421) | ≤ 0.2 at the contact frame; the blade enters the fist box ≤ 0.25 (s = 1: 0.18) and never reaches the arm's far side; ≥ 0.10 from the head, ≥ 0.40 from the torso (s = 1: 0.22 / 0.60) | the receiver solve (§5.3, §6.2) + his blade `strike` to the target's `fist_R`, window 0.12, window2 0.10, hold 0 (⟂C2/C7) | ANI-10, -12, CON-02 |
| K-06 | 14.25–14.60 (15.00–15.35) | opponent `back` → floor at TL, then the declared skid | TL root (0.6, 0.5, 31.0) → rest (0.6, 0.5, 32.0) | back on the floor ± 0.08; every part ≥ −0.1; skid 1.0 along +z (`out2`) ± 15 % | throw ballistic (`solveV0 = "TL"`, drag) + slide row | ANI-06, -07, -13 |
| K-07 | each walk plant | Vader's soles | C2 | ≥ 3 frames each, ≤ 0.05 per frame, ≤ 0.10 total | C2 plants | ANI-05 |
| K-08 | 0.00–12.25 | opponent soles at TG0 | R (1.35, 0, 39.75); L (0.05, 0, 38.80) to 265/60, then (0.15, 0, 39.30) from 4.60 | hold (weight shifts only) | plants | ANI-05, -07 |
| K-09 | 12.25–12.75 | opponent charge plants and take-off | R (0.85, 0, 37.40) 746/60–12.60; L (0.10, 0, 34.60) 755/60–763/60 (toe from 12.70) | hold per plant; sole → toe hand-over at 12.70 | plants + toe plant | ANI-05 |
| K-10 | 15.45–18.55 (16.20–19.30) | opponent right palm (the rise), then the kneel corners | palm at its own position at 15.62 (`auto`), held 15.62–15.95; rear knee end (0.64, 0, 33.04) and front foot (−0.64, 0, 32.26) from 16.15 | hold; kneel corners 0 to −0.06 into the floor (§5.2) | hand + plants (tuck solve) | ANI-05, -07, -08 |
| K-11 | all | T1–T5 plants; T2 and T3 lying; T4 and T5 slumped | §3.3 | hold; lying and slumped bodies ≥ −0.1 | trooper plants and root holds | ANI-05, -07, -13 |
| K-12 | 19.2833–24.1833 (20.10–25.00) | opponent `back` on the floor after the collapse | root (0.0, 0.5, 33.60) | ≤ 0.1 penetration, no sliding (≤ 0.01 per frame) | root hold | ANI-05, -13 |

New witness names (C7 witness tables):
- **target:** `fist_R`, `fist_L`, `palm_R`, `palm_L`, `sole_R`, `sole_L`, `toe_R`, `toe_L`, `chest` = Torso (0, 0.4, −0.5), `back` = Torso (0, 0, 0.5), `head`, `chin`;
- **troopers:** `muzzle` = Right Arm (0.84, −2.22, −0.15), `back`, `backHigh`, `sole_R`, `sole_L`, `head`;
- **Vader (⟂C2):** `palm_L`, `grip` (the two-hand grip point), `head`, and the blade as a segment (emitter, tip).

### 5.2 Per-frame windows

**K-01** (s = 1). The root crosses the last frames at real speed after the ramp-out:

| Real | τ | Root z | Root y | Distance to KC |
|---|---|---|---|---|
| 13.95 | 13.25 | 21.09 | 5.14 | 2.85 |
| 14.00 | 13.30 | 19.84 | 4.52 | 1.46 |
| 14.0333 | 13.3333 | 19.02 | 4.02 | 0.50 |
| **14.05–14.10** | **13.35** | **18.60** | **3.75** | **0 (held, 4 frames shown)** |
| 14.1167 | 13.3667 | 18.60 | 3.75 | 0 (limbs whip: declared snap) |
| 14.15–14.6833 | 13.40–13.9333 | 18.60 | 3.75 | 0 ± tremor |

**K-05.**
- Before the contact, the fists rise into the guard over τ 17.85–18.10 and then hold still (≤ 0.01 per frame) for 27 frames, so the stroke finds a stationary target.
- The blade crosses the 7 stroke frames (⟂C2).
- After the 4-frame hold, the fist witness leaves at 0.20–0.35 per frame, back and down, while the blade moves down and toward him. The two separate on the first post-hold frame, inside QA-ANI-12's contact window [t_c, t_c + 0.15].

**K-06.** At touchdown (τ 14.25) the back witness is on the floor; the body arrives at about 0.33 studs per frame vertically. The two frames before it are in `TG_DOWN_PRE`, so the first contact is the back, not a limb corner.

**Kneel corners (K-10).** A rigid R6 leg standing at an angle cannot put both its end-face centre and every corner on the floor.
- The kneel legs are pitched −12° (rear) and +10° (front) in absolute terms and tucked into the torso, with the lowest corner held at −0.06.
- So the sole centres sit +0.05 to +0.22 above the floor (s 0.8–2.0).
- C8's QA-ANI-07 measures the **lowest end-face corner** for these two plants, not the centre. This is declared here, on the same reasoning as 323's lying arms.

### 5.3 Why K-05 lands on the guard, and the receiver solve

A straight, rigid blade that touches a body with its middle has its outer half inside that body, unless the blade lies along the body's surface. Take the brief's chest witness Torso (0, 0.4, −0.5), with Vader at VS and a two-handed overhead stroke arriving 14–40° below horizontal: the last 1.3 studs of blade would enter the chest by 1.0–1.1 (the whole torso depth) and exit the back. That is exactly what K-05 forbids ("never exits the far side"). Three alternatives were solved:
- *A diagonal slash across the chest front.* The blade must lie in the chest plane, which puts his hands 0.2 in front of the opponent's chest and his front foot on the opponent's front foot. Rejected.
- *A near-vertical chop.* The grip would have to be 2.1 above the contact (y 5.9 at s = 1), above his two-handed reach (4.7). Rejected.
- **The outer end on a raised guard (adopted).** The opponent raises both fists over its face. The blade's outer end (3.75 from the grip, 0.20 before the tip) lands on the right fist's knuckle face; the 0.20 beyond the contact enters the fist by 0.18 and stops short of the face behind it.

This is the classic blow beaten down onto a raised guard. It keeps the "sparks off the opponent's … guard and the floor" of brief S11, and its geometry is truthful. The brief's chest witness stays in the table as `chest`: it anchors the warm-red flash and the reaction direction (C4), not the contact (Conflict 1).

**The geometry at s = 1 (nominal Vader ⟂C2).**
- Vader at **VS = (0, 0, 26.74)** (brief 26.9 ± 0.6).
- Two-hand grip G = (0.50, 4.136, 27.789): the arms are 30.6° above horizontal and the wrists roll the blade 45° below the arm line, so the blade points (0, −0.249, 0.969), 14.4° below horizontal.
- Contact W = G + 3.75·dir = (0.50, 3.204, 31.421); tip (0.50, 3.15, 31.62).
- The opponent kneels at root **(0.0, 1.80, 32.625)**, bowed 2.5°. Its right fist (the left of the pair as Vader sees it, at x 0.5 in front of its nose) takes the blow.

**The receiver solve (bind time, ⟂C7).** W is computed from C2's natural blade at τ 18.55 (layers only, so the strike constraint does not feed back); it does not depend on the target's size. For scale s the composer chooses:
1. the bow p and the kneel root height y (in [1.80s, 2.35s]) so that `fist_R` reaches W's height with the smallest bow;
2. root x and z so that `fist_R` = W;
3. then it checks the tip depth (≤ 0.25), the head (≥ 0.10) and the torso (≥ 0.40).

This is Battle Beast 324's "receiver" rule: closed form in x and z, plus one 2-D search for (p, y) of about 600 light evaluations, well under the 323 shell iteration.
- The kneel keys (`TG_KNEEL`, `TG_GUARD_LOW`) take the solved bow on their Root joint, and the legs keep their absolute angles (relative = absolute + bow).
- The rise, the rest and the collapse take their positions from the solved kneel root (§6.2).
- Vader's motion never depends on s.

### 5.4 What C2 must deliver (binding under brief §11.4)

| # | Requirement | Tolerance | Why |
|---|---|---|---|
| R1 | At τ 13.35–13.9333 his blade segment (emitter + 0.6 → tip) stays ≥ 1.0 from the opponent's `fist_R` and ≥ 0.5 from every opponent part; his `palm_L` stays ≥ 2.0 from `fist_R` and ≥ 1.0 from every part. This holds at KC(s) for every s up to 2.0 (envelopes in §6.3). Nominal palm (1.72, 3.66, 14.58): nearest part 3.25 at s = 1 | as stated | K-01: no physical contact; the clash frame |
| R2 | The flick peaks at real 14.65 exactly; the palm turns toward +z as it flicks | frame | the opponent launches 2 frames later |
| R3 | At each deflect τ the blade passes within 0.15 of the nominal D point, at ≥ 45° to the incoming bolt. D offsets from his root: D1 (−0.9, −1.0, +1.6), D2 (−0.4, +1.9, +1.4), D3 (+1.4, +0.3, +1.5), D4 (−1.0, −0.8, +1.5), D5 (+0.3, +2.0, +1.3) | 0.15; warn at 0.6 | D1–D5 |
| R4 | The blade stays ≥ 0.4 from every miss line while that bolt is in flight (closest approaches in §4.1) | 0.4 | no bolt passes through an unmoving blade |
| R5 | His natural blade at τ 18.55 passes within 1.0 of W = (0.5, 3.204, 31.421) at 3.75 from the grip, direction within 15° of (0, −0.249, 0.969), after 7 stroke frames (19.18 → 19.30) | 1.0 / 15° | the receiver solve absorbs up to 1.0 cleanly; beyond that the rise travels visibly further |
| R6 | After the K-05 hold every blade point moves down and toward him. By τ 18.70 the blade is ≥ 0.15 from every opponent part; the tip reaches the floor in front of the opponent's knees, not under them | as stated | no penetration after contact; floor sparks |
| R7 | The blade never touches a trooper, or the opponent outside K-05 | QA-ANI-12 | brief |
| R8 | The pin hand starts at 10.30; the palm thrust peaks at 11.80; there is no gesture at 12.20 (the drop is a release of attention) | frame | the reactions are timed off these |

### 5.5 Declared slides, snaps, spins and impulses

| Kind | Actor | τ | Detail | Why |
|---|---|---|---|---|
| slide | target | 14.25–14.60 | `back`, 1.0 along +z, `out2` | K-06 skid (brief) |
| slide | t4 / t5 | 12.05–12.45 / 12.10–12.50 | `back`, 2.02 along −y (down the ribs), `out` | K-04: sliding down the wall |
| snap | target | 13.35–13.40 (real 14.10–14.15) | Root, Neck, Right, Left, RLeg, LLeg ≤ 45°, 3 frames | K-01 whiplash |
| snap | target | 18.55–18.60 (real 19.3667–19.4167) | Neck, Right, Left ≤ 45°, 3 frames | K-05 reaction entry (`Middle`) |
| snap | t3 | 620/60–623/60 | Neck, Right, Left ≤ 30° | seized |
| snap | t2 | 485/60–488/60 | Root, Neck, Right, Left ≤ 35° | blown back |
| snap | t4 / t5 | 12.05–12.10 / 12.10–12.15 | Neck, Right, Left ≤ 40° | wall impact |
| spin | target | 13.9333–14.25 | pitch 0 → 90 about local +X, 0.25 turn, `out` | the throw |
| spin | target | 18.55–19.2833 | pitch 0 → 90 (keys) | the collapse |
| spin | t3 | 623/60–10.55 | pitch 0 → −90 | the lift |
| spin | t4 / t5 | 712/60–12.05 / 11.90–12.10 | yaw → +90 / −90 | turning back-first to the wall |
| spin | t2 | 485/60–8.60 | pitch 0 → 90 | the fall behind C2 |
| impulse | target | 13.35 (inside the hold), 13.9333 (the flick), 14.25 (ground), 18.55 (inside the hold) | velocity steps | K-01, the Force throw, K-06, K-05 |
| impulse | t3 | 10.55 (ceiling), 12.8455 (floor) | velocity steps | K-03 and the landing |
| impulse | t4 / t5 | 712/60 and 12.05 / 11.90 and 12.10 | launch and wall | the push and K-04 |

The impulses outside hit-stops (the Force launches and the wall, ceiling and floor impacts) need the R-29 whitelist extended exactly as Battle Beast 324's open question 2 asks (Conflict 8).

### 5.6 Owner-standard proofs

- **Crouches and kneels.** Every pose with the root more than 0.6 below standing (the kneel at 1.80, `TG_SIT_UP`, `TR_AIM_KNEEL`, `TR_COWER`, `TR_SLUMP`; not `TG_LOAD` at 2.72) drops the root and pitches the legs at the hip into the torso. Hip roll is ≤ 10° on every one (kneel 4°, slump 8–10°), with no sideways splay (`R6 crouches and kicks owner standard`).
- **Planted feet never slide.** Every opponent and trooper plant is a hall point held for its whole window. The only motion of a planted contact is a declared slide (§5.5).
- **No twitches or pops.** Worst authored layer steps:
  - opponent: 11°/frame (charge arms) and 8.3°/frame (guard rise); 23°/frame inside the declared K-01 snap;
  - troopers: 15°/frame (T3's root in the lift, a declared spin) and ≤ 6°/frame otherwise.
- **Anticipation and settle.** A 0.20 s load before the charge; a 0.20 τ-s re-coil before the strike in the air; a 0.25 s guard raise and a 27-frame stillness before K-05; a 0.73 s collapse; every flinch settles over ≥ 0.30 s.

## 6. Target-scale adaptation (0.8–2.0 solved, 2.3–2.65 reported)

### 6.1 What changes with size, measured

Size changes three things:
- **K-01:** a bigger body comes closer to his palm.
- **The arcs:** the leap's and the throw's end points move.
- **K-05:** a kneeling giant's fists are out of his reach (6.4 high at s = 2).

The 323 axis scaling is wrong for airborne contacts (Battle Beast 324's finding), and the z-shell shift cannot fix a height problem. So every contact is solved around a fixed point of Vader's motion, which does not depend on s, and the opponent adapts (`Scale variants without stretching contact logic.md`, `Two-actor contact as a shared spatial solve.md`).

### 6.2 The rule (composer copy, at bind, ⟂C7)

`s = clamp(GetScale or Torso.Size.Y / 2, 0.8, 2.65)`. Then:

1. **Grounded segments.**
   - Root heights scale with s; the hall positions do not.
   - Plants scale about the root, so a bigger body takes a wider stance on the same spot.
   - The take-off root is (0.40, 3.05s, 33.50).
2. **K-01.**
   - From KC1 = (0.30, 3.75, 18.60), slide along +z until the nearest part is as far from his natural palm as at s = 1 (a bisection).
   - Then raise the root so the lowest part stays ≥ 0.5 off the floor.
3. **The leap.** `solveV0 = "KC"` with T 0.60 and g 60.
   - If the apex would exceed 13.2, g_eff = 60 − 22.2·(apexTop − 13.2), with a floor of 20.
   - That case is reported (`C3-SCALE-WARN LEAP`).
4. **K-05.** The receiver solve of §5.3 sets the bow, the kneel height and x/z.
5. **Rest and landing.**
   - Rest z = z_kneel − 0.625s, so the hips travel 1.6·s on the rise.
   - TL = (0.6, 0.5s, rest − 1.0); the skid stays 1.0.
6. **The throw.** T = 0.3167, from the launch to the locked oppLand.
   - vy0 and vx come from the end points.
   - The drag and vz0 make the touchdown speed 5.71 + 0.9·|vy|, so friction leaves exactly the skid's start speed.
7. **Collapse rest.** (x_kneel, 0.5s, z_kneel + 0.975s).
8. **Report, don't hide.**
   - The harness prints every gap, apex, tip depth and clearance.
   - It warns outside tolerance.
   - Only the declared leap flattening changes the motion.

**Cost:** about 650 light evaluations at bind, under 323's shell solve; the results can be cached per scale bucket.

### 6.3 Worked numbers (solved with `arcs.py`, `throw.py`, `k05u.py`)

**K-01 and the leap.**

| s | KC(s) root | Palm to nearest part | Fist to palm | Lowest / highest at KC | Leap v0 | Apex root | Apex highest part | Nearest hall part (KC / apex) |
|---|---|---|---|---|---|---|---|---|
| 0.8 | (0.30, 3.750, 18.449) | 3.25 | 4.37 | 1.23 / 5.46 | (−0.17, 20.18, −25.08) | (0.34, 5.83, 25.06) | 7.48 | 4.5 / 3.2 |
| **1.0** | **(0.30, 3.750, 18.600)** | **3.25** | **4.73** | **0.60 / 5.88** | **(−0.17, 19.17, −24.83)** | **(0.35, 6.11, 25.57)** | **8.17** | **4.0 / 2.9** |
| 1.3 | (0.30, 4.598, 18.763) | 3.20 | 5.67 | 0.50 / 7.37 | (−0.17, 19.06, −24.56) | (0.35, 6.99, 25.70) | 9.67 | 3.1 / 3.0 |
| 1.6 | (0.30, 5.544, 18.884) | 3.09 | 6.85 | 0.50 / 8.96 | (−0.17, 19.11, −24.36) | (0.35, 7.92, 25.74) | 11.22 | 2.3 / 2.3 |
| **2.0** | **(0.30, 6.805, 19.051)** | **3.09** | **8.62** | **0.50 / 11.07** | **(−0.17, 19.18, −24.08)** | **(0.35, 9.16, 25.80)** | **13.28** | **1.6 / 0.22 (crossbeam z 26)** |
| 2.3 | (0.30, 7.751, 19.205) | 2.95 | 10.05 | 0.50 / 12.66 | flattened, g_eff 23.8 | — | 13.2 (by the rule) | 0.49 (bulkhead beam) / 0.30 (warn) |
| 2.65 | (0.30, 8.855, 19.384) | 2.81 | 11.76 | 0.50 / 14.51 | — | — | — | **fails: the body is inside the ceiling** |

For C2's R1, the opponent's catch envelope (axis-aligned, six part boxes) is x −2.5…2.9, y 0.6…5.8, z 17.3…19.9 at s = 1, and x −5.3…5.5, y 0.5…10.8, z 16.4…21.7 at s = 2.0.

**The throw and the rest.**

| s | v0 (x, y, z) | Drag k (/s) | Touchdown vz / vy | TL root (τ 14.25) | Rest root (τ 14.60) | Nearest hall part in flight | Lying head top z |
|---|---|---|---|---|---|---|---|
| 0.8 | (0.95, −1.08, 57.59) | 2.79 | 23.8 / −20.1 | (0.6, 0.40, 30.56) | (0.6, 0.40, 31.56) | 1.86 (C2) | 33.16 |
| **1.0** | **(0.95, −0.76, 60.57)** | **2.99** | **23.5 / −19.8** | **(0.6, 0.50, 31.00)** | **(0.6, 0.50, 32.00)** | **1.79 (C2)** | **34.00** |
| 1.3 | (0.95, −2.97, 63.26) | 2.87 | 25.5 / −22.0 | (0.6, 0.65, 31.92) | (0.6, 0.65, 32.92) | 1.34 (C1) | 35.52 |
| 1.6 | (0.95, −5.48, 62.20) | 2.55 | 27.8 / −24.5 | (0.6, 0.80, 32.40) | (0.6, 0.80, 33.40) | 0.94 (C1) | 36.60 |
| **2.0** | **(0.95, −8.83, 59.44)** | **2.08** | **30.8 / −27.8** | **(0.6, 1.00, 32.84)** | **(0.6, 1.00, 33.84)** | **0.90 (C2)** | **37.84** |
| 2.3 | (0.95, −11.34, 57.02) | 1.73 | 33.0 / −30.3 | (0.6, 1.15, 33.12) | (0.6, 1.15, 34.12) | 0.69 (C1) | 38.72 |
| 2.65 | (0.95, −14.28, 53.55) | 1.28 | 35.7 / −33.3 | (0.6, 1.33, 33.32) | (0.6, 1.33, 34.32) | **−0.01 (bulkhead beam: head)** | 39.62 |

The throw reads the same at every supported size: it leaves at 57–63 studs/s and touches down at 24–31, with the body flat; bigger bodies are thrown more downward (vy0 negative) because they start higher.

**The kneel and K-05.**

| s | Bow p | Kneel root (τ 16.15–18.55) | `fist_R` vs W | Tip depth into the fist | Blade to head / torso / left arm | Highest part | Collapse rest root (τ 19.2833) | Its head top z |
|---|---|---|---|---|---|---|---|---|
| 0.8 | −12.5 (leans back) | (0.101, 1.84, 32.056) | 0.00 | 0.155 | 0.119 / 0.50 / 0.40 | 3.59 | (0.10, 0.40, 32.84) | 34.44 |
| **1.0** | **2.5** | **(0.001, 1.80, 32.625)** | **0.00** | **0.181** | **0.221 / 0.60 / 0.46** | **4.04** | **(0.00, 0.50, 33.60)** | **35.60** |
| 1.3 | 35.0 | (−0.148, 2.49, 33.734) | 0.00 | 0.157 | 0.418 / 0.84 / 0.59 | 5.15 | (−0.15, 0.65, 35.00) | 37.60 |
| 1.6 | 50.0 | (−0.298, 3.08, 34.401) | 0.00 | 0.135 | 0.575 / 1.10 / 0.76 | 5.84 | (−0.30, 0.80, 35.96) | 39.16 |
| **2.0** | **62.5** | **(−0.497, 3.85, 35.089)** | **0.00** | **0.113** | **0.765 / 1.44 / 0.98** | **6.58** | **(−0.50, 1.00, 37.04)** | **41.04** |
| 2.3 | 67.5 | (−0.647, 4.33, 35.557) | 0.00 | 0.092 | 0.834 / 1.70 / 1.15 | 7.28 | (−0.65, 1.15, 37.80) | 42.40 |
| 2.65 | 75.0 | (−0.821, 5.11, 35.976) | 0.00 | 0.073 | 0.794 / 2.00 / 1.35 | 8.16 | (−0.82, 1.33, 38.56) | **43.86 (inside the door, 43.0)** |

**Reading the tables.**
- **K-05 lands exactly at every scale** (the fist witness is on W by construction). The tip depth stays 0.07–0.18 (≤ 0.25), and the head clearance is ≥ 0.119 everywhere.
- **The bow is the adaptation.** A small opponent leans back with its fists high; a giant bows over its knee with its forearms over its bowed head, cowering, which is a strong image of defeat and keeps the stroke inside his reach. Every kneel's lowest corner is −0.06 (the plant tuck solve), and hip roll is 4°.
- **K-01** keeps the palm gap at 2.8–3.25 and the fist far from the palm. A bigger opponent hangs higher, so its feet stay 0.5 off the floor.
- **The catch is s-independent for Vader**; the clash frame's palm, helmet and blade positions do not move with the target (C1's QA-CAM-10 thirds use the opponent's torso centre, which rises 3.1 between s = 1 and 2.0: ⟂C1 to frame for the 2.0 case).

### 6.4 What changes on screen (notes for C1, C4 and C8)

- **0.8:** the opponent hangs higher at the catch and kneels upright with its fists high. No camera change.
- **1.3–1.6:** it bows 35–50° under its guard. The fists stay on W, but the back rises to 5.2–5.8, so S11 must include it (⟂C1).
- **2.0:**
  - It bows 62.5° (back at 6.6). Its catch torso is near y 6.8, so check S08/S09 headroom at 21:9 (⟂C1).
  - Its lying body reaches 5.2 from the door.
  - The K-05 sparks stay on W.
- **Costume:** capes under a lying back and weapons struck along with the guard are reported in §6.6, never hidden.

### 6.5 The known ceiling (2.3–2.65)

The hall is 13.5 high under its crossbeams and 12.90 under the bulkhead beam, and an R6 body is 5.0·s tall. So:
- **2.3** plays with two declared exceptions: the leap is flattened (g_eff 23.8, `C3-SCALE-WARN LEAP`) and the catch top passes 0.49 under the bulkhead beam. K-01 and K-05 hold; the throw clears.
- **2.65** cannot be posed in this corridor. Standing at the door it is 13.25 tall plus its head mesh; at the catch its top would be at 14.51; the throw puts its head into the bulkhead beam; its collapsed head ends inside the door. The harness reports `C3-SCALE-FAIL 2.65 HALL`.

The honest options for the lead (Conflict 9): report only (default, as the brief allows above 2.0), or a ⟂C7 `hallScaleCap = 2.4` that scales the double to 2.4 for the scene (the costume is unchanged, just smaller).

### 6.6 The scale test list (for C8)

Run the harness with a plain R6 double at 0.8, 1.0, 1.3, 1.6, 2.0, 2.3 and 2.65, then at 1.0 with three costume extremes: a cape (Superman), bulky armour (a Doomsday-style block avatar) and a held weapon (Joker's crowbar). Record:
- every K row's residual;
- QA-ANI-12 overlaps on the six R6 parts over 13.20–13.45 and 18.40–18.75;
- the K-05 tip depth and head clearance;
- the lowest corner at TL and at the K-12 rest;
- the hall clearance along the leap and the throw;
- stills at 14.05, 15.00 and 19.30 from the shot camera and from a −x side diagnostic camera;
- whether any prop visibly passes through Vader or the hall. A prop overlap is reported, never fixed by hiding a costume piece.

## 7. Clearance against the hall

All clearances are baked offline from the v120 builder (+3) and checked in G1 on the built stage (⟂C7). Nothing is raycast at runtime: the 323 oracle failed on box hulls.

| Body and moment | Nearest hall part | Clearance (s = 1) |
|---|---|---|
| Opponent at TG0 | the door face (z 43.0) | 2.75 behind its heels |
| The charge (12.25–12.75) | C1, C2 (x ±4.1) | ≥ 3.0 |
| The leap apex | crossbeam z 26 above (13.50); C2 beside | 5.3 above, 2.9 to C2 (0.22 to the crossbeam at s = 2.0) |
| K-01 | the console top (x −6.4…−8.0, y 5.15–5.45) | 3.96 (1.58 at 2.0; the bulkhead beam 0.49 at 2.3) |
| The throw | C2 / C1 | 1.79 |
| Lying at rest / the kneel | C1 (x −4.1) | 2.1 / ≥ 2.5 |
| T3 lifted | the crossbeam at z 14 during the last frame | ≥ 1.86 until 10.5333, then contact at z 10 (K-03) |
| T3 pinned | crossbeam z 10 (back, contact), panels z 8 and z 12 (head, legs) | 0 / 0.07 / 0.07–0.15 |
| T3 prone | the −x conduit | 2.06 |
| T4 / T5 in flight | ribs, console, C2 | ≥ 0.14 throughout; on the last frame before K-04 the near arm reaches the rib (the contact itself) |
| T4 / T5 at the wall | ribs (contact), rail, panels | 0 / 0.25 / 0.41 |
| T4 slumped | C2's front face (z 24.7) | 0.15 (its left sole) |
| T2 lying | C2's back face (z 26.7); the +x kick plate; the opponent's arms at rest | 0.7 / 0.17 / 0.40 |
| T1 / T2 aiming over the crates | C1 / C2 tops | 0.00 penetration (crates moved −0.3, kneel roots 2.75 / 2.50) |
| T1 cowering | C1 | 0.34 (root (−5.3, 1.70, 33.6)) |

The composer never pushes bodies apart at runtime. These are authoring guarantees checked by C8. A failure is fixed in the root keys or poses here, never by a runtime collision solver or by stretching a limb.

## 8. Data

Lua table literals in the 323 schema with the brief §9.3 deltas: hall space `"hall"`, body times in τ, real-time values converted (§0). Values are at s = 1; the composer applies §6.2 at bind. Comments are on their own lines. Fields marked ⟂C7 are new to the 324 composer copy: `bind`, `solveV0`, `drag`, `airborne`, `grounded`, `at = "pose"`, `bindBow`, `strike.blade`, `impulse` outside hit-stops, and the `bolts` and `extras` tables.

### 8.1 Target-only poses (`poses` child)

```lua
-- C3 target poses. Joint values {rx, ry, rz[, x, y, z]} in the game convention (brief 9.5), torso space, actor facing its own -z.
local TARGET_POSES = {
	-- 2.1 at the door: frightened guard, left foot leading
	TG_GUARD = { Root = {-6, 0, 2}, Neck = {-8, 0, 0}, Right = {118, 32, -30}, Left = {112, -30, 26}, RLeg = {-12, 0, 4}, LLeg = {14, 0, -4} },
	-- 2.1 after the ignition: fists higher, chin down, elbows in
	TG_GUARD_TIGHT = { Root = {-10, 0, 0}, Neck = {-14, 0, 0}, Right = {132, 40, -36}, Left = {126, -40, 32}, RLeg = {-14, 0, 4}, LLeg = {12, 0, -4} },
	-- 2.1 the decision: torso forward, strike arm drawn back, knees sunk
	TG_LOAD = { Root = {-18, 8, 0}, Neck = {14, -6, 0}, Right = {-20, 0, 40}, Left = {70, -20, 10}, RLeg = {-24, 0, 4, 0, 0.35, 0}, LLeg = {30, 0, -4, 0, 0.35, 0} },
	-- 2.2 charge strides
	TG_CHARGE_R = { Root = {-20, -6, 0}, Neck = {18, 6, 0}, Right = {-40, 0, 20}, Left = {60, 0, -15}, RLeg = {40, 0, 4}, LLeg = {-35, 0, -4} },
	TG_CHARGE_L = { Root = {-22, 6, 0}, Neck = {20, -6, 0}, Right = {55, 0, 20}, Left = {-40, 0, -15}, RLeg = {-38, 0, 4}, LLeg = {42, 0, -4} },
	-- 2.3 the leap: strike cocked over the shoulder, lead arm aiming, right leg trailing
	TG_LEAP_STRIKE = { Root = {-28, 10, 0}, Neck = {28, -8, 0}, Right = {200, 10, 22}, Left = {70, 0, -30}, RLeg = {-42, 0, 6}, LLeg = {28, 0, -6} },
	TG_LEAP_COCKED = { Root = {-22, 16, 0}, Neck = {26, -12, 0}, Right = {212, 14, 26}, Left = {80, 0, -34}, RLeg = {-36, 0, 6}, LLeg = {34, 0, -6} },
	-- 2.4 K-01: one-frame whiplash overshoot, then the held strain
	TG_CAUGHT_OVER = { Root = {18, 4, 0}, Neck = {-24, -4, 0}, Right = {176, 0, 30}, Left = {48, 0, -46}, RLeg = {-8, 0, 10}, LLeg = {18, 0, -10} },
	TG_CAUGHT = { Root = {12, 4, 0}, Neck = {-14, -4, 0}, Right = {188, 0, 26}, Left = {60, 0, -42}, RLeg = {-24, 0, 8}, LLeg = {6, 0, -8} },
	-- 2.5 the throw and the landing
	TG_THROWN = { Root = {0, 0, 0}, Neck = {-25, 0, 0}, Right = {120, 0, 25}, Left = {120, 0, -25}, RLeg = {40, 0, 6}, LLeg = {28, 0, -6} },
	TG_DOWN_PRE = { Root = {0, 0, 0}, Neck = {-10, 0, 0}, Right = {20, 0, 30}, Left = {20, 0, -30}, RLeg = {12, 0, 6}, LLeg = {6, 0, -6} },
	-- lying on the back (root pitch 90): arms in the floor plane, Shoulder X 0 keeps the arm tops out of the floor
	TG_DOWN = { Root = {0, 0, 0}, Neck = {-6, 0, 0}, Right = {0, 0, 22}, Left = {0, 0, -30}, RLeg = {6, 0, 6}, LLeg = {2, 0, -6} },
	TG_DOWN_JOLT = { Root = {0, 0, 0}, Neck = {-22, 0, 0}, Right = {8, 0, 38}, Left = {8, 0, -38}, RLeg = {26, 0, 8}, LLeg = {18, 0, -8} },
	-- 2.6 the rise (root pitch from the keys), the right palm pushing on the floor
	TG_SIT_UP = { Root = {-20, 0, 0}, Neck = {10, 0, 0}, Right = {-30, 0, 20}, Left = {40, 0, -20}, RLeg = {60, 0, 6}, LLeg = {20, 0, -6} },
	TG_KNEEL_RISE = { Root = {-18, 0, 0}, Neck = {12, 0, 0}, Right = {-10, 0, 24}, Left = {50, 0, -14}, RLeg = {-9.5, 0, 4, 0, 1.264, 0}, LLeg = {12.5, 0, -4, 0, 1.261, 0} },
	-- kneel on the right knee; Root X = -bow (bindBow); legs keep absolute -12 / +10 (relative = absolute + bow); tucks re-solved by the plants
	TG_KNEEL = { Root = {-2.5, 0, 0}, Neck = {6, 0, 0}, Right = {30, 0, 14}, Left = {40, 0, -12}, RLeg = {-9.5, 0, 4, 0, 1.264, 0}, LLeg = {12.5, 0, -4, 0, 1.261, 0} },
	-- 2.7 the guard: both fists side by side in front of the brow, knuckle faces up and forward (K-05 receiver)
	TG_GUARD_LOW = { Root = {-2.5, 0, 0}, Neck = {-12, 0, 0}, Right = {154, 50, -48}, Left = {154, -50, 48}, RLeg = {-9.5, 0, 4, 0, 1.264, 0}, LLeg = {12.5, 0, -4, 0, 1.261, 0} },
	-- the guard beaten open and down, head snapped back (under the Middle clip)
	TG_STRUCK = { Root = {14, 0, 0}, Neck = {24, 0, 0}, Right = {120, 20, 60}, Left = {110, -20, -60}, RLeg = {-9.5, 0, 4, 0, 1.264, 0}, LLeg = {12.5, 0, -4, 0, 1.261, 0} },
	-- 2.8 on its back, one knee raised, head turned to the wall, right arm thrown out
	TG_COLLAPSED = { Root = {0, 0, 0}, Neck = {-4, 25, 0}, Right = {0, 0, 55}, Left = {0, 0, -20}, RLeg = {24, 0, 8}, LLeg = {2, 0, -6} },
}
-- additive target accents (mode = "additive")
local TARGET_ADD = {
	TG_FLINCH = { Root = {6, -8, 0}, Neck = {-10, -20, 0}, Right = {12, 0, 6}, Left = {12, 0, -6} },
	TG_LOOK_UP = { Neck = {22, 0, 0} },
	TG_BREATH = { Root = {-3, 0, 0}, Neck = {2, 0, 0} },
}
```

### 8.2 Trooper poses (shared by `t1`…`t5`)

```lua
-- C3 trooper poses (generic R6 at scale 1, facing own -z). Aim arms are v120's solved rAim, re-measured: both fists meet the carbine.
local TROOPER_POSES = {
	TR_AIM_STAND = { Root = {-4, -24, 0, 0, -0.05, 0}, Neck = {-4, 22, 0}, Right = {91.2, 0, -61.9}, Left = {99.9, -3.5, 45.4}, RLeg = {-10, 0, 5}, LLeg = {12, 0, -5} },
	TR_AIM_KNEEL = { Root = {-4, -24, 0}, Neck = {-4, 22, 0}, Right = {91.2, 0, -61.9}, Left = {99.9, -3.5, 45.4}, RLeg = {16, 0, 5, 0, 0.45, 0}, LLeg = {-14, 0, -5, 0, 0.45, 0} },
	TR_SEIZED = { Root = {10, 0, 0}, Neck = {25, 0, 0}, Right = {30, 0, 50}, Left = {30, 0, -50}, RLeg = {-6, 0, 8}, LLeg = {4, 0, -8} },
	-- pinned face down (root pitch -90): back on the beam, arms spread in the ceiling plane
	TR_PINNED = { Root = {0, 0, 0}, Neck = {0, 0, 0}, Right = {0, 0, 70}, Left = {0, 0, -70}, RLeg = {-4, 0, 10}, LLeg = {-4, 0, -10} },
	TR_PINNED_STRAIN = { Root = {0, 0, 0}, Neck = {-10, 12, 0}, Right = {0, 0, 62}, Left = {4, 0, -74}, RLeg = {-10, 0, 12}, LLeg = {2, 0, -8} },
	TR_FALL = { Root = {0, 0, 0}, Neck = {10, 0, 0}, Right = {30, 0, 60}, Left = {30, 0, -60}, RLeg = {10, 0, 10}, LLeg = {-6, 0, -10} },
	TR_DOWN_PRONE = { Root = {0, 0, 0}, Neck = {0, 0, 0}, Right = {0, 0, 40}, Left = {0, 0, -35}, RLeg = {-4, 0, 8}, LLeg = {-2, 0, -8} },
	TR_BLOWN = { Root = {16, 0, 0}, Neck = {30, 0, 0}, Right = {100, 0, 50}, Left = {100, 0, -50}, RLeg = {40, 0, 6}, LLeg = {30, 0, -6} },
	TR_DOWN = { Root = {0, 0, 0}, Neck = {-6, 0, 0}, Right = {0, 0, 4}, Left = {0, 0, -12}, RLeg = {4, 0, 4}, LLeg = {2, 0, -6} },
	TR_THROWN = { Root = {8, 0, 0}, Neck = {-10, 0, 0}, Right = {20, 0, 12}, Left = {20, 0, -12}, RLeg = {20, 0, 6}, LLeg = {10, 0, -6} },
	TR_WALL_HIT = { Root = {14, 0, 0}, Neck = {-24, 0, 0}, Right = {10, 0, 10}, Left = {10, 0, -10}, RLeg = {14, 0, 6}, LLeg = {4, 0, -6} },
	TR_SLUMP = { Root = {10, 0, 0}, Neck = {-30, 0, 0}, Right = {52, 0, 16}, Left = {56, 0, -16}, RLeg = {84, 0, 8}, LLeg = {76, 0, -10} },
	TR_COWER = { Root = {-20, 0, 0}, Neck = {-30, 0, 0}, Right = {165, -30, -40}, Left = {165, 30, 40}, RLeg = {36, 0, 5, 0, 1.40, 0}, LLeg = {6, 0, -5, 0, 1.40, 0} },
}
local TROOPER_ADD = {
	TR_FLINCH = { Root = {6, 10, 0}, Neck = {-12, -25, 0}, Right = {-10, 0, 10}, Left = {-8, 0, -10} },
	TR_RECOIL = { Root = {3, 0, 0}, Right = {-6, 0, 0}, Left = {-6, 0, 0} },
}
```

### 8.3 `actors.target`

```lua
-- target child (C3). Hall space, tau, s = 1. The composer applies C3 section 6.2 at bind.
local TARGET = {
	witness = {
		fist_R = {"Right Arm", {0, -1, 0}}, fist_L = {"Left Arm", {0, -1, 0}},
		palm_R = {"Right Arm", {0, -1, 0}}, palm_L = {"Left Arm", {0, -1, 0}},
		sole_R = {"Right Leg", {0, -1, 0}}, sole_L = {"Left Leg", {0, -1, 0}},
		toe_R = {"Right Leg", {0, -1, -0.5}}, toe_L = {"Left Leg", {0, -1, -0.5}},
		chest = {"Torso", {0, 0.4, -0.5}}, back = {"Torso", {0, 0, 0.5}},
		head = {"Head", {0, 0, 0}}, chin = {"Head", {0, -0.6, -0.3}},
	},
	-- bind-time solves (C3 6.2): catch point, leap and throw velocities, the K-05 receiver, rest and collapse positions
	bind = {
		catch = { kc = {0.30, 3.75, 18.60}, along = {0, 0, 1}, palm = { actor = "vader", witness = "palm_L" }, tau = 13.35, minLowest = 0.5 },
		leap = { apexMax = 13.2, gMin = 20 },
		receiver = { tau = 18.55, witness = "fist_R", striker = { actor = "vader", blade = 3.75 }, bow = {-25, 75}, rootY = {1.80, 2.35},
			legAbs = { RLeg = -12, LLeg = 10 }, poses = {"TG_KNEEL_RISE", "TG_KNEEL", "TG_GUARD_LOW", "TG_STRUCK"}, tipMax = 0.25, headMin = 0.10, torsoMin = 0.40 },
		rest = { fromKneel = -0.625, tlBack = 1.0, collapse = 0.975, lyingY = 0.5 },
		throw = { mu = 0.9, skid = 1.0, skidT = 0.35 },
	},
	root = {
		-- R1: the door, the recoil, the decision and the charge (grounded: y scales with s, plants scale about the root)
		{ kind = "keys", space = "hall", grounded = true, t0 = 0.00, t1 = 12.75, keys = {
			{0.00, {0.60, 2.93, 39.00}, 0, 0, 0, "hold"}, {4.40, {0.60, 2.93, 39.00}, 0, 0, 0, "hold"},
			{4.65, {0.60, 2.93, 39.25}, 0, 0, 0, "smooth"}, {12.05, {0.60, 2.93, 39.25}, 0, 0, 0, "hold"},
			{12.25, {0.60, 2.72, 39.25}, 0, 0, 0, "smooth"}, {746 / 60, {0.70, 2.80, 37.85}, 0, 0, 0, "linear"},
			{755 / 60, {0.45, 2.66, 35.65}, 0, 0, 0, "linear"},
			{12.75, {0.40, 3.05, 33.50}, 0, 0, 0, "linear", vel = {-0.17, 19.17, -24.83}} } },
		-- R2: the leap (ballistic in tau, gCine 60), ends exactly at KC (C3 2.3)
		{ kind = "ballistic", space = "hall", airborne = true, t0 = 12.75, t1 = 13.35, p0 = "auto", v0 = {-0.17, 19.17, -24.83},
			g = {0, -60, 0}, rot0 = {0, 0, 0}, spin = { axis = {1, 0, 0}, turns = 0, ease = "linear" }, orient = "spin", solveV0 = "KC" },
		-- R3: K-01, stopped dead (velocity step inside the hold), held at KC until the throw
		{ kind = "keys", space = "hall", airborne = true, impulse = true, t0 = 13.35, t1 = 836 / 60, keys = {
			{13.35, {0.30, 3.75, 18.60}, 0, 0, 0, "hold", bind = "kc"}, {836 / 60, {0.30, 3.75, 18.60}, 0, 0, 0, "hold", bind = "kc"} } },
		-- R4: the throw: ballistic with declared drag, launched 2 frames after the flick, tipping onto its back
		{ kind = "ballistic", space = "hall", airborne = true, impulse = true, t0 = 836 / 60, t1 = 14.25, p0 = "auto", v0 = {0.95, -0.76, 60.57},
			drag = {0, 0, 2.99}, g = {0, -60, 0}, rot0 = {0, 0, 0}, spin = { axis = {1, 0, 0}, turns = 0.25, ease = "out" }, orient = "spin", solveV0 = "TL" },
		-- R5: K-06 touchdown (ground impulse) and the declared 1.0 skid
		{ kind = "keys", space = "hall", impulse = true, t0 = 14.25, t1 = 14.60, keys = {
			{14.25, {0.60, 0.50, 31.00}, 0, 90, 0, "hold", bind = "tl"}, {14.60, {0.60, 0.50, 32.00}, 0, 90, 0, "out2", bind = "rest"} } },
		-- R6: dazed, the rise to one knee, kneeling
		{ kind = "keys", space = "hall", t0 = 14.60, t1 = 18.55, keys = {
			{14.60, {0.60, 0.50, 32.00}, 0, 90, 0, "hold", bind = "rest"}, {15.45, {0.60, 0.50, 32.00}, 0, 90, 0, "hold", bind = "rest"},
			{15.70, {0.45, 1.05, 32.35}, 0, 45, 0, "smooth", bind = "rise1"}, {15.95, {0.15, 1.55, 32.55}, 0, 12, 0, "smooth", bind = "rise2"},
			{16.15, {0.00, 1.80, 32.625}, 0, 0, 0, "smooth", bind = "kneel"}, {18.55, {0.00, 1.80, 32.625}, 0, 0, 0, "hold", bind = "kneel"} } },
		-- R7: K-05 and the collapse onto its back (the velocity step sits inside the K-05 hold)
		{ kind = "keys", space = "hall", impulse = true, t0 = 18.55, t1 = 1451 / 60, keys = {
			{18.55, {0.00, 1.80, 32.625}, 0, 0, 0, "hold", bind = "kneel"}, {18.70, {0.00, 1.66, 33.00}, 0, 25, 0, "in", bind = "fall1"},
			{18.95, {0.00, 1.12, 33.45}, 0, 65, 0, "in", bind = "fall2"}, {1157 / 60, {0.00, 0.50, 33.60}, 0, 90, 0, "in", bind = "collapse"},
			{1451 / 60, {0.00, 0.50, 33.60}, 0, 90, 0, "hold", bind = "collapse"} } },
	},
	body = {
		{ kind = "keys", t0 = 0.00, t1 = 1451 / 60, mode = "override", mask = "full", blendIn = 0, blendOut = 0, keys = {
			{0.00, pose = "TG_GUARD", ease = "hold"}, {4.40, pose = "TG_GUARD", ease = "hold"}, {4.60, pose = "TG_GUARD_TIGHT", ease = "smooth"},
			{12.05, pose = "TG_GUARD_TIGHT", ease = "hold"}, {12.25, pose = "TG_LOAD", ease = "smooth"},
			{746 / 60, pose = "TG_CHARGE_R", ease = "smooth"}, {755 / 60, pose = "TG_CHARGE_L", ease = "smooth"},
			{12.75, pose = "TG_LEAP_STRIKE", ease = "smooth"}, {13.05, pose = "TG_LEAP_COCKED", ease = "smooth"},
			{13.25, pose = "TG_LEAP_COCKED", ease = "hold"}, {13.35, pose = "TG_LEAP_STRIKE", ease = "smooth"},
			{802 / 60, pose = "TG_CAUGHT_OVER", ease = "linear"}, {13.40, pose = "TG_CAUGHT", ease = "smooth"},
			{836 / 60, pose = "TG_CAUGHT", ease = "hold"}, {13.95, pose = "TG_THROWN", ease = "out"},
			{853 / 60, pose = "TG_DOWN_PRE", ease = "smooth"}, {14.25, pose = "TG_DOWN", ease = "linear"},
			{859 / 60, pose = "TG_DOWN_JOLT", ease = "out"}, {14.45, pose = "TG_DOWN", ease = "smooth"},
			{15.45, pose = "TG_DOWN", ease = "hold"}, {15.70, pose = "TG_SIT_UP", ease = "smooth"},
			{15.95, pose = "TG_KNEEL_RISE", ease = "smooth"}, {16.15, pose = "TG_KNEEL", ease = "smooth"},
			{17.85, pose = "TG_KNEEL", ease = "hold"}, {18.10, pose = "TG_GUARD_LOW", ease = "smooth"},
			{18.55, pose = "TG_GUARD_LOW", ease = "hold"}, {1118 / 60, pose = "TG_STRUCK", ease = "out"},
			{1157 / 60, pose = "TG_COLLAPSED", ease = "smooth"}, {1451 / 60, pose = "TG_COLLAPSED", ease = "hold"} } },
		-- the head scan into the dark (B1), stopping at the first breath
		{ kind = "keys", t0 = 0.30, t1 = 2.95, mode = "additive", mask = "head", blendIn = 0.10, blendOut = 0.15, keys = {
			{0.30, pose = { Neck = {0, 0, 0} }, ease = "hold"}, {1.20, pose = { Neck = {0, 14, 0} }, ease = "smooth"},
			{1.95, pose = { Neck = {0, -10, 0} }, ease = "smooth"}, {2.45, pose = { Neck = {0, 6, 0} }, ease = "smooth"},
			{2.80, pose = { Neck = {0, 0, 0} }, ease = "smooth"} } },
		-- weight shifts (roll only, feet planted)
		{ kind = "keys", t0 = 0.30, t1 = 2.95, mode = "additive", mask = {"Root"}, blendIn = 0.10, blendOut = 0.15, keys = {
			{0.30, pose = { Root = {0, 0, 1.5} }, ease = "smooth"}, {1.60, pose = { Root = {0, 0, -1.5} }, ease = "smooth"},
			{2.50, pose = { Root = {0, 0, 1.0} }, ease = "smooth"}, {2.80, pose = { Root = {0, 0, 0} }, ease = "smooth"} } },
		-- flinch at the D3 crate impact, the look up at T3, the small flinch at T4's flight
		{ kind = "keys", t0 = 485 / 60, t1 = 8.45, mode = "additive", mask = "full", blendIn = 0.10, blendOut = 0.25, keys = {
			{485 / 60, pose = "TG_FLINCH", ease = "out"}, {8.45, pose = "TG_FLINCH", ease = "hold"} } },
		{ kind = "keys", t0 = 10.45, t1 = 10.95, mode = "additive", mask = "head", blendIn = 0.15, blendOut = 0.30, keys = {
			{10.45, pose = "TG_LOOK_UP", ease = "smooth"}, {10.95, pose = "TG_LOOK_UP", ease = "hold"} } },
		{ kind = "keys", t0 = 11.90, t1 = 12.05, mode = "additive", mask = "full", weight = 0.6, blendIn = 0.05, blendOut = 0.10, keys = {
			{11.90, pose = "TG_FLINCH", ease = "out"}, {12.05, pose = "TG_FLINCH", ease = "hold"} } },
		-- the strain look into the mask during the hold
		{ kind = "keys", t0 = 13.45, t1 = 836 / 60, mode = "additive", mask = "head", blendIn = 0.30, blendOut = 0.03, keys = {
			{13.45, pose = { Neck = {10, 0, 0} }, ease = "smooth"}, {836 / 60, pose = { Neck = {10, 0, 0} }, ease = "hold"} } },
		-- the one weak breath at the end (real 21.80-22.60)
		{ kind = "keys", t0 = 1259 / 60, t1 = 1307 / 60, mode = "additive", mask = {"Root", "Neck"}, blendIn = 0, blendOut = 0, keys = {
			{1259 / 60, pose = { Root = {0, 0, 0} }, ease = "hold"}, {1283 / 60, pose = "TG_BREATH", ease = "smooth"},
			{1307 / 60, pose = { Root = {0, 0, 0} }, ease = "smooth"} } },
		{ kind = "clip", src = "HitPack323/Stunned", t0 = 14.60, t1 = 15.45, from = 0, speed = 1, loop = true, mask = "head", weight = 0.4, blendIn = 0.30, blendOut = 0.20 },
		{ kind = "clip", src = "HitPack323/Middle", t0 = 18.55, t1 = 19.32, from = 0, speed = 0.65, mask = {"Neck", "Right", "Left"}, weight = 1, blendIn = 0.06, blendOut = 0.15 },
		{ kind = "noise", t0 = 0.00, t1 = 2.80, joints = {"Root"}, amp = 0.8, hz = 0.55, seed = 61 },
		{ kind = "noise", t0 = 2.80, t1 = 12.05, joints = {"Root"}, amp = 0.4, hz = 0.35, seed = 62 },
		{ kind = "noise", t0 = 13.40, t1 = 836 / 60, joints = {"Root", "Neck", "Right", "Left"}, amp = 1.5, hz = 6, seed = 63 },
		{ kind = "noise", t0 = 14.60, t1 = 15.45, joints = {"Root"}, amp = 0.5, hz = 0.3, seed = 64 },
		{ kind = "noise", t0 = 16.15, t1 = 17.85, joints = {"Root"}, amp = 1.0, hz = 0.6, seed = 65 },
		{ kind = "noise", t0 = 1157 / 60, t1 = 1451 / 60, joints = {"Root"}, amp = 0.4, hz = 0.25, seed = 66 },
	},
	cons = {
		{ kind = "plant", foot = "RLeg", witness = "sole", space = "hall", at = {1.35, 0, 39.75}, t0 = 0.00, t1 = 736 / 60, blendIn = 0, blendOut = 0.03 },
		{ kind = "plant", foot = "LLeg", witness = "sole", space = "hall", at = {0.05, 0, 38.80}, t0 = 0.00, t1 = 265 / 60, blendIn = 0, blendOut = 0.03 },
		{ kind = "plant", foot = "LLeg", witness = "sole", space = "hall", at = {0.15, 0, 39.30}, t0 = 4.60, t1 = 12.45, blendIn = 0.03, blendOut = 0.03 },
		{ kind = "plant", foot = "RLeg", witness = "sole", space = "hall", at = {0.85, 0, 37.40}, t0 = 746 / 60, t1 = 12.60, blendIn = 0.03, blendOut = 0.03 },
		{ kind = "plant", foot = "LLeg", witness = "sole", space = "hall", at = {0.10, 0, 34.60}, t0 = 755 / 60, t1 = 12.70, blendIn = 0.03, blendOut = 0 },
		{ kind = "plant", foot = "LLeg", witness = "toe", space = "hall", at = "auto", t0 = 12.70, t1 = 763 / 60, blendIn = 0, blendOut = 0.02 },
		{ kind = "hand", limb = "Right", witness = "palm_R", space = "hall", at = "auto", t0 = 15.62, t1 = 15.95, blendIn = 0.05, blendOut = 0.08 },
		{ kind = "plant", foot = "RLeg", witness = "sole", space = "hall", at = {0.64, 0, 33.04}, bind = "kneel", t0 = 16.05, t1 = 18.55, blendIn = 0.10, blendOut = 0 },
		{ kind = "plant", foot = "LLeg", witness = "sole", space = "hall", at = {-0.64, 0, 32.26}, bind = "kneel", t0 = 16.05, t1 = 18.55, blendIn = 0.10, blendOut = 0 },
		{ kind = "look", at = { actor = "vader", witness = "head" }, lead = 4, maxYaw = 40, maxPitch = 20, rootShare = 0, t0 = 4.30, t1 = 10.45, blendIn = 0.15, blendOut = 0.10 },
		{ kind = "look", at = { actor = "t3", witness = "head" }, weight = 0.7, lead = 3, maxYaw = 40, maxPitch = 60, rootShare = 0, t0 = 10.45, t1 = 10.85, blendIn = 0.10, blendOut = 0.15 },
		{ kind = "look", at = { actor = "vader", witness = "head" }, lead = 4, maxYaw = 50, maxPitch = 60, rootShare = 0, t0 = 10.85, t1 = 836 / 60, blendIn = 0.15, blendOut = 0.05 },
		{ kind = "look", at = { actor = "vader", witness = "head" }, weight = 0.5, lead = 6, maxYaw = 50, maxPitch = 40, rootShare = 0, t0 = 15.05, t1 = 15.45, blendIn = 0.20, blendOut = 0.10 },
		{ kind = "look", at = { actor = "vader", witness = "head" }, lead = 4, maxYaw = 50, maxPitch = 45, rootShare = 0, t0 = 15.45, t1 = 17.85, blendIn = 0.20, blendOut = 0.15 },
		{ kind = "look", at = { actor = "vader", witness = "grip" }, lead = 2, maxYaw = 40, maxPitch = 60, rootShare = 0, t0 = 17.85, t1 = 18.55, blendIn = 0.10, blendOut = 0.05 },
	},
}
-- Vader's K-05 strike (C3 owns; C2 pastes into actors.vader.cons). The blade is the striking limb, measured 3.75 from the grip.
local VADER_CONTACT_CONS = {
	{ kind = "strike", limb = "Right", blade = 3.75, at = { actor = "target", witness = "fist_R" }, t = 18.55, window = 0.12, window2 = 0.10, hold = 0, t0 = 18.43, t1 = 18.65 },
}
```

### 8.4 `actors.t1`…`actors.t5` (extras: keys/ballistic roots, keys/noise layers, plant/look constraints only)

```lua
-- extras child (C3). Hall space, tau, scale 1. Plants "pose" = FK of the layer pose at t0 (C7 extras rule); aim yaw rides an additive Root Y layer.
local EXTRAS = {
	t1 = {
		witness = { muzzle = {"Right Arm", {0.84, -2.22, -0.15}}, back = {"Torso", {0, 0, 0.5}}, head = {"Head", {0, 0, 0}} },
		root = {
			{ kind = "keys", space = "hall", t0 = 0, t1 = 1451 / 60, keys = {
				{0.00, {-5.30, 2.75, 32.80}, 4.7, 0, 0, "hold"}, {725 / 60, {-5.30, 2.75, 32.80}, 4.7, 0, 0, "hold"},
				{12.40, {-5.30, 1.70, 33.60}, 0, 0, 0, "smooth"}, {1451 / 60, {-5.30, 1.70, 33.60}, 0, 0, 0, "hold"} } },
		},
		body = {
			{ kind = "keys", t0 = 0, t1 = 1451 / 60, mode = "override", mask = "full", keys = {
				{0.00, pose = "TR_AIM_KNEEL", ease = "hold"}, {725 / 60, pose = "TR_AIM_KNEEL", ease = "hold"},
				{12.40, pose = "TR_COWER", ease = "smooth"}, {1451 / 60, pose = "TR_COWER", ease = "hold"} } },
			{ kind = "keys", t0 = 265 / 60, t1 = 4.80, mode = "additive", mask = "full", blendIn = 0.05, blendOut = 0.30, keys = {
				{265 / 60, pose = "TR_FLINCH", ease = "out"}, {4.80, pose = "TR_FLINCH", ease = "hold"} } },
			{ kind = "keys", t0 = 7.05, t1 = 7.15, mode = "additive", mask = "upper", blendIn = 0.017, blendOut = 0.08, keys = { {7.0667, pose = "TR_RECOIL", ease = "out"} } },
			{ kind = "keys", t0 = 8.25, t1 = 8.35, mode = "additive", mask = "upper", blendIn = 0.017, blendOut = 0.08, keys = { {8.2667, pose = "TR_RECOIL", ease = "out"} } },
			{ kind = "keys", t0 = 10.95, t1 = 11.05, mode = "additive", mask = "upper", blendIn = 0.017, blendOut = 0.08, keys = { {10.9667, pose = "TR_RECOIL", ease = "out"} } },
			{ kind = "noise", t0 = 0, t1 = 725 / 60, joints = {"Root", "Neck"}, amp = 0.8, hz = 1.1, seed = 51 },
			{ kind = "noise", t0 = 12.40, t1 = 1451 / 60, joints = {"Root"}, amp = 0.6, hz = 1.6, seed = 56 },
		},
		cons = {
			{ kind = "plant", foot = "RLeg", witness = "sole", space = "hall", at = {-4.46, 0, 32.68}, t0 = 0, t1 = 725 / 60, blendIn = 0, blendOut = 0.05 },
			{ kind = "plant", foot = "LLeg", witness = "sole", space = "hall", at = {-6.09, 0, 33.23}, t0 = 0, t1 = 725 / 60, blendIn = 0, blendOut = 0.05 },
			{ kind = "plant", foot = "RLeg", witness = "sole", space = "hall", at = {-4.62, 0, 32.90}, t0 = 12.40, t1 = 1451 / 60, blendIn = 0.08, blendOut = 0 },
			{ kind = "plant", foot = "LLeg", witness = "sole", space = "hall", at = {-5.98, 0, 33.95}, t0 = 12.40, t1 = 1451 / 60, blendIn = 0.08, blendOut = 0 },
		},
	},
	t2 = {
		witness = { muzzle = {"Right Arm", {0.84, -2.22, -0.15}}, back = {"Torso", {0, 0, 0.5}}, head = {"Head", {0, 0, 0}} },
		root = {
			{ kind = "keys", space = "hall", t0 = 0, t1 = 1451 / 60, keys = {
				{0.00, {5.20, 2.50, 27.80}, -6.5, 0, 0, "hold"}, {485 / 60, {5.20, 2.50, 27.80}, -6.5, 0, 0, "hold"},
				{8.25, {5.25, 1.75, 28.40}, -6.5, 30, 0, "out"}, {8.45, {5.35, 0.95, 29.60}, -3, 70, 0, "smooth"},
				{8.60, {5.40, 0.50, 30.40}, 0, 90, 0, "in"}, {1451 / 60, {5.40, 0.50, 30.40}, 0, 90, 0, "hold"} } },
		},
		body = {
			{ kind = "keys", t0 = 0, t1 = 1451 / 60, mode = "override", mask = "full", keys = {
				{0.00, pose = "TR_AIM_KNEEL", ease = "hold"}, {485 / 60, pose = "TR_AIM_KNEEL", ease = "hold"},
				{8.25, pose = "TR_BLOWN", ease = "out"}, {8.60, pose = "TR_DOWN", ease = "smooth"}, {1451 / 60, pose = "TR_DOWN", ease = "hold"} } },
			{ kind = "keys", t0 = 4.40, t1 = 4.75, mode = "additive", mask = "full", blendIn = 0.05, blendOut = 0.30, keys = { {4.40, pose = "TR_FLINCH", ease = "out"} } },
			{ kind = "keys", t0 = 7.45, t1 = 7.55, mode = "additive", mask = "upper", blendIn = 0.017, blendOut = 0.08, keys = { {7.4667, pose = "TR_RECOIL", ease = "out"} } },
			{ kind = "noise", t0 = 0, t1 = 485 / 60, joints = {"Root", "Neck"}, amp = 0.8, hz = 1.1, seed = 52 },
		},
		cons = {
			{ kind = "plant", foot = "RLeg", witness = "sole", space = "hall", at = {6.05, 0, 27.83}, t0 = 0, t1 = 485 / 60, blendIn = 0, blendOut = 0.03 },
			{ kind = "plant", foot = "LLeg", witness = "sole", space = "hall", at = {4.35, 0, 28.05}, t0 = 0, t1 = 485 / 60, blendIn = 0, blendOut = 0.03 },
		},
	},
	t3 = {
		witness = { muzzle = {"Right Arm", {0.84, -2.22, -0.15}}, back = {"Torso", {0, 0, 0.5}}, head = {"Head", {0, 0, 0}} },
		root = {
			{ kind = "keys", space = "hall", t0 = 0, t1 = 10.55, keys = {
				{0.00, {-2.40, 2.95, 15.50}, -4.5, 0, 0, "hold"}, {623 / 60, {-2.40, 2.95, 15.50}, -4.5, 0, 0, "hold"},
				{10.45, {-2.30, 4.60, 15.20}, -2, -15, 0, "in2"}, {10.50, {-2.00, 8.40, 13.40}, 0, -55, 0, "linear"},
				{10.55, {-1.60, 13.00, 10.00}, 0, -90, 0, "in2"} } },
			-- K-03: pinned to the crossbeam underside (velocity step on contact), then held
			{ kind = "keys", space = "hall", impulse = true, t0 = 10.55, t1 = 12.20, keys = {
				{10.55, {-1.60, 13.00, 10.00}, 0, -90, 0, "hold"}, {12.20, {-1.60, 13.00, 10.00}, 0, -90, 0, "hold"} } },
			-- released out of focus: free fall from rest with a small drift, prone landing (ground impulse)
			{ kind = "ballistic", space = "hall", t0 = 12.20, t1 = 12.8455, p0 = "auto", v0 = {-2.0, 0, -2.6}, g = {0, -60, 0},
				rot0 = {0, -90, 0}, spin = { axis = {1, 0, 0}, turns = 0, ease = "linear" }, orient = "spin" },
			{ kind = "keys", space = "hall", impulse = true, t0 = 12.8455, t1 = 1451 / 60, keys = {
				{12.8455, {-2.89, 0.50, 8.32}, 0, -90, 0, "hold"}, {1451 / 60, {-2.89, 0.50, 8.32}, 0, -90, 0, "hold"} } },
		},
		body = {
			{ kind = "keys", t0 = 0, t1 = 1451 / 60, mode = "override", mask = "full", keys = {
				{0.00, pose = "TR_AIM_STAND", ease = "hold"}, {620 / 60, pose = "TR_AIM_STAND", ease = "hold"},
				{623 / 60, pose = "TR_SEIZED", ease = "out"}, {10.55, pose = "TR_PINNED", ease = "in"},
				{10.85, pose = "TR_PINNED_STRAIN", ease = "smooth"}, {11.15, pose = "TR_PINNED", ease = "smooth"},
				{11.45, pose = "TR_PINNED_STRAIN", ease = "smooth"}, {11.75, pose = "TR_PINNED", ease = "smooth"},
				{12.05, pose = "TR_PINNED_STRAIN", ease = "smooth"}, {12.20, pose = "TR_PINNED", ease = "smooth"},
				{12.45, pose = "TR_FALL", ease = "smooth"}, {12.8455, pose = "TR_DOWN_PRONE", ease = "in"}, {1451 / 60, pose = "TR_DOWN_PRONE", ease = "hold"} } },
			-- aim yaw (additive Root Y = shot yaw - base -4.5): B02 -0.4, B06 -11.5, B10 1.5, B12 -16.7, B14 4.3
			{ kind = "keys", t0 = 6.30, t1 = 10.10, mode = "additive", mask = {"Root"}, blendIn = 0.15, blendOut = 0.20, keys = {
				{6.45, pose = { Root = {0, 4.1, 0} }, ease = "smooth"}, {7.10, pose = { Root = {0, -7.0, 0} }, ease = "smooth"},
				{8.30, pose = { Root = {0, 6.0, 0} }, ease = "smooth"}, {9.00, pose = { Root = {0, -12.2, 0} }, ease = "smooth"},
				{9.75, pose = { Root = {0, 8.8, 0} }, ease = "smooth"} } },
			{ kind = "keys", t0 = 260 / 60, t1 = 4.70, mode = "additive", mask = "full", blendIn = 0.05, blendOut = 0.30, keys = { {260 / 60, pose = "TR_FLINCH", ease = "out"} } },
			{ kind = "keys", t0 = 6.53, t1 = 6.63, mode = "additive", mask = "upper", blendIn = 0.017, blendOut = 0.08, keys = { {6.55, pose = "TR_RECOIL", ease = "out"} } },
			{ kind = "keys", t0 = 7.22, t1 = 7.32, mode = "additive", mask = "upper", blendIn = 0.017, blendOut = 0.08, keys = { {7.2333, pose = "TR_RECOIL", ease = "out"} } },
			{ kind = "keys", t0 = 8.40, t1 = 8.50, mode = "additive", mask = "upper", blendIn = 0.017, blendOut = 0.08, keys = { {8.4167, pose = "TR_RECOIL", ease = "out"} } },
			{ kind = "keys", t0 = 9.12, t1 = 9.22, mode = "additive", mask = "upper", blendIn = 0.017, blendOut = 0.08, keys = { {9.1333, pose = "TR_RECOIL", ease = "out"} } },
			{ kind = "keys", t0 = 9.85, t1 = 9.95, mode = "additive", mask = "upper", blendIn = 0.017, blendOut = 0.08, keys = { {9.8667, pose = "TR_RECOIL", ease = "out"} } },
			{ kind = "noise", t0 = 0, t1 = 620 / 60, joints = {"Root", "Neck"}, amp = 0.8, hz = 1.1, seed = 53 },
		},
		cons = {
			{ kind = "plant", foot = "RLeg", witness = "sole", space = "hall", at = "pose", t0 = 0, t1 = 623 / 60, blendIn = 0, blendOut = 0.03 },
			{ kind = "plant", foot = "LLeg", witness = "sole", space = "hall", at = "pose", t0 = 0, t1 = 623 / 60, blendIn = 0, blendOut = 0.03 },
			{ kind = "look", at = { actor = "vader", witness = "head" }, weight = 0.6, lead = 4, maxYaw = 30, maxPitch = 45, rootShare = 0, t0 = 10.60, t1 = 12.15, blendIn = 0.15, blendOut = 0.10 },
		},
	},
	t4 = {
		witness = { muzzle = {"Right Arm", {0.84, -2.22, -0.15}}, back = {"Torso", {0, 0, 0.5}}, backHigh = {"Torso", {0, 0.6, 0.5}}, head = {"Head", {0, 0, 0}} },
		root = {
			{ kind = "keys", space = "hall", t0 = 0, t1 = 712 / 60, keys = {
				{0.00, {2.60, 2.95, 19.00}, 8.7, 0, 0, "hold"}, {712 / 60, {2.60, 2.95, 19.00}, 8.7, 0, 0, "hold"} } },
			-- the push: Force impulse into a ballistic arc, back-first into the ribs (K-04 at 12.05)
			{ kind = "ballistic", space = "hall", impulse = true, t0 = 712 / 60, t1 = 12.05, p0 = "auto", v0 = {23.70, 9.05, 22.91}, g = {0, -60, 0},
				rot0 = {8.7, 0, 0}, spin = { axis = {0, 1, 0}, turns = 0.2258, ease = "out" }, orient = "spin" },
			-- the wall (impulse), the declared slide down the ribs, the slump
			{ kind = "keys", space = "hall", impulse = true, t0 = 12.05, t1 = 1451 / 60, keys = {
				{12.05, {6.945, 3.60, 23.20}, 90, 0, 0, "hold"}, {12.45, {6.85, 1.58, 23.20}, 90, 0, 0, "out"},
				{1451 / 60, {6.85, 1.58, 23.20}, 90, 0, 0, "hold"} } },
		},
		body = {
			{ kind = "keys", t0 = 0, t1 = 1451 / 60, mode = "override", mask = "full", keys = {
				{0.00, pose = "TR_AIM_STAND", ease = "hold"}, {712 / 60, pose = "TR_AIM_STAND", ease = "hold"},
				{11.95, pose = "TR_THROWN", ease = "out"}, {12.05, pose = "TR_WALL_HIT", ease = "in"},
				{12.45, pose = "TR_SLUMP", ease = "smooth"}, {1451 / 60, pose = "TR_SLUMP", ease = "hold"} } },
			-- aim yaw (additive Root Y = shot yaw - base 8.7): B01 0.7, B04 14.0, B08 5.9, B11 0.5, B13 17.5, B16 0.0, B18 3.1
			{ kind = "keys", t0 = 6.30, t1 = 11.60, mode = "additive", mask = {"Root"}, blendIn = 0.15, blendOut = 0.15, keys = {
				{6.40, pose = { Root = {0, -8.0, 0} }, ease = "smooth"}, {6.78, pose = { Root = {0, 5.3, 0} }, ease = "smooth"},
				{7.75, pose = { Root = {0, -2.8, 0} }, ease = "smooth"}, {8.65, pose = { Root = {0, -8.2, 0} }, ease = "smooth"},
				{9.45, pose = { Root = {0, 8.8, 0} }, ease = "smooth"}, {10.80, pose = { Root = {0, -8.7, 0} }, ease = "smooth"},
				{11.33, pose = { Root = {0, -5.6, 0} }, ease = "smooth"} } },
			{ kind = "keys", t0 = 4.35, t1 = 4.70, mode = "additive", mask = "full", blendIn = 0.05, blendOut = 0.30, keys = { {4.35, pose = "TR_FLINCH", ease = "out"} } },
			{ kind = "keys", t0 = 482 / 60, t1 = 8.35, mode = "additive", mask = "full", weight = 0.8, blendIn = 0.05, blendOut = 0.25, keys = { {482 / 60, pose = "TR_FLINCH", ease = "out"} } },
			{ kind = "keys", t0 = 10.40, t1 = 10.80, mode = "additive", mask = "full", weight = 0.6, blendIn = 0.05, blendOut = 0.30, keys = { {10.40, pose = "TR_FLINCH", ease = "out"} } },
			{ kind = "noise", t0 = 0, t1 = 712 / 60, joints = {"Root", "Neck"}, amp = 0.8, hz = 1.1, seed = 54 },
		},
		cons = {
			{ kind = "plant", foot = "RLeg", witness = "sole", space = "hall", at = "pose", t0 = 0, t1 = 712 / 60, blendIn = 0, blendOut = 0.02 },
			{ kind = "plant", foot = "LLeg", witness = "sole", space = "hall", at = "pose", t0 = 0, t1 = 712 / 60, blendIn = 0, blendOut = 0.02 },
		},
	},
}
-- t5 = t4 mirrored in x with these differences (written out in full by C7's generator, gen_data):
--   home (-3.0, 2.95, 21.0), base yaw 7.0, aim keys from B03 18.4 (6.55), B15 -2.4 (10.58), B17 -2.3 (11.05), B19 -4.5 (11.58);
--   flinch 262/60; push lift-off 11.90, v0 (-19.73, 9.25, 15.00), spin about +Y to yaw -90 (turns -0.2694), K-04 at 12.10;
--   wall (-6.945, 3.60, 24.00), slide to the slump (-6.85, 1.58, 24.00) by 12.50; recoils at 6.58, 10.62, 11.10, 11.62.
```

Trooper recoil keys sit one frame after each fire time. The aim-yaw layers interpolate between shots at ≤ 1.2°/frame. T4's flight spin is 81.3° (from 8.7 to 90) = 0.2258 of a turn; T5's is −97° (from 7.0 to −90) = −0.2694.

### 8.5 `bolts`

```lua
-- bolts (C3 4.1). Times in tau (= real here). fire and outDir are re-solved at bind from C2's blade (C3 4.2); impacts are fixed.
local BOLTS = {
	speed = 96, outSpeed = 122,
	{ id = "B01", from = { actor = "t4", witness = "muzzle" }, fire = 6.45, aim = {2.4, 6.6, "vader+0.12"}, impact = {1.33, 13.65, -29.67}, endT = 6.9417 },
	{ id = "B02", from = { actor = "t3", witness = "muzzle" }, fire = 6.53, aim = {-2.3, 0.9, "vader+0.12"}, impact = {-2.38, 0, -1.04}, endT = 6.6798 },
	{ id = "B03", from = { actor = "t5", witness = "muzzle" }, fire = 6.58, impact = {-7.86, 3.38, 6.66}, endT = 6.7107 },
	{ id = "B04", from = { actor = "t4", witness = "muzzle" }, fire = 6.8253, deflect = { id = "D1", t = 6.95, at = {-0.90, 2.00, 4.96}, rel = {-0.9, -1.0, 1.6} }, outDir = {-0.883, 0.076, 0.462}, impact = {-7.86, 2.60, 8.60}, endT = 7.0146 },
	{ id = "B05", from = { actor = "t1", witness = "muzzle" }, fire = 7.05, impact = {-7.56, 2.92, 6.30}, endT = 7.3000 },
	{ id = "B06", from = { actor = "t3", witness = "muzzle" }, fire = 7.2215, deflect = { id = "D2", t = 7.30, at = {-0.40, 4.90, 5.71}, rel = {-0.4, 1.9, 1.4} }, outDir = {-0.090, 0.977, -0.192}, impact = {-1.20, 13.57, 4.00}, endT = 7.3727 },
	{ id = "B07", from = { actor = "t2", witness = "muzzle" }, fire = 7.45, impact = {7.52, 1.57, 6.30}, endT = 7.6488 },
	{ id = "B08", from = { actor = "t4", witness = "muzzle" }, fire = 7.8059, deflect = { id = "D3", t = 7.90, at = {1.40, 3.30, 7.44}, rel = {1.4, 0.3, 1.5} }, outDir = {0.278, -0.056, 0.959}, impact = {6.40, 2.30, 24.70}, arrive = 8.05, endT = 8.05, contact = "K-02" },
	{ id = "B09", from = { actor = "t1", witness = "muzzle" }, fire = 8.25, impact = {-7.56, 0.95, 6.30}, endT = 8.5011 },
	{ id = "B10", from = { actor = "t3", witness = "muzzle" }, fire = 8.40, impact = {-4.34, 14.00, -13.48}, endT = 8.6966 },
	{ id = "B11", from = { actor = "t4", witness = "muzzle" }, fire = 8.70, impact = {2.35, 0, 5.25}, endT = 8.8219 },
	{ id = "B12", from = { actor = "t3", witness = "muzzle" }, fire = 9.1225, deflect = { id = "D4", t = 9.15, at = {-1.00, 2.20, 10.83}, rel = {-1.0, -0.8, 1.5} }, outDir = {-0.897, -0.188, 0.400}, impact = {-7.45, 0.85, 13.70}, endT = 9.2089 },
	{ id = "B13", from = { actor = "t4", witness = "muzzle" }, fire = 9.4951, deflect = { id = "D5", t = 9.55, at = {0.30, 5.00, 11.71}, rel = {0.3, 2.0, 1.3} }, outDir = {0.807, 0.374, 0.458}, impact = {7.86, 8.50, 16.00}, endT = 9.6268 },
	{ id = "B14", from = { actor = "t3", witness = "muzzle" }, fire = 9.85, impact = {-3.81, 14.00, 7.69}, endT = 9.9730 },
	{ id = "B15", from = { actor = "t5", witness = "muzzle" }, fire = 10.62, impact = {-2.60, 0, 7.89}, endT = 10.7355 },
	{ id = "B16", from = { actor = "t4", witness = "muzzle" }, fire = 10.85, impact = {1.59, 13.57, -4.39}, endT = 11.0910 },
	{ id = "B20", from = { actor = "t1", witness = "muzzle" }, fire = 10.95, impact = {-7.56, 6.86, 6.30}, endT = 11.2028 },
	{ id = "B17", from = { actor = "t5", witness = "muzzle" }, fire = 11.10, impact = {-3.01, 13.53, -1.70}, endT = 11.3342 },
	{ id = "B18", from = { actor = "t4", witness = "muzzle" }, fire = 11.38, impact = {2.12, 0, 12.20}, endT = 11.4372 },
	{ id = "B19", from = { actor = "t5", witness = "muzzle" }, fire = 11.62, impact = {-1.82, 0, -16.79}, endT = 11.9888 },
}
```

A miss is the straight line from the muzzle at `fire` to `impact` at 96 studs/s. A deflected bolt is muzzle → `deflect.at` at 96, then `deflect.at` → `impact` at 122 (B08: solved to arrive at 8.05). `rel` is the D offset from Vader's root, used to re-find the blade point at bind (§4.2).

### 8.6 Declared slides, snaps and spins (spec-level rows)

```lua
-- slides: {actor, {witnesses}, t0, t1, dist, dir = {...}, space = ...} (the 323 Spec.slides row format)
local SLIDES = {
	{ "target", {"back"}, 14.25, 14.60, 1.0, dir = {0, 0, 1}, space = "hall" },
	{ "t4", {"back", "backHigh"}, 12.05, 12.45, 2.02, dir = {0, -1, 0}, space = "hall" },
	{ "t5", {"back", "backHigh"}, 12.10, 12.50, 2.02, dir = {0, -1, 0}, space = "hall" },
}
-- declared hit snaps (C8 QA-ANI-02): {actor, joints, t0, t1, max}
local SNAPS = {
	{ "target", {"Root", "Neck", "Right", "Left", "RLeg", "LLeg"}, 13.35, 13.40, max = 45 },
	{ "target", {"Neck", "Right", "Left"}, 18.55, 18.60, max = 45 },
	{ "t3", {"Neck", "Right", "Left"}, 620 / 60, 623 / 60, max = 30 },
	{ "t2", {"Root", "Neck", "Right", "Left"}, 485 / 60, 488 / 60, max = 35 },
	{ "t4", {"Neck", "Right", "Left"}, 12.05, 12.10, max = 40 },
	{ "t5", {"Neck", "Right", "Left"}, 12.10, 12.15, max = 40 },
}
-- declared spins (QA-ANI-03): the ballistic spin rows above plus these key-driven turns
local SPINS = {
	{ "target", 836 / 60, 14.25, axis = "pitch" }, { "target", 18.55, 1157 / 60, axis = "pitch" },
	{ "t3", 623 / 60, 10.55, axis = "pitch" }, { "t2", 485 / 60, 8.60, axis = "pitch" },
	{ "t4", 712 / 60, 12.05, axis = "yaw" }, { "t5", 11.90, 12.10, axis = "yaw" },
}
-- declared impulses outside hit-stops (Conflict 8): {actor, t, reason}
local IMPULSES = {
	{ "target", 836 / 60, "force throw" }, { "target", 14.25, "ground" },
	{ "t3", 10.55, "ceiling" }, { "t3", 12.8455, "ground" },
	{ "t4", 712 / 60, "force push" }, { "t4", 12.05, "wall" }, { "t5", 11.90, "force push" }, { "t5", 12.10, "wall" },
}
```

## Conflicts and open questions for the lead

Each has a default; reconciliation (04) decides.

1. **K-05 lands on the raised guard, with the blade's outer end, not its mid segment on the chest.** A rigid blade whose middle touches the chest exits the back (§5.3; the three alternatives were solved and fail on reach or overlap). *Default:* the witness is `fist_R` of `TG_GUARD_LOW`, contacted at 3.75 from the grip (tip − 0.20), tip depth ≤ 0.25; the brief's chest witness anchors the flash and the reaction (C4). DamageAt is unchanged.
2. **K-03's surface is the crossbeam underside (y 13.50), not y 14.** The ceiling plate at 14.0 is hidden above the trough (13.65), the light panels (13.57) and the crossbeams (13.50). *Default:* T3 pinned at root (−1.6, 13.0, 10.0), back on the beam at z 10, above VA, so Vader stands beneath it and walks out from under it; it drops behind him at 12.20 and lands prone at z 8.3.
3. **T4/T5 rest positions.** Brief (4.6, 0, 27.0) lies inside crate C2, and (−5.0, 0, 26.5) is far from any wall a body slides down. *Default:* both hit the rib faces (x ±7.445, because a 4-stud R6 body cannot fit between ribs 3.4 apart) and slump at (6.85, 1.58, 23.2) / (−6.85, 1.58, 24.0). These are the "defenders down at the sides" of S12, as in the corridor study's bodies along the walls (M2).
4. **Firing lanes.** T5 stands behind T3, T1 behind T5 and T2 behind T4. *Default:* positions kept; D1–D5 come from T3 and T4; T5 fires one wild shot and then waits until T3 is lifted; T1 and T2 fire down their own wall lanes. Alternative: move T5 to x −4.4 to open its lane (F request).
5. **Positions at the F limits, derived from blade reach.** KC y 3.75 (brief 3.2, F ± 0.6: the feet must read airborne); TL z 31.0 and rest 32.0 (brief 30.0 / 31.0, F ± 1); crates C1/C2 −0.3 in z (F ± 0.5) so the kneeling gun arms clear their tops; VS 26.74 nominal (⟂C2). *Default:* adopt. If C2's VS moves by Δ, the kneel, rest and TL move by Δ with it.
6. **The throw launches 2 frames after the flick (real 14.6833), not at 14.65.** Cause-then-response and QA-ANI-18. *Default:* adopt; the locked `throw` 14.65 stays the flick's peak.
7. **Throw physics.** Declared drag (k ≈ 3 /s) plus impact friction μ 0.9 make the 1.0 skid the physical continuation of the landing. *Default:* QA-ANI-14 judges R4 as a declared-drag ballistic.
8. **Impulse boundaries outside hit-stops** (the Force throw and push launches; wall, ceiling and floor impacts). *Default:* extend the R-29 whitelist to declared Force launches and ground or wall impacts, as Battle Beast 324's open question 2 asks.
9. **Scales above 2.0.** 2.3 needs a flattened leap (g_eff 23.8); 2.65 cannot be posed in a 13.5-high hall (catch top 14.5, the throw hits the bulkhead beam, the collapsed head ends inside the door). *Default:* report `C3-SCALE-WARN` / `C3-SCALE-FAIL` and play; alternative: a ⟂C7 `hallScaleCap = 2.4` on the double for the scene only.
10. **Trooper rig.** `StarterCharacter` dressed dark, not `WardrobeTemplates089.Stormtrooper`, so a white Stormtrooper target never blends into the squad and the defenders read as rebels. *Default:* adopt; C7 may reuse the 089 union helmet recoloured if the part helmet reads poorly in G1.

## Reference receipts

| Id | Source | Time / file | Review mode | Taken | Not taken | Limitation |
|---|---|---|---|---|---|---|
| RC3-01 | *Rogue One* (2016) hallway (M1) | — | memory / description (no file in the vault) | defenders' panic as the measure of his power; a defender lifted to the ceiling; others thrown into the walls; bolts turned aside without breaking stride; the final blow on a beaten man | any on-screen killing, the blade through bodies, shot order | memory only |
| RC3-02 | Tantive IV corridor sheet `90 Research Archive/Campaigns/Intensive Research 2026-10-15/Evidence/zg7mHDRg5WY-s7-corridor-entry-sheet.jpg` | 28–43 s | sampled frames, sheet viewed | narrow red bolts with clear sources; two-handed carbines close to the torso (38 s); defenders kneeling low in front and standing behind on alternating sides (38 s); a defender falling back (41 s) → T1/T2 kneels, the aim pose, T2's fall | the white armour and pink haze; gore-free consequence already shown | 1 s sampling; fan upload, edition unverified |
| RC3-03 | same study's overview sheet `…/zg7mHDRg5WY-s7-overview-sheet.jpg` | 20.156, 37.432, 77.743, 83.502 s | sampled frames, sheet viewed | a stable corridor with defenders staggered toward a doorway (20.156); bodies lying along the walls while the dark figure stands in the centre (77.743, 83.502) → T4/T5 slumped at the walls, S12's "down at the sides" | the stormtrooper identity as a requirement | sampled stills |
| RC3-04 | `90 Research Archive/Campaigns/Intensive Research 2026-10-15/Studies/Stormtrooper corridor staging and blaster readability.md` | — | read in full | muzzle → bolt → impact decomposition; local light; credible two-hand support | — | written synthesis |
| RC3-05 | `VaderChoreography120` (place file, `rbxl.py`) | crew, pin, push, bolts | code read | `rAim`/`rKneel` arm solution (reused, re-measured); pin to the ceiling and drop when he passes beneath; push into the wall and slide down; bolt speed 110 (we use 96/122); a bolt sent back toward its shooter (sent into cover instead) | the comic words, the "thrust" run-through, the choke ending | code, no visual review |
| RC3-06 | `VaderStage120._buildHall` (`Temp\claude\vader324\VaderStage120.lua`) | whole builder | code read, re-built as boxes | every hall clearance in §7 (+3 in y) | — | boxes approximate the beveled parts |
| RC3-07 | `StarterPlayer.StarterCharacter`, `ServerStorage.WardrobeTemplates089.Stormtrooper` (place file) | Motor6Ds, parts, clothing ids | data read | the R6 rig constants; the reason not to use the white wardrobe | — | recovery save 2026-10-22 |
| RC3-08 | `HitPack323`, `MovePack323`, `TacPack323` (place file) | clip names and lengths | data read | `Middle` 0.65× for K-05; `Stunned` head loll; `Downed`/`Died`/`MovePack Land` deliberately not used | — | speeds from 323's measurements, not re-decoded |
| RC3-09 | `Pending323/spider323/src/SpiderChoreography323.lua` (scaleShiftAt, targetPlant, liftRelease, rootReach, aimLimb, the bind shell solve, surfaceNear); `data/target.lua`; 323 C3; 323 06 Build log passes 1–3; Battle Beast 324 C3 | — | code and notes read | the FK convention; frozen strike corrections; `hold = 0`; the receiver solve; foot lock; what failed at 2.3–2.65 | the train integrator; the z shell shift for K-05 | — |
| RC3-10 | owner crouch reference `91 Shared References/Reference Collections/owner-screenshots/r6-crouch-tucked-leg-20261017.png` | — | image viewed | the near-vertical front leg sunk into the torso → every kneel | — | one still |
| RC3-11 | Vault notes read in full (below) | — | read | shared spatial solve; surface witnesses; fixed-length reach; the support ledger; receiver intent; threat stop; arrival/contact/departure; searching aftermath; hand gesture → environmental consequence | — | written guidance; their own media not re-viewed except RC3-02/03/10 |

Notes read in full for RC3-11:
- **Rules:** `99 Vault Administration/Rules/INDEX.md`; `99 Vault Administration/Rules/Owner preferences.md`.
- **Animation and rigging:** A contact ledger for changing support; Blend windows that preserve contact poses; R6 crouches and kicks owner standard; Scale variants without stretching contact logic; Two-actor contact as a shared spatial solve; Rotation continuity through turns and spins.
- **Concepts:** Confirmed outcomes and visual feedback; Startup threat and recovery as promises; Support contacts and root motion; Hand and weapon ownership.
- **Comparisons:** Foot contact versus whole body coordination; Scale changes with a readable character anchor; Slash silhouette versus confirmed impact.
- **Cinematic VFX Atlas:**
  - Cutscene contact and continuity studies (all eight);
  - Support and contact lab (all six);
  - Cinematic acting and aftermath studies (all six);
  - Cutscene direction / Preserving the opponent as a believable participant;
  - Action cinematography / Disorder: connecting a hand gesture to an environmental threat; separating weapon ownership from weapon colour; ending an action passage with a readable change of power. Their frames were not opened.
- **Heroes and characters:** `04 Characters and Pop Culture/SMASH Roster/Stormtrooper.md`.

*All geometry here was solved offline with a nominal Vader (⟂C2) at s = 0.8, 1.0, 1.3, 1.6, 2.0, 2.3 and 2.65. No Studio, Play or harness run has verified it (Studio is staged). C8's probes on C2's real motion and the owner's Play check are the acceptance.*

## Ledger adoptions

Filled in the reconciliation pass (02 §6). Each ledger entry that names C3 under "Applies to", or as a proposal, will be listed here as adopted (with the section) or rejected (with the brief §11 reason). No entries had been reconciled when this was written.
