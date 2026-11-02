---
title: "Hit reactions, deaths and ragdoll handoff"
tags: [research, animation, roblox, reactions, ragdoll, combat, track-h, claude-campaign]
date: 2026-10-25
---

# Hit reactions, deaths and ragdoll handoff

**Purpose:** collect community critique of victim animations and the official API for handing an animated body to physics without a velocity pop.

## What critics said (own words, leads)

| Thread | Critique |
|---|---|
| 1087970 (death animation) | He lies down like "let me just lie down real quick", awkward; one reviewer prefers ragdolls; another suggests IK so legs stay put; use reference of real falls |
| 436052 (cartoon death) | For comedy, let the legs fall about 2 s after the torso |
| 2541312 (sword kill) | Not impactful, "slicing through butter"; legs don't behave like that in a fall; the fall is slower than it should be; one reviewer praised keeping a leg in place during the fall, which "many animators don't do" |
| 260359 (smash attack) | Expected the smashed body to keep reacting (arms and legs lifting in slow motion) |
| B33 (wave 1) | Hit reaction too quick to read; hold the torso a moment before falling |

Pattern: viewers want **cause and effect** (force arrives, body yields from the point of impact), **momentum** (no polite lying down), and **settling** (limbs continue a little after the torso lands).

## Official handoff API

`Animator:ApplyJointVelocities(motors)` computes the relative velocity each listed joint has because of the currently playing tracks and applies it to each Motor6D's `Part1`. Conditions: it does nothing for a joint whose two parts are still in the same assembly, so disable or remove the rigid joints first; then call it. Joints may be outside the DataModel. Result: a body that was mid-swing keeps that swing when it becomes a ragdoll, instead of starting from rest.

The RootMotion module's `MaintainVelocity` (3843087) solves the same problem for the root.

## Application to Smash Universe

- Owner rule: knockdown and control denial are G-only, with approved short M1/parry stuns and X/C/V grab limits. Ragdolls therefore belong to G knockdowns and death, not M1.
- For a G knockdown: play the authored reaction's first 6-10 frames (the "drive"), then disable joints and call ApplyJointVelocities so the ragdoll inherits the swing; or stay fully authored ([L8](../R6%20Combat%20Animation/L8%20Pose%20ledger%20-%20hit%20reaction%20and%20knockdown.md)).
- 2026 community ragdoll libraries (RagdollService 4255978, active ragdolls for R6) are leads; adoption needs the tool-verification route.

## Failure checklist

- [ ] Victim reaction starts later than the hit (no first-frame flinch).
- [ ] Body falls at constant speed (no gravity acceleration).
- [ ] Ragdoll starts from rest after a fast animated swing (no ApplyJointVelocities).
- [ ] Ragdoll used on an M1 victim (violates G-only knockdown).
- [ ] Limbs freeze the instant the torso lands.

## Sources and what was read

- DevForum critiques (leads): 1087970, 436052, 2541312, 260359 (https://devforum.roblox.com/t/ID). All replies read.
- Roblox reference, Animator:ApplyJointVelocities: https://create.roblox.com/docs/reference/engine/classes/Animator. Read.
- DevForum resources (leads): https://devforum.roblox.com/t/3843087 (read), RagdollService https://devforum.roblox.com/t/4255978 (listing only).

## Evidence limits

ApplyJointVelocities behaviour is from docs only; no ragdoll was tested.

## Next exercise

In a disposable place, cut a swinging R6 to ragdoll at mid-swing with and without ApplyJointVelocities; capture both at 60 fps.

Related: [Track H index](INDEX.md) · [A19 hit reaction tiers](../R6%20Combat%20Animation/19%20Hit%20reaction%20tiers%20and%20the%20first-frame%20flinch.md) · [A20 knockback and knockdown](../R6%20Combat%20Animation/20%20Knockback%20knockdown%20and%20get-up.md) · [Hit reaction overlay recipe](R8%20Recipe%20-%20hit%20reaction%20overlay%20on%20a%20moving%20victim.md)
