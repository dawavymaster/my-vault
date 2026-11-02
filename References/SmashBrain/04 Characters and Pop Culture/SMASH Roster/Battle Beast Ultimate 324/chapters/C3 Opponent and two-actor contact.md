---
title: "Battle Beast Ultimate 324 — C3 Opponent and two-actor contact"
tags: [battle-beast, thragg, ultimate, cutscene, phase-b, chapter, update-324, animation, contact, choreography, r6]
date: 2026-10-24
status: phase-b-chapter
implementation: false
---

# C3 — Opponent and two-actor contact

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [C2 Battle Beast body animation](C2%20Battle%20Beast%20body%20animation.md) · [C7 Technical implementation and data](C7%20Technical%20implementation%20and%20data.md) · precedent [323 C3](../../Spider-Man%20Ultimate%20323/chapters/C3%20Target%20and%20two-actor%20contact.md)

**Purpose.** This chapter makes the opponent a fighter with its own intent: it hangs in the sun at the top of its leap, picks Battle Beast out below, commits to a dive and throws its own punch. It also specifies every contact of the cut, so that the two fists meet at K and Battle Beast's second fist lands on the opponent's chest at 9.30 for any target from scale 0.8 to 2.0, with a reported result up to 2.65. The data covers the opponent's whole performance: root segments, layers, constraints and poses. The chapter expands the brief's contact ledger (§7.3) into witnesses, positions, tolerances and per-frame windows. It also gives the bind-time rule that adapts the opponent to its scale while both fighters are in the air.

Under brief §11.4 the contacts and their timing in this chapter win over C2, and Battle Beast's required states below (§4.3) bind C2. Battle Beast's own motion is C2's and is marked ⟂C2 wherever this chapter needs a nominal value.

None of the numbers here were estimated by eye. They were solved offline with the real R6 rig convention of the 323 composer, at the brief's locked event times, and every pose was then re-checked for per-frame joint speed, floor penetration and box overlap with the other body.

## 0. Conventions, sources and constants

**Spaces.** All positions are in **arena space A** (brief §4.1) unless they are marked R: x is the sun side (−x toward the sun), y is up (the sand is at y 0), and z is the action axis. Battle Beast travels toward −z and the opponent toward +z. The opponent's whole performance is in A: it is a static frame, so there is no platform motion and no train term.

**Facing.** Yaw 0 faces −z and yaw 180 faces +z; positive yaw turns an actor to its own left (Root +Y, brief §9.5).
- Battle Beast faces −z (yaw 0), so his right side is +x.
- The opponent faces +z (yaw 180), so **its right side is −x** and its left side is +x.
- Its right fist and his left fist are therefore on the same side (−x) of the pair. That is what lets them meet face to face at K, as in the comic.

**Root and pose split.** The opponent's root keys carry position and yaw 180 only (pitch 0, roll 0) until the knock-down. The whole body tilt of the apex, dive and clash lives in the Root joint of the pose layers (for example `TG_DIVE` Root X −102). This choice is deliberate:
- the tip-over can ease like any pose, independently of the position Hermite;
- the knock-down spin can later add to a Root joint that eases back to zero;
- `torso = root · RootPose`, so the geometry is identical to a pitched root.

**Clocks.** Body data is in τ (brief §8). Every table gives τ and real t. The conversions used throughout are:

| Real t | τ | Rule |
|---|---|---|
| ≤ 6.40 | = t | real speed |
| 6.40–6.60 | 6.40 + 0.2·(u − 0.9·∫S), u = (t − 6.40)/0.2 | ramp in |
| 6.60–8.50 | 6.51 + 0.1·(t − 6.60) | slow |
| 8.50–8.75 | 6.70 + 0.25·(0.1u + 0.9·∫S), u = (t − 8.50)/0.25 | ramp out |
| 8.75–9.00 | t − 1.9125 | real speed |
| 9.00–9.05 | 7.0875 (held) | K-05 hold |
| 9.05–9.30 | t − 1.9625 | real speed |
| 9.30–9.3667 | 7.3375 (held) | K-06 hold |
| ≥ 9.3667 | t − 2.029167 | real speed |

S is the smootherstep and ∫S(u) = u⁶ − 3u⁵ + 2.5u⁴.

Worked conversions:
- τ 6.66 ↔ real 8.10;
- τ 6.675 ↔ 8.25;
- τ 6.69 ↔ 8.40;
- τ 6.9875 ↔ 8.90;
- τ 7.6375 ↔ 9.6667;
- crash τ 8.170833 ↔ 10.20;
- stir τ 13.470833 ↔ 15.50;
- end τ 15.970833 ↔ 18.00.

**The quarter-frame grid.** From real 8.75 on, every real frame samples τ at (n + 0.25)/60, because the slow-motion window loses an odd quarter frame. The two contact times are therefore τ 7.0875 = 425.25/60 and τ 7.3375 = 440.25/60, and the crash is 490.25/60.
- Keys that must coincide with a rendered frame after 8.75 are written as these exact values (`n.25 / 60`).
- The 323 `snapT` leaves them untouched, because they are 0.25 frame off the grid, more than its 0.02 snap tolerance.
- Keys that only shape a curve stay on the plain τ grid.
- ⟂C7 publishes the same table.

**Scale.** s is the opponent double's scale, from `C.Bind` (`GetScale`, or Torso.Size.Y / 2), clamped to 0.8–2.65 as in the 323 pass-3 composer. sB is Battle Beast's scale; nominal 1.5 (brief §9.6, ⟂C7 measures it in G1). Positions in the data are at s = 1. §5 gives the bind-time rule and the worked values for the other scales.

**How the numbers were produced (offline, no Studio).**
- **Code.** Pure-Python scripts (no numpy, after the owner's i9 crash note) in `%LOCALAPPDATA%\Temp\claude\bb324\c3`: `r6.py` (R6 FK in the exact convention of `SpiderChoreography323`: `poseQ` = `CFrame.Angles`, root `rotOf` = `fromEulerAnglesYXZ(pitch, yaw, roll)`, Motor K = a translation of −C1.Position; plus an oriented-box overlap test), `solve.py` (K-05, K-06, scales), `knock.py` (knock-down and crater), `timeline.py` (τ map, slerp with the composer's eases, joint steps), `perframe.py` (witness windows) and `approach.py` (overlaps between the contacts).
- **Checks.** The FK reproduces the brief's sign table: facing −z, the head is at (0, 1.5, 0) and the right arm at +x; Shoulder +X swings forward, Root +X leans back, Neck +X lifts the chin.
- **Clips.** The clip facts below are 323 C3 §0's measured values and the 323 edit log; they were not decoded again.

**R6 constants (multiply every length by s, or by sB for Battle Beast).**

| Quantity | Value |
|---|---|
| Shoulder pivot | torso (±1.0, +0.5, 0) |
| Fist (`fist_R` / `fist_L` = arm (0, −1, 0), the end-face centre) | pivot + Arm·(±0.5, −1.5, 0); 1.581 from the pivot |
| Hip pivot / sole | torso (±1.0, −1.0, 0) / pivot + Leg·(∓0.5, −2.0, 0) |
| Head centre | torso (0, +1.5, 0); head box 2 × 1 × 1 |
| Chest witness (brief §7.3) | Torso (0, 0.4, −0.5) |
| Back witness | Torso (0, 0, +0.5) |
| Lying on the back (Root pitch 90, yaw 180) | head toward −z; head top at root − 2s·z; soles at root + 3s·z; back face at root.y − 0.5s |

**Clip facts that drive this chapter.**

| Clip | Measured (323) | Use here |
|---|---|---|
| `HitPack323/Middle` | 0.50 s; centre blow: folds (Root X −17° at 0.067), then recoils +26°; arms fling out; 38.1°/frame at 1×, ≈ 25° at 0.65× (as-built 323 lesson: 0.75 → 0.65) | **K-06 reaction**, 0.65×, mask without Root |
| `HitPack323/Heavy1` | 0.50 s; deep back-bend, yaw −63° at 0.133; 19.3°/frame | rejected for K-06 (§2.7) |
| `HitPack323/DownedHit` | 1.583 s; supine body (its Root lays the torso under an upright root), jolts at 0.08–0.30; 26.3°/frame at 0.85× | the launched-knockdown clip, after the crash, arms and neck only, 0.85× |
| `HitPack323/Stunned` | 2.0 s loop, dazed sway | 40 % head loll while lying |
| `TacPack323/BlockBreak` | 0.85 s; guard knocked back, arms flung open at 0.10; 12.6°/frame | K-05 block-impact texture on the clashing (right) arm only |

`02 R6 Animation/SMASH Production/Animations 323.md` fixes the game's own mapping:
- a heavy hit is `[#2] Hit Reaction1/2` by side, or `Middle Hit` when dead-centre in front;
- a knockdown while launched is `Getting Hit Downed` (= `DownedHit`);
- a blocked hit plays the first half of `Block Hit/Break`.

This chapter follows that vocabulary, so the opponent reacts the way players see hits land in normal fights.

**Lessons applied from the 323 build log (passes 2 and 3):** reaction clips blend in over 0.06–0.10; `Middle` plays at 0.65×; strike corrections are frozen at the contact frame and released on a bell; looks blend over 0.10–0.20; no key pair more than 150° apart (rule 9); impulses only where declared; and the giant-target failures at 2.3–2.65 were approach-path penetrations, not residuals.

## 1. The opponent: identity and acting

### 1.1 Who it is

The opponent is **the actual hit player** (brief §3.3, locked): `CinematicActors104.new(payload.target)` clones the character the server hit, and the double is posed by this chapter.
- **Costume.** Its costume, cape, armour and accessories are kept unchanged. The one exception (held weapons) is open question 1.
- **Same performance for everyone.** The choreography is staged after the Thragg clash and plays the same for every hero.
  - When `target:GetAttribute("Hero") == "Thragg"`, it simply is the comic.
  - For a non-flier, the apex reads as the top of a leap above the colosseum rim. The body rises over the last 0.9 s, slows and hangs for a beat.
  - For a flier, the same curve reads as a hover settling into place.
  - No data branches on the hero.
- **Witnesses.** The contact witnesses use only the six R6 parts. Props and capes are excluded from contact and overlap probes, but they are recorded in the visual scale review (§5.6), never hidden to pass a probe.

**Telling the two apart.** A Battle Beast target (a mirror match) is the only realistic look-alike, and three things separate the bodies in every two-shot:
- the opponent is always upper-right and sun-rimmed, Battle Beast lower-left and warmly keyed (brief §3.5, C4);
- the screen-direction law: the opponent travels right to left on every shot from S02 to S05 (QA-CAM-06);
- the opponent's body is pitched 102° into its dive while his is upright and leaning back.

### 1.2 What the opponent wants, beat by beat

The vault's rule for a cinematic opponent is that the receiver explains the hero's achievement. It tracks the threat, commits, redirects momentum and has a plausible plan, and its reactions follow visible contact, never precede it (`01 Cutscenes/Cinematic Atlas/Cutscene direction/Preserving the opponent as a believable participant.md`). Each row says who is winning, because that is what the acting must show.

| Beat (real) | It wants | How it moves | Winning |
|---|---|---|---|
| B0–B1 (0–2.60) | (off-screen) the fight it came for | high over the arena, rising slowly into the top of its leap | — |
| B2 hold (2.60–3.00) | to find its prey | still, upright, arms loose, chin down; the head turns from the arena to Battle Beast (a chosen look, not a scan) | the opponent: authority |
| B2 tip (3.00–3.40) | to go and take him | the body tips 102° forward over 0.4 s and the dive starts, right fist forward | the opponent |
| B3 (3.40–6.60) | to arrive first and hardest | an accelerating dive straight at the clash point, 11 → 35 studs/s, body on the diagonal, legs trailing, eyes on him | the opponent (it has the height) |
| B4 (6.60–8.50, slow) | to load the blow | the body rolls its right shoulder into the line and draws its left arm further back (the coil); fist still forward for the splash | even |
| B4 out (8.50–8.90) | the finishing punch | a short re-chamber of the right fist as time snaps back | even |
| B5 K-05 (9.00) | to break through his fist | a 6-frame straight down the dive line into his left fist | **stopped**: its fist is stopped dead |
| B5 (9.05–9.30) | to recover | its stopped arm is driven back over its head, its body swings up under it, its head snaps back, its chest opens toward him | Battle Beast |
| B5 K-06 (9.30) | — | it takes his right fist in the chest (damage) | Battle Beast, decisively |
| B6 (9.37–10.55) | — | launched back-first down the axis, folding (`Middle`), tumbling 128° onto its back; it craters the floor at X | — |
| B7–B9 (10.55–18.00) | to get up | lies in the crater, dazed; at 15.50 lifts its head toward him and lets it fall back | Battle Beast; the opponent is alive and beaten, with no injury detail |

**The Thragg study applied.** The study's staging rules map onto specific choices here (`90 Research Archive/Campaigns/Intensive Research 2026-10-15/Studies/Thragg presence and character identity discipline.md`; teaser sheet viewed, §Receipts):
- **One dominant silhouette.** The opponent is alone against the sky beside the sun.
- **A still body that the surroundings move around.** S02 holds it while the camera drifts.
- **Movement that appears chosen.** One head turn, then one large commitment.
- **Echoes of the teaser.** The 17.812 s frame (a small upright figure floating above a broken arena) is the exact authority image of the apex hold. The 8.438 s frame (frontal flight, fists low at the sides, cape spread) informs the relaxed arms of `TG_APEX` and the dive's open left arm.
- **No graphic injury.** None of the teaser's mature violence transfers; the force is told through trajectory, displacement and the crater.

