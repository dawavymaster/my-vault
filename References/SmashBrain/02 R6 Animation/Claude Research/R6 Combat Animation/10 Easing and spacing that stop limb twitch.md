---
title: Easing and spacing choices that stop rigid-limb twitch
tags: [research, animation, r6, easing, spacing, twitch]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Easing and spacing choices that stop rigid-limb twitch

**Purpose:** choose Roblox easing styles and per-frame spacing for each phase of an R6 strike so motion is snappy but never erratic.

## Mechanism

Roblox animation poses carry a `PoseEasingStyle`:

| Style | Enum value |
|---|---|
| Linear | 0 |
| Constant | 1 |
| Elastic | 2 |
| Cubic | 3 |
| Bounce | 4 |
| CubicV2 | 5 |

Each also has an easing direction (In, Out, InOut). The Animation Editor page lists Linear (the default), Constant, CubicV2, Elastic and Bounce. The reference page does not explain how Cubic differs from CubicV2; test it rather than assume. Moon Animator 2 offers many more styles, including Back, Quad, Quint, Sine and Expo. One DevForum reply notes it lacks IK.

Easing is a *spacing* tool: it decides how much of the arc is covered on each frame between two keys.

- **Ease Out** (fast start, slow end) suits arrivals at extremes: the contact pose and the settle.
- **Ease In** (slow start, fast end) suits departures: leaving the anticipation.
- **Overshooting styles** (Elastic, Bounce, Back) move the limb *past* the key and back. On a rigid block, that reversal is exactly what reads as a twitch.

Community feedback on an early Moon Animator punch blamed Back easing for an erratic wind-up and recommended mixing styles rather than using one throughout.

## R6 phase-by-phase recommendation

| Segment | Style / direction | Why |
|---|---|---|
| Guard → anticipation extreme | Cubic/Sine **InOut** | Smooth load, no pop |
| Anticipation extreme → contact | **Linear** or Quad **In** (accelerating) across 2–4 frames | Peak speed arrives at contact; snap |
| Contact → contact hold | **Constant** or a duplicate key | An exact stop for 2 frames |
| Hold → follow-through overshoot | Quad/Cubic **Out** | Decelerating continuation (an authored overshoot as a separate key, not Elastic) |
| Overshoot → guard/next anticipation | Cubic **InOut**, 6–12 frames | A calm return |
| Settles on heavy landings | Elastic Out is acceptable **only** on the root height, with ≤0.05-stud amplitude | A one-time bounce; never on limbs |
| Bounce style | Avoid on body parts | Multiple reversals read as glitches |

**Write overshoot as keys, not easing.** If the follow-through should pass 8° beyond and return, place that as an explicit key 3–4 frames after contact. You then control amplitude and timing per joint, and the reversal happens once, at a frame you chose.

## Spacing table for a 90° strike over 4 frames at 60 fps

| Frame | Linear (°) | Quad In (°) | Note |
|---|---|---|---|
| 0 | 0 | 0 | Leave the anticipation |
| 1 | 22.5 | 5.6 | — |
| 2 | 45 | 22.5 | — |
| 3 | 67.5 | 50.6 | — |
| 4 | 90 | 90 | Contact. Quad In gives a 39.4° last step, which is maximum speed at contact |

At the 1.5-stud arm lever, a 39° step moves the hand about 1.0 stud in one frame, which is visible as snap. Limit any single-frame step to **45°** on limbs and **30°** on the torso in gameplay. Larger steps read as pops unless a Trail carries the arc ([smears](08%20Smears%20with%20non-mesh%20carriers.md)).

## The twitch signature to detect

A twitch is a **sign reversal of angular velocity lasting 1–3 frames** that was not authored as a follow-through or recoil. Causes:

- overshooting easing styles;
- two keys too close together with different targets;
- shortest-path flips past 180°;
- runtime blending between tracks.

[Numerical checks](34%20Numerical%20motion%20checks%20for%20keyframe%20data.md) gives a detector.

## Failure checklist

- [ ] Elastic, Bounce or Back on any limb or torso key.
- [ ] The same easing on every key (mechanical feel).
- [ ] Ease Out *into* contact (the strike decelerates before landing and looks soft).
- [ ] Overshoot produced by easing instead of an explicit key.
- [ ] Any single-frame limb step over 45° without a Trail and design reason.
- [ ] Two keys under 2 frames apart with opposite motion directions.

## Sources and what was read

- [Roblox PoseEasingStyle](https://create.roblox.com/docs/reference/engine/enums/PoseEasingStyle): read the values. The page gives no descriptions.
- [Roblox Animation Editor](https://create.roblox.com/docs/animation/editor): read the style list, the directions and Constant's snapping.
- [DevForum, first punch critique](https://devforum.roblox.com/t/starting-my-animating-journey-1/998241) and [how to get better](https://devforum.roblox.com/t/how-to-get-better-at-animating/1270068): community leads on Back/Elastic misuse, mixing styles, Constant being the snappiest, and Moon lacking IK.

## Evidence limits and next exercise

The spacing table is computed, not measured in engine. **Exercise:** export one current M1's keyframe data. List every key's easing style. Flag Elastic, Bounce or Back on body joints and any step over 45°, then propose replacements with explicit overshoot keys.

Related: [Index](INDEX.md) · [Anticipation](04%20Anticipation%20inside%20a%20responsive%20move.md) · [Successive breaking](11%20Successive%20breaking%20across%20five%20joints.md) · [Fault tree](29%20Fault%20tree%20for%20stiff%20or%20twitchy%20R6%20combat.md) · [Preserving snap when smoothing noisy motion](../../Development%20Studies/Animation%20and%20rigging/Preserving%20snap%20when%20smoothing%20noisy%20motion.md)
