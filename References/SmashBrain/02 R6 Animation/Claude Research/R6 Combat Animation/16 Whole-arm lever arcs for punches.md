---
title: Whole-arm lever arcs for punches
tags: [research, animation, r6, punches, arcs, geometry]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Whole-arm lever arcs for punches

**Purpose:** distinguish a straight jab, a cross, a hook, an uppercut and a hammer-fist on a rigid R6 arm, using exact shoulder angles and torso contribution, so different punches do not all read as the same shoulder swing.

## Mechanism

With no elbow, an R6 arm is a 1.5-stud lever below its shoulder pivot ([joint map](01%20R6%20joint%20map%20and%20rotation%20axes.md)). The fist (arm bottom face) can only travel on a **sphere of radius 1.5** around the shoulder pivot. Punch *type* therefore comes from:

1. **Which great circle** the fist travels on (the plane of the arc).
2. **How much the torso carries the shoulder pivot** (yaw moves the pivot by up to ±1 stud).
3. **Where the arc ends** relative to the target.

A Roblox DevForum reply makes a useful perception point: viewers read the forearm and hand more than the upper arm. On R6 the lower half of the arm block, and its end face, is the "forearm and fist". Plan the **end-face path** first.

Real punches straighten the elbow along a near-straight line. A rigid arm swinging in an arc reads as a "windmill" unless the torso yaw and root travel flatten the path. The vault's compact punch study names this failure.

## Arc recipes (right arm; mirror for the left, see the joint map for sign flips)

| Punch | Arm pitch path | Arm out (abduct) | Torso yaw (RootJoint) | Root | Path of the fist |
|---|---|---|---|---|---|
| **Jab** (lead hand, fast) | 55 (guard) → 90 at contact | 10 → 0 (inward to the centre line) | +5 → −10 (turn into the lead hand) | fwd +0.15 | Short arc of about 35°; the flattest. Fist moves about 0.9 studs mostly forward |
| **Cross** (rear hand, power) | 45 → 92 | 15 → −5 (crosses the centre line slightly) | +20 (loaded away) → −25 | fwd +0.3, height −0.1 | Torso yaw sweeps the pivot about 0.7 studs forward while the arm rises. The combined path is close to straight: the torso and arm cancel each other's curvature |
| **Hook** | 80–90, held | 60 → 90 (arm horizontal, out to the side) | +35 → −45 | small | Horizontal arc driven mainly by torso yaw. The fist moves on a circle of radius ≈ √(1² + 1.5²) ≈ 1.8 around the torso axis |
| **Uppercut** | −10 → 150 | 5 | +10 → −10 | height −0.25 → +0.1 (rise) | Vertical arc in front of the body. The root rising supplies the "lift" |
| **Hammer-fist / overhead** | 170 → 60 | 10 | 0 | height +0.05 → −0.2 | Vertical downward arc. The torso pitches forward 10–20° at contact |
| **Haymaker** | −40 → 95 | 50 → 20 | +60 → −70 | fwd +0.4 | A wide horizontal-diagonal arc; see the [ledger](L2%20Pose%20ledger%20-%20heavy%20haymaker.md) |

**Reach budget (standing):** shoulder pivot to fist is 1.5 studs. Torso yaw of 25° moves the right shoulder pivot forward by 1 × sin 25° ≈ 0.42. A root step adds 0.15–0.5. Total straight-punch reach from the torso centre plane ≈ 1.9–2.4 studs. If the target is further, the move needs a step or lunge ([root motion](15%20Root%20motion%20versus%20in-place%20on%20Roblox.md)). Do not over-rotate the arm to "reach".

**Shoulder stub:** at pitch ≥80° the 0.5-stud arm top swings behind the shoulder line. Turning the torso into the punch (cross/jab torso yaw above) hides it from the front camera.

## Failure checklist

- [ ] Every punch uses only shoulder pitch (identical silhouette, the windmill).
- [ ] Contact pose with the fist past the target surface by more than about 0.2 studs (the fist sinks through), or short of it by more than about 0.3 from the gameplay camera (air punch).
- [ ] Hook without torso yaw (a flapping arm).
- [ ] Uppercut without a root rise (no lift).
- [ ] Head following the fist instead of the target (see [head and gaze](17%20Head%20and%20gaze%20during%20strikes.md)).

## Sources and what was read

- [DevForum, how to get better at animating](https://devforum.roblox.com/t/how-to-get-better-at-animating/1270068): a community lead that viewers read the forearm and hand.
- Vault: [Compact punch study](../../../01%20Cutscenes/Studio%20Mastery/Visual%20Evidence%20and%20Character%20Studies/03%20Compact%20punch%20-%20whole-body%20motion%20without%20windmill%20arms.md), [Comparing world arcs with camera-space arcs](../../Development%20Studies/Animation%20and%20rigging/Comparing%20world%20arcs%20with%20camera-space%20arcs.md).
- Geometry from the standard R6 arm ([note 01](01%20R6%20joint%20map%20and%20rotation%20axes.md)).

## Evidence limits and next exercise

The angle recipes are original proposals, not extracted from reference footage in this pass. **Exercise:** author all six punch types on one dummy. Capture top and side views with a Trail on the fist (the [smear note](08%20Smears%20with%20non-mesh%20carriers.md)) and confirm that each draws a visibly different path. Then check them from the gameplay camera.

Related: [Index](INDEX.md) · [Successive breaking](11%20Successive%20breaking%20across%20five%20joints.md) · [Off-arm purpose](18%20Off-arm%20guard%20and%20chamber%20purpose.md) · [Jab chain ledger](L1%20Pose%20ledger%20-%20jab%20chain.md) · [Heavy haymaker ledger](L2%20Pose%20ledger%20-%20heavy%20haymaker.md)