## 2. The opponent's performance

### 2.1 Root segments (τ, arena space, s = 1)

| Seg | τ (real) | Kind | Content |
|---|---|---|---|
| R1 | 0.00–2.90 (same) | keys | hold (1.5, 89.10, −76.0) to 2.00, then rises 0.9 to the **apex (1.5, 90.0, −76.0) at 2.90** (`smooth`: it is moving at 1.5 studs/s at the 2.60 cut, slowing to rest) |
| R2 | 2.90–3.40 | keys | hold at the apex to 3.00 (the beat); tip-over 3.00–3.40 to P_commit (1.5, 88.611, −74.306), ending with velocity 10.954·d (Hermite with a zero start tangent: a constant acceleration of 27.4 studs/s²) |
| R3 | 3.40–7.0875 (3.40–9.00) | keys | the dive: one straight Hermite from P_commit (velocity 10.954·d) to **root5 = (1.5, 29.054, −1.650)** (velocity 40·d); constant acceleration of 7.877 studs/s² along d |
| R4 | 7.0875–7.3375 (9.05–9.30) | keys, `impulse` | the clash recoil: a straight line from root5 to **root6 = (3.769, 26.297, −2.627)**, a constant 14.81 studs/s along (9.08, −11.03, −3.91) |
| R5 | 7.3375–8.170833 (9.3667–10.20) | ballistic, `impulse` | the knock-down: p0 auto; v0 (−3.32, −15.86, −24.93) solved at bind (§5); g (0, −36, 0); rot0 (180, 0, 0); spin about local +X 0.25 turn (`out`) |
| R6 | 8.170833–15.970833 (10.20–18.00) | keys, `impulse` | the crash and bounce: (1.0, 0.58, −23.40) pitch 90 → 8.320833 (1.0, 0.98, −23.70) pitch 84 (`out`) → **rest 8.470833 (1.0, 0.58, −24.00) pitch 90** (`in`) → hold to the end |

d is the unit dive direction from the apex to root5: (0, −0.6339, 0.7734), 39.3° below horizontal. Apex to root5 is 96.14 studs.

**Boundary continuity (validator rule 7).**
- R1→R2 (both at rest) and R2→R3 (10.954·d on both sides) are continuous.
- R3→R4 (7.0875) and R4→R5 (7.3375) are impulse boundaries inside the two hit-stop holds, the precedent's `impulse = true` case (323 R-29).
- R5→R6 is the crash: the body arrives at (−3.32, −45.86, −24.93) and leaves upward. That is a ground contact outside a hit-stop (open question 2). The crater burst (FX-CRASH, C4) and the S06 wide frame carry it.

### 2.2 The dive profile

| τ | Real | Root (s = 1) | Speed (τ studs/s) | Note |
|---|---|---|---|---|
| 2.60 | 2.60 | (1.5, 89.81, −76.00) | 1.5 rising | S02 opens |
| 2.90 | 2.90 | (1.5, 90.00, −76.00) | 0 | apex |
| 3.00 | 3.00 | apex | 0 | the beat ends |
| 3.20 | 3.20 | (1.5, 89.65, −75.58) | 5.5 | tipping |
| 3.40 | 3.40 | (1.5, 88.61, −74.31) | 11.0 | diveCommit |
| 4.40 | 4.40 | (1.5, 79.17, −62.79) | 18.8 | cut S03 |
| 5.85 | 5.85 | (1.5, 56.61, −35.27) | 30.3 | he crouch-loads |
| 6.20 | 6.20 | (1.5, 49.59, −26.71) | 33.0 | **launch** |
| 6.40 | 6.40 | (1.5, 45.31, −21.48) | 34.6 | slowIn |
| 6.51 | 6.60 | (1.5, 42.87, −18.50) | 35.5 | cut S04, full slow |
| 6.675 | 8.25 | (1.5, 39.09, −13.89) | 36.8 | **splash frame**; 15.65 from root5 |
| 6.70 | 8.50 | (1.5, 38.51, −13.18) | 36.9 | slowOut |
| 6.8375 | 8.75 | (1.5, 35.24, −9.19) | 38.0 | cut S05 |
| 6.9875 | 8.90 | (1.5, 31.56, −4.71) | 39.2 | the strike starts |
| 7.0875 | 9.00 | (1.5, 29.05, −1.65) | 40.0 | **K-05** |

**Why a constant-acceleration straight line.** The brief asks for "an accelerating straight or slightly curved line" from about 0 to 40 studs/s (§7.1–7.2).
- A pure ease-in from rest over the 3.69 s dive would end at 52 studs/s. Holding 40 at contact therefore needs a moving start, and the tip-over supplies it: a body leaning off its apex accelerates for 0.4 s before the dive proper. So the profile is 0 → 11 → 40 with one constant acceleration in each part.
- A powered dive keeps its line, as the Viltrumite flight silhouettes do (M2, 272.00 s: lead arm forward, the body on a diagonal, legs trailing).
- Gravity would bend a ballistic dive into a curve that misses K from the S03 wide angle.
- QA-ANI-14 judges this segment as an authored straight path, not ballistic; there is zero lateral acceleration in x.

**Slow motion seen by the viewer.** In 6.60–8.50 real, the body covers 0.19 τ-s × 36.5 ≈ 6.9 studs in 1.9 real seconds, about 3.6 studs per second on screen. That is "barely moving", as S04 needs, while C1's lens orbits at real speed.

### 2.3 Apex, the beat and the tip-over (B2, 2.60–3.40)

**Pose `TG_APEX`.**
- Root (−4, 0, 0): upright, a hair forward.
- Neck (−20, 24, 0): chin down 20°, the head turned 24° to its left, over the arena.
- Arms loose and slightly out: Right (8, 0, 12), Left (8, 0, −12).
- Legs hanging, one a touch forward: RLeg (−4, 0, 3), LLeg (6, 0, −3).
- Noise: Root 0.6° at 0.6 Hz, 2.60–3.00 (seed 42), the only motion of the hold.

The legs hang, which fits both a hover and the top of a leap. Nothing in the pose belongs to a particular hero.

**The chosen look.** A `look` at Battle Beast's head starts at 2.75 (blend in 0.15, lead 4 frames, maxYaw 60, maxPitch 60, no root share).
- The head turns from 24° left to find him straight ahead and 34° down: at 2.60 he is near (0, 4, 53), 86 studs below and 129 ahead.
- The turn takes 9 frames, at most 4.2°/frame.
- It completes the authority read: it sees him, then decides.
- "Chin down" in the brief's `TG_APEX` is literally where he is.

**The tip-over (3.00–3.40).** The Root joint goes 0 → −50 (`TG_TIP` at 3.20, `smooth3`) → −102 (`TG_DIVE` at 3.40, `smooth3`).
- The worst step is 6.5°/frame, well inside QA-ANI-01 and QA-ANI-03.
- In the same interval:
  - the right arm swings up and forward (Right 8 → 95 → 152.7);
  - the left arm goes back (Left → −35, 0, −30);
  - the neck lifts to keep its eyes on him (Neck → 45; the look keeps it exact);
  - the legs trail (RLeg −8, LLeg −14).
- The position moves only 2.19 studs along d while the body rotates. The commitment reads as a decision, then the speed builds.

**The dive pose `TG_DIVE`.** Root (−102, 0, 0): the torso axis is 12° below horizontal, head leading.
- The right arm is at (152.7, 0, 0), which puts its axis **exactly along the dive line d** (solved: 0.04° off). Its fist leads the whole flight and becomes the K-05 contact without re-aiming.
- The arm sits 27.3° off the torso axis, toward the chest: a punching Superman line, not an overhead reach.
- The left arm is back and slightly out, the legs together and trailing (6° apart, no scissoring).

This is the silhouette of M2's 272.00 s frame and of the game's own Invincible 324j Flying Cross (review sheet, `089Cross t = 0.35`: flat out, lead arm forward, legs trailing). A hero with Viltrumite flight already flies this way in this game.

### 2.4 The slow-motion coil and the splash (B4, τ 6.40–6.70, real 6.40–8.50)

Brief §8.1: bodies run on τ, so a pose change over 0.26 τ-s plays over 1.70 real seconds. The coil is authored for that.
- **`TG_DIVE_COIL` at τ 6.66 (real 8.10), `smooth` from 6.40.**
  - Root (−102, 10, 0): the body rolls about its own long axis so the right shoulder leads the line.
  - Left (−58, 0, −35): the left arm draws further back. It is the opponent's half of "both cock their punches".
  - Neck (48, −8, 0): the eyes on him, held by the look.
  - LLeg −18: the trailing leg opens 12° from the right one, like a swimmer's kick, under the no-scissor limit.
- **The right fist stays forward through the splash** (τ 6.66–6.69, real 8.10–8.40), because the comic's composition is a diving fist (brief S04, QA-CAM-10). The splash pose is held from 6.66 to 6.70 (real 8.10–8.50).
- **QA-ANI-19.** The worst per-τ-frame step of the coil is 3.9° (Left). Per real frame inside the slow window that is 0.39°: the body is alive but nearly still.
- **The ramp out (τ 6.70–6.9875, real 8.50–8.90): `TG_RECHAMBER`.**
  - Root (−98, −14, 0): the body rolls back, taking the right shoulder away from the line.
  - Right (110, 0, 20): the fist comes back 47° toward the shoulder, the loading of the actual punch.
  - Neck (45, 4, 0); Left (−25, 0, −32).
  - The anticipation is visible as time snaps back. The owner's rule asks for big moves to have anticipation, and the comic's fist-forward frame is preserved because the re-chamber happens after it.

### 2.5 The punch and K-05 (τ 6.9875–7.0875, real 8.90–9.00)

| Phase | τ | Real | Frames | Content |
|---|---|---|---|---|
| Anticipation (coil) | 6.40–6.70 | 6.40–8.50 | slow | shoulder roll, left arm back |
| Anticipation (re-chamber) | 6.70–6.9875 | 8.50–8.90 | 24 real | fist back 47°, shoulder away |
| Strike | 6.9875–7.0875 | 8.90–9.00 | **6** | `TG_CLASH` with `in2`: the arm drives 47° forward while the shoulder rolls in; worst step 13.7°/frame (Right, 9.9833) |
| Contact and hold | 7.0875 | 9.00–9.05 | 3 held (4 frames show the contact) | fists meet at K |
| Recovery = the recoil | 7.0875–7.3375 | 9.05–9.30 | 15 | §2.6 |

**`TG_CLASH`** is `TG_DIVE` (the solved geometry). A `strike` constraint on the right fist to the fixed arena point K (window 0.10, release bell 0.06, hold 0) removes any residual left by the layers.
- At s = 1 the residual is 0 by construction, so the frozen contact correction is the identity.
- At other scales the bind-time shift (§5) puts the fist on K before the constraint runs, so its correction is again about zero.
- The constraint is insurance, not the mechanism. This is the 323 pass-3 lesson: large corrections inside a blow are what popped.

### 2.6 K-05 recoil: the guard opens (τ 7.0875–7.3375, real 9.05–9.30)

**`TG_RECOIL`** is the pose at the K-06 contact frame, reached with `out` from `TG_CLASH`: fast first, as an impact is.

