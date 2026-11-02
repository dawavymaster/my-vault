---
title: "Spins: keys per revolution and axis control"
tags: [research, animation, r6, spins, rotation, twitch]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Spins: keys per revolution and axis control

**Purpose:** author R6 spinning kicks, spinning haymakers and tumbles that rotate the intended way, at the intended speed, without the one-frame flips that rotation interpolation causes.

## Mechanism

Keyframe rotations between two orientations are interpolated along the **shortest path** (typically with quaternions). Consequences:

- a key at 0° and a key at 270° interpolate as **−90°**, the wrong way;
- a key at 0° and 180° is ambiguous: either way is "shortest", so tiny numeric differences flip the direction between exports;
- a single Euler channel that wraps (179° → −179°) can produce a near-full reverse spin for one interval.

The vault's [rotation continuity note](../../Development%20Studies/Animation%20and%20rigging/Rotation%20continuity%20through%20turns%20and%20spins.md) covers the general unwrap problem. This note gives spin-specific numbers for R6 combat.

## Rules for R6

1. **Keys at most 90° apart along the spin**, and preferably 60–72° for fast spins: 4–6 keys per revolution. Then every interval's shortest path is unambiguous and in the intended direction.
2. **Decide which joint carries the spin:**

   | Spin type | Carrier |
   |---|---|
   | Gameplay spin (spinning kick, spin haymaker) | The **RootJoint** (visual torso + legs rotate together about the vertical axis through the torso centre), *or* the HRP if gameplay should face the new direction afterwards |
   | Cinematic tumble / flip | RootJoint pitch or roll, with the root height animated so the body's centre follows a believable arc |
   | Pivot on a support foot | Rotate about the **foot**, not the torso centre: root position = foot + R(ψ) × (root − foot) each key. Otherwise the planted foot orbits and slides ([hip-shoulder note](12%20Faking%20hip-shoulder%20separation.md)) |

3. **Angular speed shape:** slow start (anticipation coil, 0–30° over 6–10 f), fastest through the middle (40–60° per frame, which reads as a whip at 60 fps), slowing into contact only if the contact is a hold. For a kick contact mid-spin, keep the speed through contact and decelerate in the follow-through.
4. **Total revolution time at 60 fps:**
   - fast gameplay 360° in 8–12 f (0.13–0.2 s);
   - readable cinematic spin in 14–20 f;
   - slower than about 24 f reads as a turntable unless the body changes shape during it.
5. **Spotting:** the head holds the target until neck yaw reaches about 60–70°, then whips ([head and gaze](17%20Head%20and%20gaze%20during%20strikes.md)).
6. **Shape change during the spin:** tuck the arms in (out 10–20) during the fast middle, then open (out 60–90) for the strike. This sells angular momentum (spinning faster when tucked) and gives the silhouette a change.
7. **Trails reveal wrong-way arcs.** After authoring, enable a Trail on the striking limb and check the drawn arc direction ([smears](08%20Smears%20with%20non-mesh%20carriers.md)).

## Example key spacing: 360° spin kick, 12 frames of rotation

| Frame | Root yaw (cumulative) | Per-frame |
|---|---|---|
| 0 | 0 | — |
| 3 | 30 | 10 |
| 5 | 90 | 30 |
| 7 | 180 | 45 |
| 9 | 270 | 45 |
| 10 | 315 (contact) | 45 |
| 12 | 360 | 22.5 |

Keys are never more than 90° apart. Store **cumulative** angles in authoring data (0, 90, 180, 270, 360) rather than wrapped values (0, 90, 180, −90, 0).

## Failure checklist

- [ ] Keys more than 90° apart along a spin.
- [ ] Wrapped Euler values in the source data.
- [ ] Spin about the torso centre while a foot is "planted" (the foot orbits).
- [ ] Constant angular speed throughout (turntable).
- [ ] The head locked to the torso (orientation lost).
- [ ] The final orientation differs from gameplay facing, with no HRP handoff (the character snaps when the clip ends).

## Sources and what was read

- Vault: [Rotation continuity through turns and spins](../../Development%20Studies/Animation%20and%20rigging/Rotation%20continuity%20through%20turns%20and%20spins.md), [Coil and spin axis](../../../01%20Cutscenes/Studio%20Mastery/Cinematics%20and%20R6%20Combat/04%20R6%20coil%20unwind%20and%20a%20legible%20spin%20axis.md), [Haymaker reference](../../../01%20Cutscenes/Studio%20Mastery/Visual%20Evidence%20and%20Character%20Studies/01%20Haymaker%20reference%20-%20preserve%20the%20airborne%20action.md).
- Shortest-path rotation interpolation is general 3D animation knowledge. No external page was opened for it in this pass.

## Evidence limits and next exercise

The Roblox animation runtime's exact interpolation (quaternion slerp versus Euler) was not confirmed from documentation here. The ≤90° rule is safe under either. **Exercise:** author a 360° root spin with keys at 0/180/360 and with keys every 72°. Export both and play them back, and log per-frame yaw to detect any direction reversal.

Related: [Index](INDEX.md) · [Spinning kick ledger](L3%20Pose%20ledger%20-%20spinning%20kick.md) · [Heavy haymaker ledger](L2%20Pose%20ledger%20-%20heavy%20haymaker.md) · [Head and gaze](17%20Head%20and%20gaze%20during%20strikes.md) · [Numerical checks](34%20Numerical%20motion%20checks%20for%20keyframe%20data.md)
