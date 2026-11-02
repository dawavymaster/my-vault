---
title: Turns and deceleration as body decisions
date: 2026-10-24
tags: [animation-studio-methods, r6, footwork, turns, locomotion]
status: original-proposed-exercise
implementation: false
---

# Turns and deceleration as body decisions

Related: [Study index](INDEX.md) · [Compatibility](03%20Entry%20and%20exit%20pose%20compatibility.md) · [Weight](07%20Character%20weight%20without%20slowing%20everything.md)

Evidence basis: [Naughty Dog's GDC 2021 motion-matching presentation](https://www.naughtydog.com/blog/naughty_dog_at_gdc_2021), with focused extracted-slide scope recorded in [SOURCES](SOURCES.md). The following is an original diagnostic exercise, not permission to copy its locomotion architecture or replace SMASH's movement.

## Question this exercise answers

Does the body visibly explain a change of direction or speed? Weird footwork often comes from combining a turn, stop and attack preparation without deciding which action carries the support transfer. A character may face one direction while drifting another, with feet cycling as if still traveling straight. The effect can appear twitchy even when individual joint curves are smooth.

Create an isolated review scene with floor markings and an ordinary gameplay camera. Use the currently approved movement pack as the baseline. Do not overwrite the baseline during an experiment. Flying characters are outside this grounded drill. Compare authored motion and runtime movement separately, because visual lean and actual acceleration are not interchangeable.

## Four controlled routes

Review a straight approach to stop, a shallow direction change, a quarter turn and a reversal. Use the same start speed when comparing candidates. Then vary speed deliberately as a separate condition. For each route, record where the player intends to travel, where the root actually travels and where the torso faces. Differences can be intentional, but they need an explanation.

Mark support intervals. A turning foot may pivot at a fixed sole contact while the leg center moves around it. A stepping foot should release before traveling to the next support position. In R6, the leg is rigid; convincing transfer must come from the whole limb, hip relationship, torso balance and root path rather than an invented knee bend.

Do not impose perfectly realistic inertia on a responsive game. The exercise asks whether the presentation coherently explains the approved movement, not whether the game simulates a human body exactly. If the mechanic changes speed quickly, the pose can communicate decisive braking without secretly slowing the player.

## Worked example: turn into a kick

Suppose a character approaches from the side, faces the target and kicks. The first take rotates the whole body instantaneously while both feet remain visually planted. The second take adds a visible support change but delays the action too much. These fail for different reasons: one breaks contact logic; the other may break responsiveness.

A third proposal can use the existing approach state, select a compatible support pose and shorten only the unnecessary preparation. Review whether the kicking limb's path remains readable and whether the torso settles before contact. If no compatible route exists within the approved timing, document the conflict instead of concealing it with a camera cut.

Inspect the return as carefully as the turn. If the character finishes facing the opponent while movement continues sideways, the resumed gait must not suddenly suggest forward travel. The exact solution depends on the existing locomotion system; do not invent a new strafe system in an animation repair brief.

## Review prompt

“For each controlled route, identify the intended facing, actual trajectory and support transfer. Distinguish a mechanical direction change from a visual pose problem. Preserve current responsiveness and movement authority. Propose one narrow correction, then show a normal-speed comparison and support-point inspection at the transition.”

## Failure signatures and acceptance

Fail when the root rotates but the foot contacts cannot plausibly follow, when a stopping pose is selected during a continuing turn, or when a character drifts after the animation announces rest. Fail when the proposed fix changes every movement clip without a demonstrated shared cause.

A pass requires the tested route to communicate its support transfer and direction while retaining the approved movement behavior. Repeat the relevant speed and input conditions after revision. Record untested routes rather than claiming universal locomotion quality. No routes, clips or runtime systems were tested in this written exercise.

## Useful connections

- [Current owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)
- [Transition ownership](01%20Transition%20ownership%20before%20curve%20polishing.md)
- [Reference production gates](../../../14%20Studio%20Production/Studio%20Practice/Player%20Experience%20and%20Production/11%20Reference%20fidelity%20and%20production%20reviews.md)