| Joint | Value | What it shows |
|---|---|---|
| Root | (−38, 12, 0) | the body swings up 64° under its stopped arm (from 12° below horizontal to 52° above it), turning the chest to face him (chest normal (0.21, −0.60, 0.77): forward and down toward him) |
| Neck | (60, −6, 0) | the head snapped back by the clash (the M2 frame at 109.25 s: the receiver's head driven back by the blow) |
| Right | (200, 0, 45) | the stopped arm driven back over its own head and out: "driven back and wide" |
| Left | (−90, 0, −20) | the other arm thrown back and down, out of his haymaker's path |
| RLeg / LLeg | (−14, 0, 5) / (4, 0, −5) | the legs swing forward under the body as it rights itself |

- **Speeds.** The worst steps are Root 10.9°/frame and Right 9.4°/frame, at 7.1167 (the `out` peak).
- **Pose distances.** Every key pair is under 150° (rule 9): `TG_CLASH` → `TG_RECOIL` is at most 64° on any joint.
- **Clip texture.** `TacPack323/BlockBreak` is layered on the **right arm only** (from 0, speed 1, weight 0.45, blendIn 0.05, blendOut 0.08, τ 7.0875–7.3375). It gives the clashing arm the pack's block-impact texture, the game's own "blocked blow" (Anim323 plays the first half of Block Hit/Break on a blocked hit). It is faded to zero by the K-06 frame, so the contact pose is exactly `TG_RECOIL` and the clearances of §4.2 hold.
- **Motion.** The root does not stop at K-05: it changes velocity inside the hold, from 40 studs/s along the dive to 14.8 studs/s along (9.08, −11.03, −3.91) (R4). The body is arrested and sinks under its stopped arm, sliding 2.3 studs toward +x (toward the camera side, read as depth from S05) and 2.8 down. That brings its chest onto his rising right fist.

This is the "fighting conversation" of the vault's choreography studies (`Combat Animation Studies/Anime and Fighting Games/04 Naruto and Sasuke - purposeful hand-to-hand choreography.md`):
- each beat answers the last;
- the fists meet, the stopped arm opens the line, and the open line is what his second fist answers.

### 2.7 K-06 and the launch (τ 7.3375–8.170833, real 9.30–10.20)

**The reaction is `HitPack323/Middle` at 0.65×.**
- Mask {Neck, Right, Left, RLeg, LLeg}, weight 1, blendIn 0.10, blendOut 0.15, τ 7.3375–7.8375.
- It begins at the contact frame, and the hold shows its first frame (QA-ANI-18).
- The root rotation comes from the knock-down spin, not from the clip.
- The main key layer keeps going under it: `TG_HIT` at 7.6375 (Root (0, 0, 0), Neck (−20, 0, 0), arms flung up and out (140, 0, 75) / (−50, 0, −80), legs pitched forward (40, 0, 6) / (32, 0, −6): a body jack-knifing around the blow while it flies backward). The clip fades into it.

**Why `Middle` and not `Heavy1`.** The brief offers "HitPack323 Heavy or a KICKED-style key layer".
- `A.Pick` would choose side 1 (`Heavy1`): Battle Beast's root is 1.6 studs to the opponent's right at K-06, outside the dead-centre band (|rx| 1.63 > 0.35 · 3.3).
- The blow itself is a sternum strike travelling 12.7° from the chest normal, which is the definition of a centre blow.
- `Heavy1`'s 63° yaw would fight the backward knock-down spin. `Middle`'s fold-then-recoil reads as "the wind knocked out of it" down the axis.
- The 323 cut chose `Middle` for its centre kick for the same reason and measured it.
- `Middle` is the game's own clip for a dead-centre heavy hit, so this is still the hit reaction players know (owner: real hit reactions).

**The spin.** The knock-down spin adds 90° (`out`: the fastest rotation is in the first frames, when the blow lands) while the Root joint eases from −38 to 0 by 7.6375.
- The body turns 128° backward in total, from 52° above horizontal at the hit to flat on its back at the crash.
- The worst torso step is 10.9°/frame, inside QA-ANI-03.
- It travels back-first down the axis and away from the camera, toward screen right-and-down in S05 (brief §6, S05).

**The arc.** It flies 0.8333 τ-s (exactly 50 frames) on g = 36. It leaves at 29.7 studs/s, 32° below horizontal, and arrives at 52.3 studs/s, 61° below: a streak that steepens into the floor. The mean is 44 studs/s at 49°, the brief's "≈ 45 at ≈ 50°" (deviation 1).

Before landing, `TG_DOWN_PRE` (τ 8.070833) brings the arms and legs into the floor plane, so the body lands flat.

### 2.8 The crash, the crater and lying (τ 8.170833–15.970833, real 10.20–18.00)

**K-07: the crash.** At τ 490.25/60 (real 10.20) the back witness meets the crater floor: y = floorY = 0.08·cs.
- The pose is `TG_DOWN`: arms out to the sides in the floor plane, legs flat, Neck (−4, 0, 0).
- **Lowest part at the crash frame:**
  - s = 1: 0.000 to 0.005 above the floor for every part;
  - s = 2: at most 0.003 below.
  - QA-ANI-07/13 allow 0.1.
- The bounce rises min(0.4·s, 1.0) and moves 0.6·s further along −z, peaking at τ 8.320833 with pitch 84 (the head and shoulders lift off the floor). It rests at τ 8.470833 (real 10.50) on its back, head toward −z, soles toward Battle Beast.

**Lying.**
- `HitPack323/DownedHit` at 0.85× on {Neck, Right, Left} from the crash: τ 8.170833–10.05, blendIn 0.06, blendOut 0.25. This is the game's "knockdown while launched" clip and gives the arms and head the impact jolt.
- `TG_DOWN_JOLT` keys at 8.270833 bounce the legs (RLeg 30, LLeg 22).
- From 10.0: `Stunned` on the head at 40 % (the dazed loll), τ 10.00–13.2208 and 14.6208–15.9708.
- Breathing noise on Root, 0.5° at 0.3 Hz, from 8.470833.
- **Arm limit.** Every lying arm key keeps Shoulder X ≤ 10°. A supine R6 arm that rises more than that sinks its own top end behind the shoulder pivot into the floor (0.5 · sin X): this is why `TG_DOWN` arms are (0, 0, ±35), not the more natural (10, 0, ±35), which measured 0.18 into the floor. The arms sit at ±35 rather than wider so that they stay inside the crater bowl (§6).

**The stir (brief foeStir 15.50 ± 0.30).**
- `TG_STIR` rises over τ 13.270833–13.670833 (real 15.30–15.70), holds to 13.970833 (16.00) and settles back by 14.570833 (16.60).
- Content: Neck (−24, 10, 0), the head lifting off the sand toward its own feet, where he stands; one hand stirs (Right (10, 0, 40)); one leg draws up 20°.
- A weak `look` at his head (weight 0.6, maxYaw 30, maxPitch 40) makes the lift a look at the victor. That is the "alive, beaten" read, and it gives S09 a living foreground. The vault's aftermath study asks a defeated body to keep an attention task (`…Cinematic acting and aftermath studies/Betrayed - keeping aftermath active through searching attention.md`).
- There is no injury detail anywhere: no blood, no wound, no torn costume. Dust and cracked sand (C4) carry it.

### 2.9 Layer stack (evaluation order: base keys → clips → noise; constraints after)

| Layer | τ | Mode / mask | Content |
|---|---|---|---|
| L1 `TG_MAIN` keys | 0.00–15.970833 | override, full | all keys of §2.3–2.8 (data §7) |
| L2 clip `TacPack323/BlockBreak` | 7.0875–7.3375 | override, {Right}, w 0.45 | K-05 block impact |
| L3 clip `HitPack323/Middle` | 7.3375–7.8375 | override, {Neck, Right, Left, RLeg, LLeg}, 0.65× | K-06 reaction |
| L4 clip `HitPack323/DownedHit` | 8.170833–10.05 | override, {Neck, Right, Left}, 0.85× | crash jolt |
| L5 clip `HitPack323/Stunned` | 10.00–13.2208, 14.6208–15.970833 | override, head, w 0.4, loop | dazed loll |
| L6 noise | 2.60–3.00 | Root 0.6°, 0.6 Hz | apex breathing |
| L7 noise | 8.470833–15.970833 | Root 0.5°, 0.3 Hz | lying breathing |
| C1 look → beast head | 2.75–7.0875 | lead 4, maxYaw 60, maxPitch 60 | finds him and keeps him |
| C2 strike Right → K | 6.9875–7.15 (t 7.0875) | window 0.10, window2 0.06 | K-05 insurance |
| C3 look → beast head | 13.270833–14.570833 | weight 0.6 | the stir |

The key layer's worst per-τ-frame steps over the whole cut (layers alone, constraints excluded) are:

| Joint | Worst step (°/frame) | At τ | When |
|---|---|---|---|
| Right | 13.7 | 7.0833 | the strike |
| Left | 9.4 | 7.1167 | |
| Root | 10.9 | 7.1167 | |
| Neck | 8.3 | 7.5 | |
| RLeg | 7.0 | 8.1833 | |
| LLeg | 6.4 | 8.1833 | |

None needs a declared snap. The `Middle` clip measured ≈ 25° at 0.65× in 323; it is declared as a hit snap in §3.5 as a precaution only.

### 2.10 Hit-reaction direction logic

| Blow | τ | The attacker in the opponent's root space | A.Pick would give | Used | Why |
|---|---|---|---|---|---|
| K-05 fist on fist | 7.0875 | in front, rx ≈ −0.6 | — (a blocked blow) | keys + `BlockBreak` on the right arm | a clash is a block impact, as Anim323 treats a blocked hit |
| K-06 right fist to the sternum | 7.3375 | in front, rx +1.6 (his root is to its right), below | `Heavy1` | **`Middle`** 0.65× | the contact is dead-centre on the chest, 12.7° from its normal; `Heavy1`'s yaw fights the spin (§2.7) |
| K-07 crash | 8.170833 | the ground | — | `DownedHit` 0.85×, arms and neck | the game's launched-knockdown clip |

No runtime mirroring is needed (`mirror = false`).

## 3. The contact ledger, expanded (K-01…K-12)

**Columns.**
- **Owner**: the chapter whose motion must satisfy the row. C3 sets the witness, the position rule and the tolerance.
- **Enforced by**: the constraint in the spec (C7 schema).
- **Witness offsets** are part-local at scale 1 and are multiplied by the actor's scale.
- **"Hold"** = ≤ 0.05/frame and ≤ 0.10 total (QA-ANI-05).
- **Times** are τ, with real t in brackets where they differ.

Battle Beast's positions are nominal (⟂C2). C3 owns the contact rule and the tolerance; C2 owns the pose that meets it.

### 3.1 Battle Beast's support contacts (C2 performs; C3 fixes the witnesses)

| Id | τ (real) | Witness | Nominal position (A) | Tolerance | Enforced by |
|---|---|---|---|---|---|
| K-01 | 1.43–1.80 | `sole_L`, `sole_R` = Leg (0, −1, 0)·sB; `maceHead` = the mace head's lowest point (a prop witness on the double's mace part, ⟂C7) | soles L1 + (−0.75, 0, +0.60) and (+0.75, 0, 0.00); mace head L1 + (+1.60, 0, −2.00) | **declared skid 0.6 along −z** over 1.43–1.53 (`out2`), then hold; the mace head holds after the release at 1.80 (≤ 0.01 total, it is anchored) | plant ×2 + hand R on the mace grip; slide row |
| K-02a | 1.70–2.60 | soles | where K-01 left them | hold while rising | plant ×2 |
| K-03 | 3.40–5.85 | soles, each plant ≥ 3 frames | LocoPack322 Run2 contacts along the lane x ∈ [−0.9, +0.9], z 53 → 17 | hold per plant | plant per step (C2 lists them) |
| K-04 | 5.85–6.20 | soles, then `toe_L`/`toe_R` = Leg (0, −1, −0.5)·sB | L + (−0.75, 0, +0.45), L + (+0.75, 0, −0.45) | hold; the toes lift at 6.20 (launch) | plant ×2, sole → toe hand-over at 6.15 |
| K-08 | 8.670833 (10.70) | `palm_R` = Right Arm (0, −1, 0)·sB, soles | palm L2 + (+1.2, 0, −1.7); soles L2 + (−0.75, 0, +0.7), L2 + (+0.75, 0, +1.2) | **declared skid 0.4 along −z** over 8.670833–8.770833, then hold to the rise (11.20 real) | plant ×2 + hand R; slide row |
| K-09 | 9.920833 (11.95) | `sole_R` | (1.35, 0, −14.10) | hold to the next lift | plant |
| K-10 | 10.420833 (12.45) | `sole_L` | (−0.15, 0, −16.30) | hold | plant |
| K-11 | 10.920833 (12.95) | `sole_R` | (1.35, rimY_R, −18.30) | hold | plant |
| K-12 | 11.020833–15.970833 (13.05–18.00) | soles (roar braced) | L (−0.15, rimY_L, −18.70), R (1.35, rimY_R, −18.30) = Rim (0.6, −18.5) ± (0.75, ∓0.2) | hold for 4.95 s (QA-ANI-05 and -07) | plant ×2 |

`rimY_L` and `rimY_R` are the top of the scaled crater rim mesh under each sole.
- At s = 1 the soles are 4.8–5.2 from the crater centre, on the 281 rim sand ring (radius 2.96–5.81, up to 1.18 high).
- G1 measures the rim surface height per crater scale bucket (⟂C4, ⟂C7) and bakes it; nothing is raycast at runtime.

The steps K-09…K-11 are nominal and C2 may move them ≤ 0.5. The rule they must keep is the lane: x ∈ [−0.4, 1.6], so that his toes stay ≥ 1.9 from the opponent's soles, which are anchored at z −21.0 at every scale (§5.4).

### 3.2 The opponent's ground contacts

The opponent has **no plants** in this cut. It is airborne from 0.00 to the crash. This is the main difference from 323, where most of the target's adaptation went into steps and slides.

| Id | τ (real) | Witness | Position (A, s = 1) | Tolerance | Enforced by |
|---|---|---|---|---|---|
| K-07 | 8.170833 (10.20) | `back` = Torso (0, 0, 0.5)·s; and the lowest corner of every R6 part | (1.0, floorY, −23.40) | the back on the floor ± 0.08; every part ≥ floorY − 0.1 (measured: −0.003 at s = 2) | R5 lands exactly at the crash point (bind solve); `TG_DOWN` reached at the crash frame |
| K-07b | 8.170833–8.470833 | `back` | bounce min(0.4s, 1.0), then rest at (1.0, floorY, −24.00) | a declared airborne bounce (not a slide) | R6 keys |
| K-07r | 8.470833–15.970833 (10.50–18.00) | `back`, `head` | rest | hold, apart from breathing (≤ 0.01/frame) and the stir (the head only) | R6 hold |

