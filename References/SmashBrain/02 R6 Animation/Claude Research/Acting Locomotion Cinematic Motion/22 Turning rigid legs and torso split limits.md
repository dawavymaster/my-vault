---
title: "Turning rigid legs and torso split limits"
tags: [research, animation, locomotion, orientation, r6, claude-campaign, track-b]
date: 2026-10-25
---

# Turning rigid legs and torso split limits

**Purpose:** in cutscenes, characters often move one way while looking or attacking another (strafing around an opponent, backing away while facing them). Engines solve this with "orientation warping". R6 has no spine, so the split between leg direction and upper-body direction needs explicit limits.

## Mechanism (own words)

Epic's **orientation warping** keeps the lower body aligned with the movement direction while the upper body keeps facing the root-motion direction. A forward jog can cover about 180° of travel directions by twisting the spine. The twist is distributed across several spine bones, and an angle threshold (default 90°) prevents over-twisting.

The lesson: **split the twist between multiple joints and cap the total.** One joint taking the whole twist looks broken.

## R6 translation

R6 has two places to put a twist: the **hips** (legs relative to torso) and the **RootJoint** (torso relative to HRP). The **neck** adds a third for attention only.

**Split budget for a strafe or back-pedal (travel direction ≠ facing):**

| Facing offset from travel | Legs (hip yaw relative to torso) | Torso (RootJoint yaw relative to HRP facing) | Neck | Gait choice |
|---|---|---|---|---|
| 0–30° | Up to 30° | 0 | 0 | Forward cycle, legs angled |
| 30–60° | ~30° | Remainder up to 30° | Optional 10° | Forward cycle with a split |
| 60–120° | — | — | — | **Strafe cycle** (side-steps, no crossing feet, or a deliberate crossover) |
| 120–180° | — | — | — | **Back-pedal cycle** (shorter steps, α ≈ 60–70% of forward, torso upright or leaning slightly forward) |

Rules:
- **Hip yaw beyond about 30°** makes rigid legs visibly twist out of the torso block. Stop there and switch gait.
- In a split, the HRP faces the *target*. The legs yaw toward the travel direction.
- **Gait switching** happens on a foot plant, never mid-swing. Blend over one step (0.2–0.3 s).
- **Banking into curves:** while running a curved path of radius r, roll the torso and legs toward the inside. Suggested bank = 4–12°, with more for tighter curves and faster speeds. Without bank, a curved run looks like sliding on rails.

**Circling an opponent (a classic fight intro):** use a side-step strafe with the HRP locked to face the opponent. Each step is 0.6–1.0 studs. The feet never cross unless the character is skilled, in which case a quick crossover is a style signature. The head stays locked on target, and the torso drifts 5–10° toward the travel direction for life.

## Failure checklist

- [ ] No hip yaw over about 30° relative to the torso.
- [ ] Facing offsets over 60° use a strafe or back-pedal cycle, not a twisted forward cycle.
- [ ] Gait switches happen on plants.
- [ ] Curved runs bank into the curve.
- [ ] The head stays on the target during strafes (attention continuity).

## Sources and what was read

- Epic, Pose Warping in Unreal Engine (orientation warping, 90° default threshold, distributed spine twist): https://dev.epicgames.com/documentation/en-us/unreal-engine/pose-warping-in-unreal-engine. Fetched.
- Fab "Dynamic Locomotion" listing (lean variations for turning): https://www.fab.com/listings/b532e0fe-b769-45ae-b587-82315ba4b2c8. Search summary.

## Evidence limits

The split limits are original proposals for rigid R6 and have not been tested on a SMASH costume rig. The bank formula is heuristic. The Unreal technique is comparative and not callable in Roblox.

## Next exercise

On a scratch R6 rig, pose hip yaw at 15°, 30°, 45° and 60°, and screenshot each from the front and 3/4. Mark where the twist starts to look broken, and update the 30° limit with the measured value.

Related: [Track B index](INDEX.md) · [Starts stops and pivots](21%20Starts%20stops%20and%20pivots%20in%20cutscene%20locomotion.md) · [Channel budget](07%20The%20R6%20expressive%20channel%20budget.md) · [Spatial continuity across cuts](../../../01%20Cutscenes/Studio%20Mastery/Cinematics%20and%20R6%20Combat/16%20Spatial%20continuity%20across%20cuts%20and%20changing%20combat%20axes.md)
