---
title: Particle motion ownership must survive a turn and a cut
tags: [vfx, motion, cutscene, ownership, particles]
date: 2026-10-25
---
# Particle motion ownership must survive a turn and a cut

## Verified distinctions

ParticleEmitter's documentation distinguishes particles moving with the source through LockedToPart from inheriting source velocity when emitted. LightEmission controls blending and does not illuminate the environment. ZOffset changes render depth without changing apparent size. [Primary API source](https://github.com/Roblox/creator-docs/blob/847353f21e313cde42352ea873a809ce49340c0e/content/en-us/reference/engine/classes/ParticleEmitter.yaml). These are distinct controls; the following scene review is an original proposal, not an executed engine test.

## Name the owner of each visible layer

A hand charge belongs to the performer until release. A projectile trail belongs to a traveling event. Dust from a struck surface belongs to the impact region. An illustrative flash may belong to a particular camera shot. If all layers follow the character for their entire lives, an impact can appear to slide across the floor when the actor turns away. If everything remains behind, a held charge can detach before release.

Write the ownership transition explicitly: source-relative before release, world-relative afterward, or some other declared relationship. The phrase attach the VFX is insufficient. It does not specify whether only the emitter follows, whether previously emitted particles follow, or whether a new instance is spawned at a captured world pose. Different implementations can produce similar first frames and diverge on the next turn.

## A proposed turn-and-cut test

Create one short isolated performance in which the actor charges, releases, turns and exits. Mark the release frame and the subsequent camera cut. Inspect the charge center, leading direction, trailing material and impact origin independently. Then remove the camera cut and view the same movement continuously from a diagnostic angle. A hidden discontinuity at the edit can become visible when the game camera later follows the player.

The test should include a stationary release and a moving release. An inherited initial velocity can be desirable for shedding particles, yet it does not mean those particles continue to track every later acceleration. Choose the intended result before adjusting controls. For a teleport or abrupt respawn, ordinary motion assumptions may be invalid; terminate or reset the appropriate cosmetic event according to the existing runtime contract.

## Separate appearance from world consequence

An additive particle can look bright without lighting a nearby wall. If the shot requires local illumination, make that a separate, bounded lighting decision and test the result. Do not interpret a glowing sprite as proof that the environment should brighten. The current campaign has not benchmarked additional lights or changed the game's lighting.

Likewise, moving a particle forward in render depth can make an overlap disappear while falsifying occlusion. A flash intended to be seen over the actor in one shot can accidentally show through an obstruction from another. Treat render-depth adjustments as part of the camera contract, not a universal remedy for bad placement. Inspect the target, foreground cover and return camera when such a change is proposed.

## Review the failure without blaming animation first

An effect that stays in the wrong space can make a clean animation look twitchy. The eye may follow a drifting bright center and attribute its discontinuity to the body. Compare the motion with effects disabled, then restore one family at a time. If the body's silhouette remains stable while the bright anchor jumps, investigate the effect transform and ownership before editing every key.

This does not excuse weak posing or footwork. The purpose is to isolate causes. A good review records both the movement defect and the effect defect when both exist, with separate corrections and captures. Preserve current R6 proportions, approved locomotion and ability behavior during that investigation.

## Acceptance prompt

For each layer, state its owner before release, after release, after a camera cut and after cancellation. Show the actor turning away and the target moving. Explain which visible motion is intentional and which remains untested. Reject a beautiful first frame if the effect detaches, drags an impact across the world or loses its spatial meaning during the required transition.

Related: [Spatial contract](26%20A%20nonmesh%20effect%20still%20needs%20a%20spatial%20contract.md), [Forge clocks](29%20Trace%20Forge%20particle%20clocks%20before%20changing%20the%20animation.md), [Directed energy study](24%20Direct%20a%20twelve-second%20R6%20energy%20study%20from%20evidence.md).