`floorY = 0.08·cs` is the top of the 281 crater bowl plate (`BB281_Crater_02_SandDark`, centre y 0.07, 0.02 thick), with cs the crater scale (§5.4). G1 confirms it on the copied prop.

### 3.3 The two-body contacts

| Id | τ (real) | Witness → receiver | Position (A, s = 1) | Tolerance | Enforced by | QA |
|---|---|---|---|---|---|---|
| **K-05** | **7.0875 (9.00), hold 3** | Battle Beast `fist_L` = Left Arm (0, −1, 0)·sB ↔ opponent `fist_R` = Right Arm (0, −1, 0)·s (the knuckle end faces) | both at **K = (0, 28, 0)** | each fist ≤ 0.10 from K; the gap between fists **≤ 0.2**; the two arm axes anti-parallel within 15° (solved: 179.9°); penetration of the two arm boxes ≤ 0.1 at the contact frame | two `strike` constraints to the arena point K (his C2, its C3), window 0.10, window2 0.06, hold 0 | ANI-10, ANI-12 |
| **K-06** | **7.3375 (9.30), hold 4 = DamageAt** | Battle Beast `fist_R` = Right Arm (0, −1, 0)·sB → opponent `chest` = Torso (0, 0.4, −0.5)·s | W6 = **(3.873, 26.311, −1.995)** (his natural fist end, nominal ⟂C2) | **≤ 0.2**; the fist inside the chest band (torso-local x ∈ [−0.6, 0.6]·s, y ∈ [−0.2, 0.8]·s on the front face); the fist travel within 35° of the chest's inward normal (solved: 12.7°) | the bind-time receiver solve (§5) + his `strike` to the target's `chest` (window 0.12, window2 0.10) | ANI-10, ANI-12, CON-02 |

**New witness names** (C7 witness tables):
- the opponent: `fist_R`, `fist_L`, `chest`, `back`, `head`, `chin` = Head (0, −0.6, −0.3), `sole_R`, `sole_L`, `toe_R`, `toe_L`;
- Battle Beast: `fist_L`, `fist_R`, `palm_R`, the soles, the toes, and `maceHead` (a prop witness, ⟂C7).

**What "knuckle to knuckle" means on R6.** An R6 arm has no hand. The fist is the 1 × 1·s end face of the arm (1.5 × 1.5 for Battle Beast), and its centre is the witness, as the vault requires (`02 R6 Animation/Cinematic Atlas/Support and contact lab/Contact witnesses belong on surfaces rather than object centers.md`).
- Two end faces meeting flush at K is the contact.
- Both witnesses on K with anti-parallel arms means the faces coincide.
- An 8° error in the axes would already make the box corners penetrate by about 0.1. Hence the 15° limit.

### 3.4 Per-frame windows

τ freezes in the holds, so the contact pose is shown on every frame from the contact to the end of the hold:
- K-05: 4 identical frames (9.00, 9.0167, 9.0333, 9.05);
- K-06: 5 identical frames (9.30 → 9.3667).

**K-05: the opponent's fist** (s = 1; layers plus root; the strike constraint adds 0 here). His fist must arrive symmetrically along −d (⟂C2).

| Real | τ | `fist_R` (A) | Distance to K | Studs/frame |
|---|---|---|---|---|
| 8.8500 | 6.9375 | (−0.678, 31.984, −5.363) | 6.715 | — |
| 8.9000 | 6.9875 | (−0.706, 30.793, −3.889) | 4.839 | 0.650 (strike starts) |
| 8.9167 | 7.0042 | (−0.690, 30.356, −3.357) | 4.159 | 0.688 |
| 8.9333 | 7.0208 | (−0.639, 29.880, −2.772) | 3.410 | 0.756 |
| 8.9500 | 7.0375 | (−0.548, 29.376, −2.136) | 2.600 | 0.816 |
| 8.9667 | 7.0542 | (−0.409, 28.871, −1.453) | 1.743 | 0.861 |
| 8.9833 | 7.0708 | (−0.221, 28.398, −0.735) | 0.865 | 0.880 |
| **9.0000–9.0500** | **7.0875** | **(0.000, 28.000, 0.000)** | **0.000** | 0 (held) |
| 9.0667 | 7.1042 | (−0.003, 28.318, 0.142) | 0.349 | 0.349 (driven back and up) |
| 9.0833 | 7.1208 | (−0.002, 28.572, 0.095) | 0.580 | 0.258 |
| 9.1000 | 7.1375 | (0.013, 28.723, −0.065) | 0.726 | 0.220 |

**Reading the window.**
- The fist closes at 37–53 studs/s; its own speed along the dive adds to the arm's extension.
- Battle Beast's left fist must be ≥ 0.25 from K at 8.9833 and on K at 9.00. Both fists then arrive in the same frame, and neither crosses K before contact.
- After the hold, both fists must leave K:
  - the opponent's is driven back by `TG_RECOIL`;
  - his retracts ≥ 0.15/frame from 9.0667 (C2 requirement R4, §4.3).
  - The worst overlap of the two clashing arms in the first post-hold frame is then 0.16 at every scale. That is inside QA-ANI-12's 0.2 and inside the contact window [t_c, t_c + 0.15].

**K-06: the receiving chest** (s = 1):

| Real | τ | `chest` (A) | Distance to W6 | Studs/frame |
|---|---|---|---|---|
| 9.1500 | 7.1875 | (2.498, 27.810, −1.423) | 2.113 | — |
| 9.2000 | 7.2375 | (2.962, 27.368, −1.605) | 1.449 | 0.228 (his strike starts) |
| 9.2333 | 7.2708 | (3.267, 27.033, −1.735) | 0.978 | 0.238 |
| 9.2667 | 7.3042 | (3.570, 26.677, −1.865) | 0.493 | 0.244 |
| 9.2833 | 7.3208 | (3.722, 26.495, −1.930) | 0.247 | 0.246 |
| **9.3000–9.3667** | **7.3375** | **(3.873, 26.311, −1.995)** | **0.000** | 0 (held) |
| 9.3833 | 7.3542 | (3.817, 26.101, −2.415) | 0.473 | 0.473 (launched) |
| 9.4000 | 7.3708 | (3.761, 25.881, −2.840) | 0.955 | 0.482 |

**Reading the window.**
- The chest drifts steadily onto the meeting point (0.23–0.25 per frame), while his fist travels its 6-frame strike from his cocked position to W6 (⟂C2).
- The receiver does not lurch to meet the fist: its velocity is constant through R4 (§5.2).
- After the hold, the chest leaves at the launch velocity (0.47–0.48 per frame). His fist stops following it at the end of the hold: his correction is frozen at the contact frame and released on the 0.10 bell (no sticky attachment, as the armored-target study warns: `…Cutscene contact and continuity studies/Spider-Man 2 - keeping an armored target readable through contact and separation.md`).

**K-07: the landing** (back witness and the lowest corner of the body):

| Real | τ | s = 1: back y / lowest | s = 2: back y / lowest (floorY 0.144) |
|---|---|---|---|
| 10.1000 | 8.0708 | 4.486 / 4.013 | 4.478 / 3.531 |
| 10.1333 | 8.1042 | 3.058 / 2.716 | 3.073 / 2.389 |
| 10.1667 | 8.1375 | 1.589 / 1.407 | 1.627 / 1.262 |
| 10.1833 | 8.1542 | 0.840 / 0.746 | 0.889 / 0.702 |
| **10.2000** | **8.1708** | **0.080 / 0.080 (floor 0.08)** | **0.141 / 0.141** |

The body arrives at 0.76 studs/frame, flat and back-first, on the crash frame (C4 swaps in the crater at that frame, FX-CRASH).

### 3.5 Declared slides, snaps and spins

| Kind | Actor | τ | Detail | Why |
|---|---|---|---|---|
| slide | beast | 1.43–1.53 | `sole_L`, `sole_R`, `maceHead`, 0.6 along −z, `out2` | K-01 landing skid (brief) ⟂C2 |
| slide | beast | 8.670833–8.770833 | `palm_R`, soles, 0.4 along −z, `out2` | K-08 landing skid (brief) ⟂C2 |
| spin | target | 7.3375–8.170833 | R5 spin 0.25 turn about local +X (`out`) | the knock-down tumble (QA-ANI-03 exempt) |
| snap | target | 7.3375–7.4042 | Neck, Right, Left, RLeg, LLeg (`Middle` 0.65× entry), ≤ 45°, ≤ 3 frames | precaution: the clip measured about 25°, under 30°, in 323 |
| impulse | target | 7.0875, 7.3375, 8.170833 | R4, R5, R6 boundaries | the hit-stops and the crash |

Battle Beast's snaps (his K-05 and K-06 arm extensions) and his spins belong to C2.

## 4. The two contacts: geometry

### 4.1 K-05: fist to fist at K

**The approach vectors.**
- The opponent's fist arrives along the dive direction d = (0, −0.634, 0.773). The arm axis is solved onto that line at 0.04°, so the whole dive aims the punch.
- Battle Beast's fist arrives along −d: up 39.3° and toward −z. He is rising from below and punching up into the dive.
- The two lines are the same line. Their closing speed at contact is the dive's 40 plus his own (about 16 along the axis at his nominal post-launch velocity, ⟂C2): about 56 studs/s.
- This is the comic's geometry: the diving fist and the rising fist on one diagonal, with the sun under the gap (C1 frames it).

**The opponent at K-05** (s = 1, pose `TG_CLASH`):
- root5 = (1.500, 29.054, −1.650);
- fist offset f = fist − root = (−1.500, −1.054, +1.650), |f| = 2.46;
- the torso axis 12° below horizontal, its head leading and 1.4 to the +x side of K's line;
- its head is ≥ 0.38 from his left arm; its legs trail away from him.

**Battle Beast at K-05** (nominal, sB = 1.5, ⟂C2):
- root (2.139, 25.574, 1.918), leaning back 10°;
- Root joint (0, −18, 0): his left shoulder leads, his right shoulder is cocked back;
- Left (112.8, −26.0, −17.4): solved so that his left arm axis is exactly anti-parallel to the opponent's (179.9°);
- Right (−35, 0, 55): drawn far back and out, the haymaker loaded;
- Neck (22, 10, 0); RLeg (18, 0, 6); LLeg (−12, 0, −6).

**Where the bodies are.** The two roots are both on the +x side of K (1.5 and 2.1): each lead arm crosses from the outside shoulder toward the shared centre line. The pair's torsos are 0.6 apart in x and 4.9 apart along the axis.
- From the S05 lens (+x, looking −x), the two arms meet in the gap between the torsos.
- Each lead arm is the far arm of its body, so the fists sit 1.5–2.2 studs behind the torso planes in depth and unobstructed in the screen gap.
- Battle Beast's right arm (the haymaker) is his near arm, toward the camera, which keeps the second blow fully visible.

**Why the contact target is the fixed point K.** Neither fist aims at the other actor. K is locked, and C1's and C4's work is built on it. A fist-to-fist constraint between two moving actors would make each chase the other's already-corrected first-pass position; two constraints onto one point cannot drift apart. And the scale rule (§5) puts the opponent's fist on K before any constraint runs, so Battle Beast's motion never depends on the target's size.

### 4.2 K-06: the right fist to the chest

**His second fist** (nominal ⟂C2, τ 7.3375):
- root (2.139, 24.199, 0.668), leaning back 4°;
- Root joint (0, 32, 0): the torso has rotated 50° to his left since K-05, which brings the right shoulder through;
- Right (98.5, 32.9, 28.6), Left (40, 0, −25) (the left fist pulled back to his chest), Neck (12, −20, 0);
- his natural fist end is W6 = (3.873, 26.311, −1.995), travelling along (−0.099, 0.450, −0.888): forward, rising, and slightly inward.

It is a rising haymaker: the arm loops from drawn back and out (K-05) through his body's turn and arrives travelling up into a body that sits above him. The opponent's chest centre is 2.1 higher than his root.

**The receiver** (`TG_RECOIL`, root6 = (3.769, 26.297, −2.627)):
- the chest witness lands exactly on W6;
- its chest normal (0.208, −0.602, 0.771) faces down and toward him, so the fist enters 12.7° from straight in. That is a solid, centred hit, not a glancing one;
- its right arm is thrown back over its head (the open guard); its left arm is down and back.

**Clearances at the contact frame** (oriented boxes, lower bounds of the gap, excluding the fist/chest pair):
- its thrown-back right arm brushes his striking forearm by 0.13 at s = 1 and 0.165 at s = 0.8. This is the "through the guard" of the brief: the fist passes the opened guard on the way in. It is inside QA-ANI-12's 0.2 and inside the contact window;
- every other pair is ≥ 0.06 apart at 1.3, and further apart above.

**How the poses were chosen.** The choices came out of a sweep of the fist direction, the receiver's twist, the left-arm position and the chest band height. That sweep found that:
- a hook travelling mostly −x always passed through the opponent's left shoulder, because the arm's own pivot sits there;
- a twist of the receiver to its right (the "natural" reaction to a blow on its right fist) turned its chest away from his right hand;
- the receiver's head had to snap back (Neck 60) to clear his forearm.

The adopted combination is the only one in the sweep that kept every non-contact pair under the overlap limit at every scale.

### 4.3 What C2 must deliver (binding under brief §11.4)

