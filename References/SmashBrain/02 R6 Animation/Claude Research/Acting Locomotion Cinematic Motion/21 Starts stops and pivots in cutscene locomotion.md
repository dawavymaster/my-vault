---
title: "Starts, stops and pivots in cutscene locomotion"
tags: [research, animation, locomotion, transitions, r6, claude-campaign, track-b]
date: 2026-10-25
---

# Starts, stops and pivots in cutscene locomotion

**Purpose:** cycles are easy. The frames where motion *begins, ends or changes direction* carry the weight and the personality, and they are where Claude's footwork breaks. This note gives R6 recipes for starts, stops and 90°/180° pivots in authored cutscene movement.

## Mechanism (own words)

- Commercial locomotion sets (for example the Fab "Dynamic Locomotion" listing) ship separate **start** and **stop** animations per speed. The **stop depends on which foot is leading** when the character halts. Turning is handled with **lean** variants.
- Mocap Online's locomotion guide stresses complete speed states and clean loop points.
- Physics: starting requires the CoG to move *ahead* of the support (a forward lean, a "controlled fall"). Stopping requires the support to move *ahead* of the CoG (a braking plant), with the upper body overshooting forward and settling (follow-through; see [overlap](11%20Overlap%20and%20successive%20breaking%20with%20rigid%20limbs.md)).

## R6 recipes (30 fps)

**Start from idle to run (≈0.4–0.5 s):**

| Frame | Event |
|---|---|
| 0–3 | Anticipation: root dips 0.05–0.1 studs, torso pitches *back* 2–3° (or the head turns first if motivated) |
| 3–6 | Torso pitches forward 15–20° (lean ahead of the feet); the push leg pitches back |
| 6–10 | First step: short, α ≈ 60% of cruise; arms start pumping at reduced range |
| 10–15 | Second step: α ≈ 85%; the root reaches cruise speed |
| 15 → | Cycle at cruise, matching the [planting arithmetic](20%20Foot%20planting%20and%20slide%20arithmetic.md) |

**Stop from run (≈0.5–0.7 s), right foot leading:**

| Frame | Event |
|---|---|
| 0 | Last flight phase. Prepare: torso lean reduces from 15° to 5° |
| 2–3 | Braking plant: right foot lands **ahead** of the root by 0.6–0.9 studs (hip pitched forward 25–30°); the root lowers 0.15–0.3 |
| 3–8 | Root decelerates over the planted foot (ease out). The left foot swings through and plants beside or slightly ahead |
| 6–12 | Torso overshoots forward 6–12° past vertical; arms swing forward 20–35° (follow-through) |
| 12–20 | Settle: the torso returns upright, the arms drop, the head nods 3–5° *after* the torso (last in the chain) |

Left-foot-leading is the mirror. Choose the version that matches the cycle phase at the stop moment; do not snap to the "preferred" foot.

**90° turn while walking (step-turn):**
- The turn happens over **two steps**. On the step *before* the turn, the head yaws 30–45° toward the new direction (look first).
- The next foot plants already yawed 45° toward the new direction, and the torso follows to 45°.
- The following foot plants at 90°, and the torso reaches 90° with a 5–8° bank into the turn (roll toward the inside).
- Rule: **only lifted feet change yaw.** A planted foot may pivot only in a deliberate pivot (below).

**180° pivot (plant and reverse, e.g. turning to face a threat behind):**
1. Head snaps 60–75° toward the threat (3–5 frames).
2. The outside foot plants and the torso yaws 90° (4–6 frames). The planted foot **pivots on purpose**: its world position stays put while its yaw rotates. That is the R6 version of pivoting on the ball of the foot.
3. The other foot swings around and plants at the new facing (4–6 frames).
4. The torso completes 180°. The guard comes up during step 3, not after.
Total: 12–18 frames for a fighter, 20–30 for a heavy character.

## Failure checklist

- [ ] Starts lean the CoG ahead of the feet before the first step.
- [ ] First steps are shorter than cruise steps.
- [ ] The stop uses the correct leading foot for the cycle phase.
- [ ] The braking plant lands ahead of the root.
- [ ] The upper body overshoots and settles, rather than dead-stopping with the feet.
- [ ] Turns: the head leads, only lifted feet re-yaw, pivots are deliberate.
- [ ] No planted-foot drift beyond the limit at any transition frame.

## Sources and what was read

- Fab, "Dynamic Locomotion" listing (start/stop per speed; stop depends on lead foot; lean variants): https://www.fab.com/listings/b532e0fe-b769-45ae-b587-82315ba4b2c8. Search summary.
- Mocap Online, locomotion animations for games guide: https://mocaponline.com/blogs/mocap-news/locomotion-animations-game-dev. Search summary.
- Animation Mentor turnaround tutorial (weight shifts, twists and foot placement in a 180° turn): https://www.animationmentor.com/?p=46272. Search summary.
- Animator Island centre-of-gravity physics: https://www.animatorisland.com/principles-of-animation-physics-part-4/. Fetched.

## Evidence limits

Frame recipes are original proposals derived from physics and standard practice. They were not measured from footage in this session. Use the vault's real-motion footage of decelerations and pivots to calibrate before authoring.

## Next exercise

Author a cutscene beat: run in, stop, then a 180° pivot to face a sound. Export it, plot foot world positions, and review at normal speed. Compare the stop against a real deceleration clip in the vault's Real Motion folder.

Related: [Track B index](INDEX.md) · [Turning rigid legs](22%20Turning%20rigid%20legs%20and%20torso%20split%20limits.md) · [Foot planting arithmetic](20%20Foot%20planting%20and%20slide%20arithmetic.md) · [Rotation continuity through turns and spins](../../Development%20Studies/Animation%20and%20rigging/Rotation%20continuity%20through%20turns%20and%20spins.md) · [Real Motion](../../Motion%20Atlas/Real%20Motion/INDEX.md)
