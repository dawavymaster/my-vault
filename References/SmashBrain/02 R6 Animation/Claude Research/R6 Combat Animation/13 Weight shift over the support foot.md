---
title: Weight shift and balance over the support foot
tags: [research, animation, r6, weight, balance, footwork]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Weight shift and balance over the support foot

**Purpose:** make R6 strikes look heavy and balanced by moving the body's mass over the correct foot at the correct time, which a rigid body can show only through root position and lean.

## Mechanism

A body is in balance when its centre of mass sits over its base of support. Strikes deliberately move the mass:

- **toward the rear foot** to load;
- **through the middle** while unwinding;
- **onto the front foot** at contact (punches) or **onto the standing foot** (kicks).

Then it re-centres. Cooper's fundamentals list "Collision & Center of Mass/Balance" under Readability: players judge weight from where the mass sits relative to the feet. The Roblox community critique of a too-calm R6 firefight shows the same problem from the other side: without visible tension and mass shifts, R6 reads as "too calm".

## R6 translation

An R6 character's visual mass is mostly the 2×2×1 torso plus the head. Its centre of mass is roughly the torso centre (the RootJoint pivot). Weight shift is therefore expressed through:

1. **Root lateral and fore/aft translation** (via RootJoint offset, or HRP movement where gameplay owns it). The torso centre should sit above the loaded foot's bottom face.
2. **Torso lean** toward the loaded side: roll 3–8° for lateral shifts, pitch 5–15° for fore/aft.
3. **Leg angles that agree.** The loaded leg is closer to vertical. The unloaded leg slants and can lift or slide.
4. **Root height.** Loading drops the root 0.05–0.25 studs (compression). Driving pushes it back up.

**Distances with stance width 1.0 stud** (feet at lat ±0.5 under each hip):

| Moment | Root lat (+ toward the right foot) | Root fwd | Root height | Torso roll / pitch |
|---|---|---|---|---|
| Neutral guard | 0 | 0 | −0.1 | 0 / +5 |
| Load for a right cross (rear right foot) | +0.15 to +0.25 | −0.15 | −0.2 | +4 / −3 |
| Contact (weight to the front left) | −0.15 | +0.3 | −0.15 | −3 / +10 |
| Recover | 0 | +0.1 | −0.1 | 0 / +5 |
| Right kick: standing on the left foot | −0.45 (centre over the left foot) | −0.1 | 0 | −6 / −15 (lean back) |

For a kick, the root must already be over the standing foot **before** the kicking foot leaves the ground: at least 2–4 frames earlier. Otherwise the character tips toward a foot that is not there. This is the commonest cause of R6 kicks looking like "leg raises".

**Torso lean pivot warning:** leaning the torso through RootJoint pivots at the torso centre, so the hips swing the opposite way ([joint map](01%20R6%20joint%20map%20and%20rotation%20axes.md)). Pair any lean of φ with a root translation of about sin φ and hip counter-pitch, or the feet move.

## Failure checklist

- [ ] The kicking foot lifts while the root is still centred between the feet.
- [ ] The contact pose has the mass behind the rear foot (the punch looks weak and off balance).
- [ ] Root height constant throughout a heavy move (no compression).
- [ ] Lean and root shift in contradictory directions.
- [ ] Weight shift achieved by moving the HRP when gameplay owns it (see [root motion](15%20Root%20motion%20versus%20in-place%20on%20Roblox.md)).

## Sources and what was read

- [gameanim.com, five fundamentals](https://www.gameanim.com/?p=52801): read the sub-concept "Collision & Center of Mass/Balance".
- [DevForum R6 animation feedback](https://devforum.roblox.com/t/feedback-on-animation/1778632): a community critique that an R6 rig "looks too calm"; a lead only.
- The owner kick standard (vault) for weight onto the support leg.

## Evidence limits and next exercise

The distances are proposals derived from the R6 geometry. **Exercise:** for one existing kick, export per-frame root position and both foot positions. Plot the root's lateral offset versus the standing foot's lateral position. Confirm the root is within 0.1 studs of the standing foot at least 2 frames before the kicking foot lifts.

Related: [Index](INDEX.md) · [Hip-shoulder separation](12%20Faking%20hip-shoulder%20separation.md) · [Rigid-leg geometry](14%20Rigid-leg%20reach%20geometry.md) · [Spinning kick ledger](L3%20Pose%20ledger%20-%20spinning%20kick.md) · [A contact ledger for changing support](../../Development%20Studies/Animation%20and%20rigging/A%20contact%20ledger%20for%20changing%20support.md)