| # | Requirement | Tolerance | Why |
|---|---|---|---|
| R1 | At τ 7.0875 his `fist_L` is on K | ≤ 0.10 | K-05 |
| R2 | His left arm axis at 7.0875 is within 15° of (0, 0.634, −0.773) (anti-parallel to the dive) | 15° | knuckle faces flush |
| R3 | His left fist is ≥ 0.25 from K one frame before contact (8.9833) and arrives along −d | — | no crossing before contact |
| R4 | His left fist leaves K at ≥ 0.15 per frame from 9.0667 (retract toward his chest) | — | the clashing arms separate (§3.4) |
| R5 | His right-arm strike lasts 6 frames, 7.2375 → 7.3375, after a cock of 9 frames (7.0875 → 7.2375) | owner 4–8 frames | snap |
| R6 | His natural `fist_R` end at 7.3375 is within 1.0 of W6 and travels within 25° of (−0.10, 0.45, −0.89) | 1.0 / 25° | the receiver solve (§5) absorbs up to 1.0 cleanly; beyond that the opponent's R4 velocity changes visibly |
| R7 | His root at 7.0875 within 0.5 of (2.139, 25.574, 1.918), with K-05 as above | 0.5 | the opponent's dive line was solved against it (it only fixes x) |
| R8 | His recoil after 7.3375 keeps ≥ 2 studs between the roots (nominal: from (2.14, 24.20, 0.67) to L2 at 10.70 with v0 ≈ (−0.85, 24.25, −9.13), g 60: the opponent passes below him; the closest roots are 4.15 apart, at the launch frame) | — | QA-ANI-12 |

Two consequences of the locked numbers that C2 must handle (deviation 10):
- **The lateral drift.** L is locked at x = 0 and his root must be at x ≈ 2.14 at K-05. The launch therefore carries a lateral velocity of about +2.4 studs/s (2.1 studs of drift over the flight); alternatively he can turn his body.
- **The apex.** A rise of 22 studs in 0.8875 s on g 60 puts the top of his leap within a few frames of K-05. He meets the dive at the top of his leap, which suits the comic.

The splash frame is unaffected: at τ 6.675 he is still rising, and the opponent is at (1.5, 39.09, −13.89), 15.65 up the dive line.

## 5. Target-scale adaptation with both fighters airborne

### 5.1 Why the 323 solver cannot be copied unchanged

The 323 composer adapts a grounded target (`SpiderChoreography323.lua`): per-contact z shifts and lifts ramped in before each contact (`scaleShiftAt`), plant points that move with the shift with a 0.12·s step arc (`targetPlant`), feet released during a hop (`liftRelease`), and strike corrections frozen at the contact frame (`c.pre`).

Rule 1 in `Ev.base` also scales every train-space root position in x and y about the car centreline and the roof (`p = (x·s, y·s, z)`). That is correct for a body standing on a roof at y ≈ 3. It is badly wrong here: the clash happens 28 studs above the sand, so a 2.0 target would be moved to y 56.

The vault predicted this class of failure: a contact plan that holds for one size and not another, and scaling that is applied about the wrong origin (`02 R6 Animation/Development Studies/Animation and rigging/Scale variants without stretching contact logic.md`; `…/Two-actor contact as a shared spatial solve.md`: "author around a common staging origin").

**What the airborne case changes.**
- **No supports to keep.** There are no plants, so there is no step-in, no hop and no slide to declare. A shift of the opponent's root costs nothing at the feet.
- **Shifts in three dimensions.** The shift can be a full 3D vector. 323's solver used the z axis because the target stood on a line of rail cars.
- **No rigid reach to solve.** At K-05 the opponent is both the striker and the receiver, and the meeting point is a fixed point of the arena. Its pose does not depend on its size, so the fist offset is exactly s·f, and the correct root is K − s·f in closed form: zero re-aim and no iteration.
- **A fixed fist to meet.** At K-06 the striking fist belongs to Battle Beast, whose motion does not depend on the target. The receiver can be moved in 3D until its chest witness sits on his natural fist end.
  - This is 323's rule 2 ("the receiving point becomes the point where his blow naturally ends").
  - It avoids the 323 failure at 2.3–2.65, where a rigid striker had to reach into a giant receiver and penetrated it on the way (C-25), or where two wide receivers could not both meet one striker (C-14).

### 5.2 The rule (composer copy, at bind time; ⟂C7 implements it)

`s = clamp(GetScale or Torso.Size.Y / 2, 0.8, 2.65)`, as the 323 pass-3 `C.Bind`. Then:

