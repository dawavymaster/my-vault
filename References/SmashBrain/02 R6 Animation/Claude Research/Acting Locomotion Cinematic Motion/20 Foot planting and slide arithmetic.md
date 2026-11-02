---
title: "Foot planting and slide arithmetic"
tags: [research, animation, locomotion, footwork, foot-slide, r6, claude-campaign, track-b]
date: 2026-10-25
---

# Foot planting and slide arithmetic

**Purpose:** the owner requires "planted feet that never slide" in cutscenes (2026-10-16). Sliding in locomotion is almost always a **mismatch between travel speed and stride**. This note gives the formulas for R6 so cutscene travel can be computed, and explains how engines solve the same problem.

## Mechanism (own words)

- **Distance matching** (Epic's Unreal documentation) drives an animation by *distance travelled* instead of time. The play rate is adjusted to keep the feet from sliding, usually clamped to 0.75–1.25×, and **stride warping** covers the remainder.
- **Stride warping** (Epic's pose-warping documentation) changes the spacing between foot positions so the stride matches capsule speed. Stride scale = locomotion speed ÷ root-motion speed: 0.5 halves the stride and 2 doubles it.
- **Orientation warping** keeps the legs aligned with the travel direction while the upper body faces elsewhere. It twists the spine, capped at a default of 90°.
- A secondary bugnet.io blog notes that foot IK fixes only vertical grounding. Horizontal slide is a play-rate problem.

The underlying rule: **while a foot is planted, the body must move relative to the ground exactly as far as the leg sweeps under it.**

## R6 formulas

The R6 leg is 2 studs from the hip pivot to the sole (see [R6 joint geometry](13%20R6%20joint%20geometry%20for%20planting%20and%20pivots.md)). If the hips swing ±α in pitch:
- A planted foot sweeps **2·sin α forward + 2·sin α back = 4·sin α** under the body.
- **Walk:** the body advances one step (≈4·sin α) per half cycle, so the no-slide speed ≈ **8·sin α ÷ T** (T = full cycle time).
- **Run:** the planted sweep happens only during contact. Speed ≈ 4·sin α ÷ (contact time per step). Flight adds the remaining distance.

| Gait | Hip swing α | Cycle T | No-slide travel speed |
|---|---|---|---|
| Slow walk | ±20° | 1.2 s | ≈2.3 studs/s |
| Walk | ±25° | 1.0 s | ≈3.4 studs/s |
| Brisk walk | ±30° | 1.0 s | ≈4.0 studs/s |
| Power walk | ±35° | 0.9 s | ≈5.1 studs/s |
| Run (35% flight) | ±45° | 0.67 s | ≈13 studs/s |
| Sprint (40% flight) | ±55° | 0.6 s | ≈18 studs/s |

**Key insight:** Roblox's default WalkSpeed of 16 studs/s is far faster than any geometrically honest R6 *walk*. That is why gameplay feet slide. The 322x notes accept this ("Feet slide") at BZ1's authored 1.0× speed. **In cutscenes there is no such excuse.** Either set the travel to the table's speed or change α and T to match the required travel.

## Cutscene procedure

1. Decide the travel distance D and duration t for the shot, so the required speed is v = D/t.
2. Pick the gait from the table (or solve α from v·T/8 = sin α).
3. Author the cycle with planted frames. Key the HRP travel *linearly* during stance, since a constant body speed over the planted foot avoids micro-slides.
4. Measure: the planted foot world position must change by under 0.02 studs per frame (the owner's support-foot limit is 0.05).
5. If a gameplay animation must be reused in a cutscene at a different speed, use `AnimationTrack:AdjustSpeed(v_actual / v_authored)` within about 0.8–1.2×. Beyond that range, author a new cycle; do not stretch the old one.

## Starts and stops

The first and last steps break the cycle formula. Accelerating steps are shorter (α about 60–70% of the cruise value) and decelerating steps plant with the root still moving, so the planted foot must take a longer stance. See [starts, stops and pivots](21%20Starts%20stops%20and%20pivots%20in%20cutscene%20locomotion.md).

## Failure checklist

- [ ] Cutscene travel speed derived from stride and cycle, not guessed.
- [ ] HRP travel linear during stance, with no ease-in/out while a foot is planted.
- [ ] Planted-foot drift is logged per frame and under the limit.
- [ ] Any AdjustSpeed reuse is within 0.8–1.2×.
- [ ] Turning while walking: is foot yaw changed only on lifted feet? A planted foot pivots only as a deliberate event.
- [ ] Gameplay BZ1 timing untouched.

## Sources and what was read

- Epic, Pose Warping in Unreal Engine (stride, orientation, slope warping): https://dev.epicgames.com/documentation/en-us/unreal-engine/pose-warping-in-unreal-engine. Fetched.
- Epic, AnimDistanceMatchingLibrary Python API (play-rate clamp 0.75–1.25): https://dev.epicgames.com/documentation/en-us/unreal-engine/python-api/class/AnimDistanceMatchingLibrary. Search summary.
- bugnet.io, Unreal foot IK sliding blog (secondary): https://bugnet.io/blog/how-to-fix-unreal-control-rig-foot-ik-sliding-during-locomotion. Search summary.
- Roblox AnimationTrack (AdjustSpeed): https://create.roblox.com/docs/reference/engine/classes/AnimationTrack. Fetched.
- Vault: [Movement pack 322](../../Development%20Studies/Animation%20and%20rigging/Movement%20pack%20322.md) ("Feet slide" accepted at 1.0×).

## Evidence limits

The formulas are geometric approximations for the default R6 proportions and constant-speed stance. Unreal APIs are comparative only and are not callable in Roblox. The table was computed in this session and has not been tested in Studio.

## Next exercise

Author a 4-second cutscene walk-in at a brisk walk (±30°, T = 1.0 s, 4.0 studs/s over 16 studs). Export it and plot both feet's world positions per frame to prove zero slide. Save the plot as a vault witness.

Related: [Track B index](INDEX.md) · [R6 joint geometry](13%20R6%20joint%20geometry%20for%20planting%20and%20pivots.md) · [Diagnose foot sliding in the correct reference frame](../../../01%20Cutscenes/Studio%20Mastery/Cinematics%20and%20R6%20Combat/34%20Diagnose%20foot%20sliding%20in%20the%20correct%20reference%20frame.md) · [Separating body motion from travel distance](../../Development%20Studies/Animation%20and%20rigging/Separating%20body%20motion%20from%20travel%20distance.md)