1. **No rule-1 scaling on airborne segments.** R1–R5 carry `airborne = true`; their positions are not multiplied by s. Only the lying segment R6 is s-dependent, through the explicit formulas of step 6.
2. **K-05 shift Δ5.** Evaluate the opponent's layered pose at τ5 = 7.0875 with zero shift (`Ev.light`), take its `fist_R` at scale s, and set Δ5 = K − fist. For the authored data this equals −(s − 1)·f, with f = (−1.500, −1.054, +1.650). Δ5 is **constant for every τ ≤ 7.0875**: the apex and the whole dive move rigidly with it, so the dive speeds, the line and the timing do not change with size.
3. **K-06 shift Δ6.** Evaluate Battle Beast's natural pose at τ6 = 7.3375 (`Ev.light("beast")`: layers only, so his own K-06 strike does not feed back), take his `fist_R` end W6, and set Δ6 = W6 − chest_s, where chest_s is the opponent's chest witness at scale s at the unshifted R4 end.
   - At s = 1 with C2's real motion this also absorbs C2's deviation from the nominal W6 (requirement R6 of §4.3).
   - If the natural fist misses the chest band by more than 0.35·s laterally, take the receiving point as the torso-front point nearest the fist (323's `surfaceNear`, 0.06 outside the face) and report `C3-SCALE-WARN K-06 band <s>`.
4. **The ramp between them is linear in τ across R4** (7.0875 → 7.3375). R4 is itself a straight line at constant velocity, so the shifted R4 stays a straight line at constant velocity, from root5 + Δ5 to root6 + Δ6.
   - The only velocity changes are at the two R4 ends, and both are inside hit-stop holds, where τ is frozen and nothing visibly moves.
   - Physically: a bigger opponent carries more of its dive momentum through the clash, so it closes the extra distance its larger chest offset needs.
   - This replaces the eased ramps of 323. An eased ramp here would add a lurch inside the 15 visible frames.
5. **Knock-down.** R5 takes p0 = the shifted R4 end (`auto` on the shifted state). v0 is solved so the root lands at the crash point of step 6 after exactly T = 0.8333: v0 = (crash − p0 + ½·g·T²·ŷ)/T with g = 36. R5 and R6 carry `shift = false`.
6. **The crater rule** (s-dependent positions of R6):
   - the soles are anchored at z −21.0 for every size: the end nearest the victor stays where he can look down at it;
   - the body extends away from him;
   - the crater prop scales and recentres to fit the body:

| Quantity | Formula | s = 1 |
|---|---|---|
| crater scale | cs = max(1, 0.9·s) (⟂C4) | 1.0 |
| crater centre | (1.0, 0, −21.0 − 2.5·s) (⟂C4) | (1.0, 0, −23.5) |
| floorY | 0.08·cs | 0.08 |
| rest root | (1.0, floorY + 0.5·s, −21.0 − 3·s) | (1.0, 0.58, −24.0) |
| crash root | rest + (0, 0, +0.6·s) | (1.0, 0.58, −23.4) |
| bounce peak | crash + (0, min(0.4·s, 1.0), −0.3·s) | (1.0, 0.98, −23.7) |

7. **Strike corrections** are solved after the shifts, as in 323 (`c.pre` at the contact frame):
   - the opponent's K-05 strike to K;
   - his K-06 strike to the opponent's `chest`;
   - his K-05 strike to K, which is independent of s.

   All of them are about zero by construction. Their job is to absorb sub-0.05 differences between this chapter's nominal and the live rigs.
8. **Report, don't hide.** For any s, the harness reports:
   - K-05 and K-06 residuals;
   - the extra R4 velocity |Δ6 − Δ5| / 0.25;
   - the apex excursion |Δ5|;
   - the crater-centre distance from the brief's X.

   It warns (`C3-SCALE-WARN`) when:
   - the extra R4 velocity exceeds 12 studs/s;
   - |Δ5| exceeds 5 (apex F±5);
   - the crater centre leaves X ± 2.

   No warning changes the motion. It is a report for the owner's review, the truthful fallback of 323.

**The composer change in one sentence (⟂C7).** In the `BeastChoreography324` copy, `scaleShiftAt` returns a 3D vector, and `Ev.base` adds it to `arena`-space segments flagged `airborne` instead of applying rule 1. The shift keys are:
- `{ t = 7.0875, mode = "pin", witness = "fist_R", at = K, hold = "before" }`;
- `{ t = 7.3375, mode = "receiver", witness = "chest", striker = { "beast", "fist_R" }, ramp = "linear", from = 7.0875 }`.

`targetPlant` and `liftRelease` are not used (no target plants). The C-09-style search loop is not needed (there is no near miss).

**Bind-time cost.** There are two closed-form solves (two light evaluations each) and one v0 solve. That is well under the 323 shell iteration (three full passes per contact plus the C-09 search), so `new()` gains nothing against its 60 ms budget (323 FOUND 3).

### 5.3 Worked numbers

Residuals are measured with the full FK at each scale (`perframe.py`). Overlaps are oriented-box lower bounds: a negative value is a guaranteed gap, a positive value a penetration depth.

**K-05 and K-06: shifts, residuals and the R4 velocity.**

| s | Δ5 (constant to 7.0875) | root5 | K-05 residual | Δ6 | root6 | K-06 residual | R4 extra / total speed |
|---|---|---|---|---|---|---|---|
| 0.8 | (−0.300, −0.211, +0.330) | (1.200, 28.843, −1.320) | 0.0002 | (+0.021, +0.003, +0.126) | (3.790, 26.300, −2.501) | 0.0004 | 1.7 / 15.3 |
| **1.0** | 0 | (1.500, 29.054, −1.650) | 0.0000 | 0 | (3.769, 26.297, −2.627) | 0.0002 | 0 / 14.8 |
| 1.3 | (+0.450, +0.316, −0.495) | (1.950, 29.370, −2.145) | 0.0002 | (−0.031, −0.004, −0.189) | (3.738, 26.293, −2.817) | 0.0006 | 2.6 / 14.5 |
| 1.6 | (+0.900, +0.632, −0.990) | (2.400, 29.686, −2.640) | 0.0004 | (−0.062, −0.008, −0.379) | (3.707, 26.288, −3.006) | 0.0005 | 5.2 / 14.6 |
| **2.0** | (+1.500, +1.054, −1.650) | (3.000, 30.108, −3.300) | 0.0002 | (−0.104, −0.014, −0.632) | (3.665, 26.283, −3.259) | 0.0004 | 8.7 / 15.5 |
| 2.3 | (+1.950, +1.370, −2.145) | (3.450, 30.424, −3.795) | 0.0003 | (−0.135, −0.018, −0.821) | (3.634, 26.279, −3.448) | 0.0005 | 11.3 / 16.7 |
| 2.65 | (+2.475, +1.739, −2.722) | (3.975, 30.793, −4.372) | 0.0003 | (−0.172, −0.023, −1.042) | (3.598, 26.274, −3.669) | 0.0005 | 14.4 / 18.4 (**warn**) |

**Clearances and the approach.**

| s | K-05 nearest non-contact pair (gap ≥) | K-06 contact frame (worst non-contact pair) | Worst between the contacts | Re-aim (both contacts) | Apex |
|---|---|---|---|---|---|
| 0.8 | 0.26 (its head ↔ his left arm) | 0.165 (its open right arm brushes his striking arm) | 0.165 | 0° | (1.20, 89.79, −75.67) |
| 1.0 | 0.38 | 0.13 (same) | 0.13 | 0° | (1.50, 90.00, −76.00) |
| 1.3 | 0.57 | gap ≥ 0.06 | 0.165 (clashing arms, first post-hold frame) | 0° | (1.95, 90.32, −76.50) |
| 1.6 | 0.76 | gap ≥ 0.24 | 0.165 | 0° | (2.40, 90.63, −76.99) |
| 2.0 | 1.01 | gap ≥ 0.49 | 0.164 | 0° | (3.00, 91.05, −77.65) |
| 2.3 | 1.19 | gap ≥ 0.68 | 0.163 | 0° | (3.45, 91.37, −78.14) |
| 2.65 | 1.24 | gap ≥ 0.89 | 0.163 | 0° | (3.98, 91.74, −78.72) |

**Knock-down and crater.**

| s | Crash root | Rest root | Crater centre z / cs | Launch v0 (speed, angle) | Arrival (speed, angle) | Bounce |
|---|---|---|---|---|---|---|
| 0.8 | (1.0, 0.48, −22.92) | (1.0, 0.48, −23.40) | −23.00 / 1.00 | (−3.35, −15.98, −24.50) 29.4 at 32.9° | 52.2 at 61.7° | 0.32 |
| **1.0** | (1.0, 0.58, −23.40) | (1.0, 0.58, −24.00) | −23.50 / 1.00 | (−3.32, −15.86, −24.93) 29.7 at 32.2° | 52.3 at 61.3° | 0.40 |
| 1.3 | (1.0, 0.744, −24.12) | (1.0, 0.744, −24.90) | −24.25 / 1.17 | (−3.29, −15.66, −25.56) 30.2 at 31.3° | 52.4 at 60.6° | 0.52 |
| 1.6 | (1.0, 0.915, −24.84) | (1.0, 0.915, −25.80) | −25.00 / 1.44 | (−3.25, −15.45, −26.20) 30.6 at 30.3° | 52.6 at 59.8° | 0.64 |
| **2.0** | (1.0, 1.144, −25.80) | (1.0, 1.144, −27.00) | −26.00 / 1.80 | (−3.20, −15.17, −27.05) 31.2 at 29.1° | 52.7 at 58.9° | 0.80 |
| 2.3 | (1.0, 1.316, −26.52) | (1.0, 1.316, −27.90) | −26.75 / 2.07 (**warn**: X + 2.75) | (−3.16, −14.96, −27.69) 31.6 at 28.2° | 52.9 at 58.2° | 0.92 |
| 2.65 | (1.0, 1.516, −27.36) | (1.0, 1.516, −28.95) | −27.62 / 2.38 (**warn**) | (−3.12, −14.71, −28.43) 32.2 at 27.2° | 53.1 at 57.4° | 1.00 |

**Reading the tables.**
- **K-05 and K-06 land within 0.001 at every scale**, against a tolerance of 0.2, with zero re-aim.
- The receiver's post-clash speed stays between 14.5 and 15.5 studs/s from 0.8 to 2.0. Only its direction rotates: a big opponent travels back along −z less, because its larger chest is already further back. So the R4 motion reads the same at every supported size.
- The first post-hold frame of the clash shows 0.16 overlap of the two clashing arms at every size. That is the fists grinding in the frame after the hold, inside the contact window and under QA-ANI-12's 0.2. It is constant because the extra R4 velocity is perpendicular to the arms.
- From 2.0 upward the margins grow: a big body's chest is further from its fist, so everything except the contact moves away from him.

### 5.4 What changes on screen (notes for C1, C4 and C8)

- **K and W6 do not move with the size of the target.** The clash flash (FX-CLASH at K) and the boom (FX-BOOM at W6 = the K-06 meeting point) are placed in fixed arena positions for every target. The S05 aim and the shake directions are independent of s, a deliberate property of this solve. C4 places both on the solved witnesses, never on part centres.
- **The splash (S04, τ 6.675).** The opponent's torso centre is at (1.5, 39.09, −13.89) at s = 1, (3.0, 40.14, −15.54) at 2.0, and (1.2, 38.88, −13.56) at 0.8.
  - A 2.0 opponent is 10 studs long on the diagonal, its feet trailing 6 studs further up the line than at s = 1.
  - C1: the QA-CAM-10 thirds test uses the torso centres, which move 2.3 studs at most over 0.8–2.0. Check that a 2.0 opponent's trailing feet stay inside the 21:9 letterbox, or widen by 3°.
- **The dive.** The whole path shifts with Δ5 (at most 2.2 studs at 2.0). The S02 apex framing should include a 2-stud margin (⟂C1).
- **The knock-down.** The arc is the same shape at every size: it leaves at 29–31 studs/s, 29–33° below horizontal, and arrives at 52–53 studs/s, 59–62° below.
- **The crater (⟂C4).**
  - It scales by cs = max(1, 0.9s) and centres at z −21.0 − 2.5s.
  - At 2.0 it is 1.8× the 281 prop (bowl 10.7 across, rim ring outer radius 10.5, rim height 2.1), centred 2.5 studs further from Battle Beast than at s = 1.
  - It clears fast (owner rule) like every crater.
- **The rim stance (⟂C2/C4).**
  - Battle Beast's K-11/K-12 soles (z −18.3…−18.7) fall between the rim ring's inner edge (z −21.0 + 0.16·s for s ≥ 1.11; −20.54 at s = 1) and its outer edge (z −21.0 + 2.73·s; −17.69 at s = 1) at every scale, so he always stands on the rim.
  - At 1.6 and above, K-10 (z −16.3) also lands on the rim's outer slope.
  - G1 bakes the rim surface height for each cs bucket ({1.0, 1.17, 1.44, 1.8, 2.07, 2.38}, interpolated between).
- **Lying.** The opponent's soles are 1.95 studs from his toes at every scale. Its head is 5·s away down the crater. Its head lift at 15.50 is a look along its own body to him.

### 5.5 The known ceiling (2.3–2.65)

The contacts are exact up to 2.65. Three things grow past what the brief's tolerances allow, and all three are reported, not hidden:
- the R4 extra velocity: 11.3 at 2.3, 14.4 at 2.65, warned above 12. The body's total speed is still 16.7–18.4, so this is a direction change more than a lurch;
- the crater centre: X + 2.75 and X + 3.62, outside F±2;
- the apex excursion: 2.6 and 3.9, inside F±5.

Patient Zero (2.3) and the giant abilities (2.65) therefore play correctly. Owner review decides whether the crater excursion matters.

Below 0.8, the composer floor stays 0.8 (323 FOUND 5): a shrunk 0.38 body is posed as 0.8, and its fist is about 1.4 studs short of K. Not asked for; flagged.

### 5.6 The scale test list (for C8)

Run the harness with a plain R6 double at s = 0.8, 1.0, 1.3, 1.6, 2.0, 2.3 and 2.65, then at 1.0 with three costume extremes:
- a cape (Thragg, or Superman if no Thragg bot exists);
- a bulky armour (a Doomsday-style block avatar);
- a held weapon (Joker's crowbar), for open question 1.

Record:
- the K-05 and K-06 residuals and the arm-axis angle;
- the QA-ANI-12 overlaps on the six R6 parts over 6.9875–7.4042;
- the K-07 penetration and the lowest corner over the crash frames;
- the extra R4 velocity and the crater excursion (§5.2 step 8);
- stills at 9.00, 9.30 and 10.20 from the shot camera and from a +x side diagnostic camera;
- whether any prop visibly passes through the other body. A prop overlap is reported, never fixed by hiding a costume piece.

## 6. Clearance against the set

All clearances are baked offline from the 281 manifests and checked in G1 on the copied meshes. Nothing is raycast at runtime: the 323 oracle failed on box hulls (323 06 log). R coordinates come from A by xR = 0.8321·xA − 0.5547·zA and zR = 0.5547·xA + 0.8321·zA.

| Element | Where | Nearest set mesh | Clearance |
|---|---|---|---|
| Apex hold | A (1.5, 90, −76) = R (43.4, −62.4), r 76 | tiers (r 63–82, top 21.4) and arcade (top 38) below | 52 above the arcade, 69 above the tiers |
| The dive line | apex → root5, x = 1.5 | SE column A (5.3, −47.7) (top 23.7): the line passes z −47.7 at y 66.8; the gate opening A (−33.3, −49.9): 35 lateral; the arcade top (38) is crossed at A z −12.6, r 12.7 (inside the open floor) | ≥ 43 |
| K-05/K-06 volume | y 22–33, z −5…+4, x −1…+5 | the NE column A (44.2, 12.9) and the NW lintel A z 45 | > 40 |
| The knock-down arc | A (3.8, 26.3, −2.6) → (1.0, 0.6, −23.4) = R (4.6, −0.1) → (13.8, −18.9) | inside the 281 clear square (R \|x\|, \|z\| < 25, flat sand); SSE stump A (−12.1, −40.2) | ≥ 20 |
| Crater, s = 1 | centre A (1.0, −23.5) = R (13.9, −19.0), rim radius 5.8 | the clear square edge zR −25 | the rim reaches zR −24.0: fits |
| Crater, s ≥ 1.3 | rim radius 6.8 (1.3) … 10.5 (2.0) | `BB281_Mounds_01_Sand` (a merged sand-mound group, 125 × 118, 1.58 high; individual mounds are not in the manifest) | **unknown**: G1 tests the scaled crater footprint against the Mounds mesh (open question 4) |
| Lying body | soles z −21.0, head top z −21.0 − 5s, arms ±(1 + 0.5 cos Z + 1.5 sin Z + 0.5)·s | the crater bowl radius 2.96·cs | the bowl covers the body's length at every s (s = 1: bowl [−26.46, −20.54] ⊇ body [−26.0, −21.0]); arms at Z ±35 reach 2.77·s: inside the bowl at s ≤ 1.1, and up to 0.11·s onto the foot of the rim above that (at ±55 they would reach 3.0·s, well onto the slope); G1 checks the rim's inner slope, and if it rises more than 0.1 there the lying arms go to Z ±25 |
| Battle Beast vs the opponent | the whole flight | — | roots ≥ 4.15 apart after K-06; the opponent passes under his recoil |
| Battle Beast's rim stance vs the opponent's soles | his toes at z −19.05 | its soles at −21.0 | 1.95 at every s |

The opponent never comes within 20 studs of any column, stump, lintel or tier. The only set interactions are the sand at the crash and the crater prop, both specified above.

## 7. Data

The blocks below are Lua table literals in the 323 schema with the brief §9.3 deltas: arena space, τ times, and the actor key `beast` for Battle Beast. All values are at s = 1.
- Comments are on their own lines (owner rule: no mid-line comments).
- Times after real 8.75 that must fall on a rendered frame are written `n.25 / 60` (§0).
- Fields marked ⟂C7 are new to the 324 composer copy: `airborne`, `shift`, `solveV0`, `bind`, `crater`, and the 3D `scaleShift` modes.

### 7.1 Target-only poses (`poses` child)

```lua
-- C3 target-only poses. Joint values {rx, ry, rz} in the game convention (brief 9.5), torso space. Root joint carries the body tilt.
local TARGET_POSES = {
	-- B2 apex hold: upright, arms loose, chin down, head turned to its left over the arena (the look then finds Battle Beast)
	TG_APEX = { Root = {-4, 0, 0}, Neck = {-20, 24, 0}, Right = {8, 0, 12}, Left = {8, 0, -12}, RLeg = {-4, 0, 3}, LLeg = {6, 0, -3} },
	-- B2 tip-over midpoint (3.20)
	TG_TIP = { Root = {-50, 0, 0}, Neck = {12, 0, 0}, Right = {95, 0, 12}, Left = {-20, 0, -25}, RLeg = {-6, 0, 4}, LLeg = {-12, 0, -4} },
	-- B3 dive: torso 12 deg below horizontal, right arm axis exactly on the dive line d (solved), legs trailing together
	TG_DIVE = { Root = {-102, 0, 0}, Neck = {45, 0, 0}, Right = {152.7, 0, 0}, Left = {-35, 0, -30}, RLeg = {-8, 0, 4}, LLeg = {-14, 0, -4} },
	-- B4 slow-motion coil and splash pose: right shoulder rolled into the line, left arm drawn back, fist still forward
	TG_DIVE_COIL = { Root = {-102, 10, 0}, Neck = {48, -8, 0}, Right = {152.7, 0, 0}, Left = {-58, 0, -35}, RLeg = {-6, 0, 4}, LLeg = {-18, 0, -4} },
	-- B4 ramp-out re-chamber (6.9875): shoulder rolled away, fist pulled 43 deg back
	TG_RECHAMBER = { Root = {-98, -14, 0}, Neck = {45, 4, 0}, Right = {110, 0, 20}, Left = {-25, 0, -32}, RLeg = {-10, 0, 4}, LLeg = {-14, 0, -4} },
	-- K-05 contact pose (= the solved dive geometry: fist_R exactly on K at root5)
	TG_CLASH = { Root = {-102, 0, 0}, Neck = {45, 0, 0}, Right = {152.7, 0, 0}, Left = {-35, 0, -30}, RLeg = {-8, 0, 4}, LLeg = {-14, 0, -4} },
	-- K-06 contact pose: body swung up under its stopped arm, chest open to him, head snapped back, guard thrown back and wide
	TG_RECOIL = { Root = {-38, 12, 0}, Neck = {60, -6, 0}, Right = {200, 0, 45}, Left = {-90, 0, -20}, RLeg = {-14, 0, 5}, LLeg = {4, 0, -5} },
	-- B6 flight: jack-knifed around the blow while flying back-first (under the Middle clip, then on its own)
	TG_HIT = { Root = {0, 0, 0}, Neck = {-20, 0, 0}, Right = {140, 0, 75}, Left = {-50, 0, -80}, RLeg = {40, 0, 6}, LLeg = {32, 0, -6} },
	-- B6 limbs into the floor plane before the crash
	TG_DOWN_PRE = { Root = {0, 0, 0}, Neck = {-10, 0, 0}, Right = {30, 0, 40}, Left = {30, 0, -40}, RLeg = {14, 0, 8}, LLeg = {8, 0, -8} },
	-- K-07 and B7-B9 lying on its back: arms in the floor plane (Shoulder X <= 10 keeps the arm tops out of the floor)
	TG_DOWN = { Root = {0, 0, 0}, Neck = {-4, 0, 0}, Right = {0, 0, 35}, Left = {0, 0, -35}, RLeg = {8, 0, 8}, LLeg = {2, 0, -8} },
	-- K-07 bounce jolt (8.270833)
	TG_DOWN_JOLT = { Root = {0, 0, 0}, Neck = {-20, 0, 0}, Right = {10, 0, 42}, Left = {10, 0, -42}, RLeg = {30, 0, 10}, LLeg = {22, 0, -10} },
	-- foeStir 15.50: the head lifts along its own body toward him, one hand stirs, one leg draws up
	TG_STIR = { Root = {0, 0, 0}, Neck = {-24, 10, 0}, Right = {10, 0, 28}, Left = {10, 0, -35}, RLeg = {20, 0, 8}, LLeg = {2, 0, -8} },
}
```

### 7.2 `actors.target`

```lua
-- target child (C3). Arena space A, s = 1. The composer applies C3 section 5.2 at bind for other scales.
local TARGET = {
	witness = {
		fist_R = {"Right Arm", {0, -1, 0}}, fist_L = {"Left Arm", {0, -1, 0}},
		chest = {"Torso", {0, 0.4, -0.5}}, back = {"Torso", {0, 0, 0.5}},
		head = {"Head", {0, 0, 0}}, chin = {"Head", {0, -0.6, -0.3}},
		sole_R = {"Right Leg", {0, -1, 0}}, sole_L = {"Left Leg", {0, -1, 0}},
		toe_R = {"Right Leg", {0, -1, -0.5}}, toe_L = {"Left Leg", {0, -1, -0.5}},
	},
	-- C3 5.2: K-05 pins fist_R on K (constant shift before 7.0875); K-06 puts the chest on Battle Beast's natural fist_R (linear over R4)
	scaleShift = {
		{ 425.25 / 60, contact = "K-05", mode = "pin", witness = "fist_R", at = { space = "arena", pos = {0, 28, 0} }, hold = "before" },
		{ 440.25 / 60, contact = "K-06", mode = "receiver", witness = "chest", striker = { actor = "beast", witness = "fist_R" }, ramp = "linear", from = 425.25 / 60 },
	},
	-- C3 5.2 step 6: lying positions as functions of s (soles anchored at z -21.0); crater scale and centre are C4's prop rule
	crater = { x = 1.0, soleZ = -21.0, csPerS = 0.9, floorPerCs = 0.08, crashAhead = 0.6, bouncePerS = 0.4, bounceMax = 1.0, peakBack = 0.3 },
	root = {
		{ kind = "keys", space = "arena", airborne = true, t0 = 0.00, t1 = 2.90, keys = {
			{0.00, {1.5, 89.10, -76.0}, 180, 0, 0, "hold"}, {2.00, {1.5, 89.10, -76.0}, 180, 0, 0, "hold"},
			{2.90, {1.5, 90.00, -76.0}, 180, 0, 0, "smooth", vel = {0, 0, 0}} } },
		{ kind = "keys", space = "arena", airborne = true, t0 = 2.90, t1 = 3.40, keys = {
			{2.90, {1.5, 90.00, -76.0}, 180, 0, 0, "hold"}, {3.00, {1.5, 90.00, -76.0}, 180, 0, 0, "hold"},
			{3.40, {1.5, 88.611, -74.306}, 180, 0, 0, "linear", vel = {0, -6.944, 8.472}} } },
		{ kind = "keys", space = "arena", airborne = true, t0 = 3.40, t1 = 425.25 / 60, keys = {
			{3.40, {1.5, 88.611, -74.306}, 180, 0, 0, "linear", vel = {0, -6.944, 8.472}},
			{425.25 / 60, {1.5, 29.054, -1.650}, 180, 0, 0, "linear", vel = {0, -25.356, 30.936}} } },
		{ kind = "keys", space = "arena", airborne = true, impulse = true, t0 = 425.25 / 60, t1 = 440.25 / 60, keys = {
			{425.25 / 60, {1.5, 29.054, -1.650}, 180, 0, 0, "hold"}, {440.25 / 60, {3.769, 26.297, -2.627}, 180, 0, 0, "linear"} } },
		{ kind = "ballistic", space = "arena", airborne = true, impulse = true, shift = false, solveV0 = "crash", t0 = 440.25 / 60, t1 = 490.25 / 60,
			p0 = "auto", v0 = {-3.32, -15.86, -24.93}, g = {0, -36, 0}, rot0 = {180, 0, 0},
			spin = { axis = {1, 0, 0}, turns = 0.25, ease = "out" }, orient = "spin" },
		{ kind = "keys", space = "arena", impulse = true, shift = false, t0 = 490.25 / 60, t1 = 958.25 / 60, keys = {
			{490.25 / 60, {1.0, 0.58, -23.40}, 180, 90, 0, "hold", bind = "crash"},
			{499.25 / 60, {1.0, 0.98, -23.70}, 180, 84, 0, "out", bind = "peak"},
			{508.25 / 60, {1.0, 0.58, -24.00}, 180, 90, 0, "in", bind = "rest"},
			{958.25 / 60, {1.0, 0.58, -24.00}, 180, 90, 0, "hold", bind = "rest"} } },
	},
	body = {
		{ kind = "keys", t0 = 0.00, t1 = 958.25 / 60, mode = "override", mask = "full", blendIn = 0, blendOut = 0, keys = {
			{0.00, pose = "TG_APEX", ease = "hold"}, {3.00, pose = "TG_APEX", ease = "hold"},
			{3.20, pose = "TG_TIP", ease = "smooth3"}, {3.40, pose = "TG_DIVE", ease = "smooth3"},
			{6.40, pose = "TG_DIVE", ease = "hold"}, {6.66, pose = "TG_DIVE_COIL", ease = "smooth"},
			{6.70, pose = "TG_DIVE_COIL", ease = "hold"}, {419.25 / 60, pose = "TG_RECHAMBER", ease = "smooth"},
			{425.25 / 60, pose = "TG_CLASH", ease = "in2"}, {440.25 / 60, pose = "TG_RECOIL", ease = "out"},
			{458.25 / 60, pose = "TG_HIT", ease = "smooth"}, {484.25 / 60, pose = "TG_DOWN_PRE", ease = "smooth"},
			{490.25 / 60, pose = "TG_DOWN", ease = "linear"}, {496.25 / 60, pose = "TG_DOWN_JOLT", ease = "out"},
			{508.25 / 60, pose = "TG_DOWN", ease = "smooth"}, {796.25 / 60, pose = "TG_DOWN", ease = "hold"},
			{820.25 / 60, pose = "TG_STIR", ease = "smooth"}, {838.25 / 60, pose = "TG_STIR", ease = "hold"},
			{874.25 / 60, pose = "TG_DOWN", ease = "smooth"}, {958.25 / 60, pose = "TG_DOWN", ease = "hold"} } },
		{ kind = "clip", src = "TacPack323/BlockBreak", t0 = 425.25 / 60, t1 = 440.25 / 60, from = 0, speed = 1, mask = {"Right"}, weight = 0.45, blendIn = 0.05, blendOut = 0.08 },
		{ kind = "clip", src = "HitPack323/Middle", t0 = 440.25 / 60, t1 = 470.25 / 60, from = 0, speed = 0.65, mask = {"Neck", "Right", "Left", "RLeg", "LLeg"}, weight = 1, blendIn = 0.10, blendOut = 0.15 },
		{ kind = "clip", src = "HitPack323/DownedHit", t0 = 490.25 / 60, t1 = 10.05, from = 0, speed = 0.85, mask = {"Neck", "Right", "Left"}, weight = 1, blendIn = 0.06, blendOut = 0.25 },
		{ kind = "clip", src = "HitPack323/Stunned", t0 = 10.00, t1 = 793.25 / 60, from = 0, speed = 1, loop = true, mask = "head", weight = 0.4, blendIn = 0.30, blendOut = 0.20 },
		{ kind = "clip", src = "HitPack323/Stunned", t0 = 877.25 / 60, t1 = 958.25 / 60, from = 0, speed = 1, loop = true, mask = "head", weight = 0.4, blendIn = 0.30, blendOut = 0 },
		{ kind = "noise", t0 = 2.60, t1 = 3.00, joints = {"Root"}, amp = 0.6, hz = 0.6, seed = 42 },
		{ kind = "noise", t0 = 508.25 / 60, t1 = 958.25 / 60, joints = {"Root"}, amp = 0.5, hz = 0.3, seed = 41 },
	},
	cons = {
		{ kind = "strike", limb = "Right", witness = "fist_R", at = { space = "arena", pos = {0, 28, 0} }, t = 425.25 / 60, window = 0.10, window2 = 0.06, hold = 0, t0 = 419.25 / 60, t1 = 7.15 },
		{ kind = "look", at = { actor = "beast", witness = "head" }, lead = 4, maxYaw = 60, maxPitch = 70, rootShare = 0, t0 = 2.75, t1 = 425.25 / 60, blendIn = 0.15, blendOut = 0.10 },
		{ kind = "look", at = { actor = "beast", witness = "head" }, weight = 0.6, lead = 6, maxYaw = 30, maxPitch = 40, rootShare = 0, t0 = 796.25 / 60, t1 = 874.25 / 60, blendIn = 0.20, blendOut = 0.25 },
	},
}
```

**Notes on the data.**
- **R6 `bind` keys and `solveV0`.** These are replaced at bind by the §5.2 formulas. At s = 1 the written numbers are exact, so a composer without the fields still plays the s = 1 performance correctly (draft mode).
- **Hermite segments.**
  - R2 and R3 use `vel` on their keys, so their Hermite segments are constant-acceleration (the composer's `n == 2` Lerp shortcut only applies without `vel`).
  - R4 has two keys and no `vel`, so it is the linear Lerp the scale ramp needs.
  - R1's `vel = {0, 0, 0}` at 2.90 makes the apex arrival explicit.
- **Validator rule 9.** No neighbour key pair in the main layer exceeds 150° on any joint. The largest is 114° (the Right arm, `TG_HIT` → `TG_DOWN_PRE`, over 26 frames); the K-05 recoil is 65° (Root, `TG_CLASH` → `TG_RECOIL`).
- **Validator rule 7.** Three declared impulses: R4 at 7.0875, R5 at 7.3375 and R6 at 8.170833 (open question 2).
- **Looks.** The dive look's maxPitch is 70 because, in the dive, Battle Beast is almost "above the head" in torso space. The composer's yaw fade (323 pass 2) handles the near-axis case without a flip.

### 7.3 Constraints C2 pastes into `actors.beast.cons` (owned by C3)

```lua
-- Battle Beast contact constraints owned by C3 (C2 keeps his layers; these enforce K-05 and K-06).
local BEAST_CONTACT_CONS = {
	{ kind = "strike", limb = "Left", witness = "fist_L", at = { space = "arena", pos = {0, 28, 0} }, t = 425.25 / 60, window = 0.10, window2 = 0.06, hold = 0, t0 = 419.25 / 60, t1 = 7.15 },
	{ kind = "strike", limb = "Right", witness = "fist_R", at = { actor = "target", witness = "chest" }, t = 440.25 / 60, window = 0.12, window2 = 0.10, hold = 0, t0 = 433.25 / 60, t1 = 7.45 },
}
-- Battle Beast witnesses C3 needs (part-local, scaled by sB): fist_L = {"Left Arm", {0, -1, 0}}, fist_R = {"Right Arm", {0, -1, 0}},
-- palm_R = {"Right Arm", {0, -1, 0}}, sole_L/sole_R = Leg {0, -1, 0}, toe_L/toe_R = Leg {0, -1, -0.5}, head = {"Head", {0, 0, 0}},
-- maceHead = prop witness on the double's mace head part (lowest point), defined by C7 with the mace detach.
```

`hold = 0` everywhere: the 324 hit-stops freeze τ, so a non-zero `hold` would add a full-weight plateau after the frozen frames instead of during them. The 323 strikes carried `hold = 2` because their catch-up map stretched τ.

### 7.4 Declared slides, snaps and spins (spec-level rows)

```lua
-- slides: {actor, {witnesses}, t0, t1, dist, dir = {...}, space = ...} (the 323 Spec.slides row format)
local SLIDES = {
	{ "beast", {"sole_L", "sole_R", "maceHead"}, 1.43, 1.53, 0.6, dir = {0, 0, -1}, space = "arena" },
	{ "beast", {"palm_R", "sole_L", "sole_R"}, 520.25 / 60, 526.25 / 60, 0.4, dir = {0, 0, -1}, space = "arena" },
}
-- declared hit snaps (C8 QA-ANI-02): {actor, joints, t0, t1, max}
local SNAPS = {
	{ "target", {"Neck", "Right", "Left", "RLeg", "LLeg"}, 440.25 / 60, 444.25 / 60, max = 45 },
}
-- declared spins (QA-ANI-03): every ballistic spin row; for the target only R5 (7.3375-8.170833, 0.25 turn about local +X)
```

## Conflicts and open questions for the lead

Each question has a default; the lead decides in 04.

1. **Held weapons on the opponent double.** Brief §3.3 (locked) keeps the target's "cape, armour, weapon", while the §9.2 runtime flow dresses both doubles by hiding held weapons. A sword or crowbar welded to the right hand would cut through Battle Beast's fist at K-05.
   *Default:* follow §9.2 for tools gripped in the hands (hidden on the double only, for the whole scene). Every worn costume piece, cape and armour plate is kept. The 1.0-scale crowbar test of §5.6 records what the alternative would look like.
2. **An impulse boundary outside a hit-stop.** The crash (K-07, 10.20) reverses the opponent's velocity in one frame, and 323 R-29 whitelists impulses only inside hit-stops.
   *Default:* whitelist declared ground-impact contacts (K-07) as impulse boundaries. The crater burst and S06's wide frame carry the frame.
3. **The opponent's gravity.**
   *Default:* g = 36 for its one ballistic arc, the 323 target value. It reproduces the brief's mean knock-down (44 studs/s at 49°) with a steepening arc. With 60 the arc leaves almost flat (13°) and would read as a float, then a drop.
4. **The crater follows the body.**
   *Default:* the crater prop scales by cs = max(1, 0.9s) and centres at z −21.0 − 2.5s (⟂C4). G1 tests the scaled footprint against the `BB281_Mounds_01_Sand` mesh. If a mound section intersects the scaled crater, C4 lowers that section under the rim for the scene (prop only, restored with the stage). The alternative is to cap cs at 1.44 and accept the legs of a 2.0 body on the rim slope (about 0.3 of penetration).
5. **`Middle` instead of `Heavy` for K-06.**
   *Default:* `Middle` at 0.65×, mask without Root (§2.7). `A.Pick` would choose `Heavy1` from the root offset; the contact itself is dead-centre.
6. **The linear R4 ramp.**
   *Default:* linear, with both velocity steps inside the K-05 and K-06 holds (§5.2 step 4). An eased ramp would add a visible lurch inside the 15 frames between the hits.
7. **Battle Beast's lateral drift.** L is locked at x 0, while his root must be at x 2.14 at K-05.
   *Default:* C2 adds vx ≈ +2.4 to his launch (2.1 studs of drift over the 0.89 s flight, toward the S03 camera). The alternative is a turn of his body (open to C2).
8. **The 2.3–2.65 warnings.** The R4 extra velocity exceeds 12 studs/s (2.65) and the crater centre leaves X ± 2 (2.3, 2.65).
   *Default:* play the solved motion and report (`C3-SCALE-WARN`); the contacts themselves are exact.
9. **The double in the sky before S02.** From 0.00 the opponent hangs at the apex (A z −76, y 89), behind S01's lens.
   *Default:* no visibility track. C1 confirms that no S01 lens frames the −z sky above y 60. Otherwise C7 parks the double's transparency at 1 until 2.55.
10. **`DownedHit` arms on a supine body.** Its arm values were not re-measured against the floor offline. 323 used the same mask on a body lying on its train roof, so the risk is small but unmeasured.
    *Default:* keep it, with C8's QA-ANI-13 lowest-corner probe over real 10.20–12.10 (the clip's span). If it dips more than 0.1, mask `DownedHit` to Neck only and let `TG_DOWN`/`TG_DOWN_JOLT` carry the arms.

## Conflicts with the master brief

Every locked item is kept:
- K (0, 28, 0);
- the rate map and holds;
- the events marked L (cuts, launch 6.20, clash 9.00, blow 9.30 = DamageAt, roar 13.30, end);
- Duration 18.00;
- the screen-direction law;
- the opponent decision.

The deviations from unlocked text, each with its reason:

1. **The knock-down speed** (§7.1, "≈ 45 studs/s at ≈ 50°"). Ballistic on g 36, it leaves at 29.7 studs/s at 32° and arrives at 52.3 studs/s at 61°. The mean, 44 at 49°, is the brief's figure; a straight 45 at 50° would need no gravity.
2. **The apex** is at (1.5, 90, −76), not x 0 (F±5): the dive plane is the opponent's root line, 1.5 to the +x side of K. It also moves with the scale shift: ≤ 2.2 at 2.0, 3.9 at 2.65.
3. **X** (the crater centre) is (1.0, 0, −23.5) at s = 1, inside F±2. It moves with the body: z = −21.0 − 2.5s, exactly at the F±2 limit at 2.0, and beyond it at 2.3–2.65 (reported).
4. **The crater prop scales** with the opponent (cs = max(1, 0.9s)). The brief treats the 281 crater as fixed.
5. **The K-06 reaction** is `HitPack323/Middle`, not "Heavy or KICKED-style keys" (§2.7). A key layer (`TG_HIT`) still shapes the flight under and after it.
6. **The pair's line is offset to +x.** The opponent's root is at x 1.5–3.8 and Battle Beast's at 2.1, because the two lead fists meet at K from their outside shoulders. With L locked at x 0, Battle Beast drifts 2.1 studs in x during his leap (⟂C2).
7. **Battle Beast meets the clash at the top of his leap.** He is still rising through the splash frame (τ 6.675), but a 22-stud rise in 0.89 s on g 60 reaches its apex within a few frames of K-05 (§7.1 says "rising"; C2 decides).
8. **Contact times after real 8.75 are on a quarter-frame τ grid** (7.0875 = 425.25/60, 7.3375 = 440.25/60, crash 490.25/60). The brief's "60 fps grid" is honoured in real time: these values fall on rendered frames. They are not snapped.
9. **The crash is an impulse outside a hit-stop** (open question 2).
10. **Rule 1** (x and y scaled about the floor) is disabled on airborne segments. A 3D closed-form shift replaces 323's z shell shift and lift (§5).
11. **Held weapons:** §3.3 and §9.2 disagree (open question 1).
12. **The lying orientation** is head away from Battle Beast, soles toward him: it falls back-first along −z. The brief does not specify it; the stir makes the lift a look at him along its own body.
13. **Strike `hold = 0`.** The 324 hit-stops freeze τ, so the 323 practice of `hold = 2` would add a full-weight plateau after the holds.
14. **More poses than the brief lists.** The brief's `TG_APEX`, `TG_DIVE`, `TG_RECOIL`, `TG_HIT` and `TG_DOWN` are kept. `TG_TIP`, `TG_DIVE_COIL`, `TG_RECHAMBER`, `TG_CLASH`, `TG_DOWN_PRE`, `TG_DOWN_JOLT` and `TG_STIR` are added (§7.1).
    - `TG_RECOIL` is the end of the K-05 recoil and the K-06 contact pose.
    - `TG_HIT` is the flight after K-06; its reaction itself is the `Middle` clip.

## Ledger adoptions

Filled in the reconciliation pass (02 §6). Each ledger entry that names C3 under "Applies to", or as a proposal, will be listed here as adopted (with the section) or rejected (with the brief §11 reason). No entries had been reconciled when this was written.

## Reference receipts

| Id | Source | Time / file | Review mode | Taken | Not taken | Limitation |
|---|---|---|---|---|---|---|
| RC3-01 | The comic splash (M1), the lead's words in brief §1.1 | — | description | the diving fist and the rising fist on one diagonal; the opponent upper right, fist forward; Battle Beast lower left, arm drawn back; the sun under the gap (→ K-05 on the dive line, §4.1) | the blood | no image exists in the vault |
| RC3-02 | Thragg teaser sheet `90 Research Archive/Campaigns/Intensive Research 2026-10-15/Evidence/ZmXJnIGPNh8-s4-overview-sheet.jpg` | 8.438 / 14.062 / 17.812 s | sampled frames (the 16-cell sheet, viewed) | a small upright figure floating still above a broken arena (17.812) → the apex hold; frontal flight, fists low at the sides, cape spread (8.438) → the relaxed apex arms and the open left arm; a centred stance in a doorway (14.062) → one dominant silhouette | the red ground and red smears (15.938, 17.812), the moustache and costume as requirements (the opponent is any hero), branding | a montage; no continuous action, no audio |
| RC3-03 | M2 `01 Cutscenes/Cinematic Atlas/Character motion evidence/Frames/R7N_dKZyetI-flight-1.jpg` | 271.50, 272.00, 274.00 s | sampled frames (sheet viewed) | the Viltrumite flying punch: lead arm forward, body on a diagonal, legs trailing (272.00) → `TG_DIVE`; a thin ring with a broken rim around a punch (274.00) → noted for C4 only | the blood and injuries (270.00, 273.50), the cape cloth | 0.5 s sampling |
| RC3-04 | M2 `…/Frames/R7N_dKZyetI-approach-1.jpg` | 108.00–110.75 s | sampled frames (sheet viewed) | the arm drawn back with the shoulder turned (108.00) → `TG_RECHAMBER`; the fist fully out with the torso behind it (109.00) → `TG_CLASH`; the receiver's head driven back by the blow (109.25) → `TG_RECOIL` Neck 60 | the blood on faces and fists; the white streak frame (110.50, owner: no white) | sampled |
| RC3-05 | `04 Characters and Pop Culture/SMASH Roster/Media/Kit 324j/Invincible 324j review sheet.jpg` | `089Cross` 0.35 / 0.55, `089Flight` 0.35 | sheet viewed (Blender stills of the game's own clips) | the game's existing Viltrumite flight silhouette (flat out, lead arm forward, legs trailing) → `TG_DIVE` stays in the family the game already shows | — | stills of baked clips, not Studio |
| RC3-06 | `HitPack323`, `TacPack323` clip facts | 323 C3 §0; 323 `_editlog.txt` | data (measured in 323, not re-decoded here) | `Middle` at 0.65×, `DownedHit` 0.85×, `Stunned` 0.4, `BlockBreak` arms; blend-in lessons | — | not re-measured offline in this pass |
| RC3-07 | `02 R6 Animation/SMASH Production/Animations 323.md` | the hit mapping | read | heavy hit by side or `Middle Hit` dead-centre; launched knockdown = `Getting Hit Downed`; blocked hit = first half of `Block Hit/Break`; airborne victims take hits on the upper body | the gameplay mappings themselves | Edit-verified there, not Play-tested |
| RC3-08 | `Blender/BattleBeast281/out/BB281_FX_manifest.json`, `BB281_Ruins_manifest.json` | `BB281_Crater_01…04`, `PillarCrack`, `_hero`, Columns, Rubble, Mounds, Gate | data read | bowl plate y 0.07/0.02, bowl 5.93 across, rim ring 11.6 × 1.18, the clear square, column bases and tops, gate bounds | the mesh VFX entries | Mounds and Rubble only as merged-group bounds |
| RC3-09 | `Pending323/spider323/src/SpiderChoreography323.lua`, `src/data/target.lua`, `_editlog.txt`; 323 C3, 05 Build sheet, 06 Build log (passes 1–3) | — | code and notes read | `scaleShiftAt`, `targetPlant`, `liftRelease`, `aimLimb`, `applyCons`, the strike bell and frozen `pre` correction, `C.Bind` 0.8–2.65, `snapT`, root Hermite with `vel`, the slide row format; what failed at 2.3–2.65 (C-09, C-14, C-25) and why | the train integrator, plants, `surfaceNear` as the primary rule | — |
| RC3-10 | Vault notes, read in full (listed below) | — | read | the shared spatial solve and staging origin; surface witnesses; fixed-length reach; the support ledger (here: no supports, which is why the airborne solve is closed-form); the receiver-intent column; contact ambiguity tests (arrival, contact, departure); threat stops; held aftermath with an attention task; whole-body acting change; aerial body-space contracts; flight built from destinations; the fast final punch read through setup and consequence; impact composed in screen space | — | written guidance; their own media were not re-viewed |

The notes read in full for RC3-10:
- **Animation and rigging** (`02 R6 Animation/Development Studies/Animation and rigging/`): Two-actor contact as a shared spatial solve; A contact ledger for changing support; Scale variants without stretching contact logic; Blend windows that preserve contact poses; R6 crouches and kicks owner standard.
- **Concepts** (`14 Studio Production/Knowledge/Concepts/`): Confirmed outcomes and visual feedback; Startup threat and recovery as promises; Support contacts and root motion.
- **Comparisons** (`14 Studio Production/Knowledge/Comparisons/`): Foot contact versus whole body coordination; Scale changes with a readable character anchor; Slash silhouette versus confirmed impact.
- **Cinematic VFX Atlas** (`90 Research Archive/Campaigns/Cinematic VFX Atlas 2026-10-15/`):
  - Cutscene contact and continuity studies (all eight and the index);
  - Support and contact lab (all six and the index);
  - Cinematic acting and aftermath studies (all six);
  - Cutscene direction: Preserving the opponent as a believable participant; Aerial exchanges need a shared body-space contract; Flight choreography built from destinations and decisions; A fast final punch that still reads as the culmination; Compose the impact in screen space before adding shock.
- **Roblox Development Encyclopedia** (`02 R6 Animation/Development Encyclopedia/Combat Animation Studies/`):
  - the Claude brief and the comparison matrix;
  - Production Lab 01–04;
  - Animation Direction 01–04;
  - Anime and Fighting Games 01–06;
  - Roblox Combat 01–03.
- **Heroes and characters:** `04 Characters and Pop Culture/SMASH Roster/Thragg.md`; `04 Characters and Pop Culture/Quality Expansion/Characters/Thragg.md`; the Thragg study; `04 Characters and Pop Culture/SMASH Roster/Invincible.md`; `04 Characters and Pop Culture/SMASH Roster/Invincible/Upgrade 324.md`.
- **Rules:** `99 Vault Administration/Rules/INDEX.md`; `99 Vault Administration/Rules/Owner preferences.md`.

*The contact geometry in this chapter was solved offline at s = 0.8, 1.0, 1.3, 1.6, 2.0, 2.3 and 2.65 with a nominal Battle Beast (⟂C2). No Studio, Play or harness run has verified it (Studio is staged). C8's probes, run on C2's real motion, and the owner's Play check are the acceptance.*
