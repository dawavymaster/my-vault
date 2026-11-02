---
title: "EP46 Mass-aware impulses and authority without accidental spin"
date: 2026-10-25
tags: [smashbrain, engineering, performance, session006]
review_state: primary-source-synthesis-with-bounded-offline-models
---

# EP46 Mass-aware impulses and authority without accidental spin

## Narrow primary anchors

BasePart.ApplyImpulse applies at assembly center of mass; ApplyImpulseAtPosition uses a world position and can introduce rotation when off center. AssemblyMass includes assembly contributions under documented massless rules and is infinite for an assembly containing an anchored part. Ownership affects where impulses can take effect. Roblox also warns that client-owned physics cannot be trusted as authoritative verification. [BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart), [Network ownership](https://create.roblox.com/docs/physics/network-ownership).

## Original SMASH decision

Suppose an approved knockback should add the same linear velocity change to two otherwise different physical assemblies. Applying the same impulse to both does not express that goal: impulse divided by mass determines the ideal linear velocity change. Conversely, if the intention is a fixed physical impulse, equal velocity is not the correct acceptance criterion. Write the desired contract first. Do not switch between those goals because one clip looks more dramatic.

For the velocity-change goal, the ideal proposal is impulse equals current finite assembly mass multiplied by desired delta velocity. Validate mass and target state before computing it. An anchored assembly does not fit the finite dynamic-body model. A stale mass cached before a rig or constraint change may no longer represent the same assembly. This study does not authorize changing the current game's knockdown, carry, movement or gravity policies.

Separate contact position from the desired physical response. A visually appealing spark can occur at a shoulder while the approved physical push is intentionally applied through center of mass. If the design wants a spin, an off-center impulse is one possible input, but its angular response depends on the body's inertia and constraints. Do not claim a fixed angular speed from lever arm alone.

## Executed vector witness

The offline artifact computes ideal delta velocity and delta angular momentum. With mass two and impulse (0,10,0), delta velocity is (0,5,0). Doubling mass halves that change. Applying the same impulse one unit along the positive x axis from center gives angular momentum change (0,0,10), while the linear change stays the same. A centered application has zero angular momentum change in this model.

Tests also translate the entire setup by one hundred units and preserve the torque result. This catches the mistake of crossing the impulse with the absolute world contact position instead of the offset from center. The artifact intentionally does not compute angular velocity because it has no inertia tensor. It rejects nonfinite, nonpositive and outside-domain masses rather than returning misleading infinite results. These calculations were actually executed, but no engine assembly, Humanoid or collision solver was involved.

## Ownership and the jitter trap

A correct impulse vector can still appear wrong if two owners or controllers repeatedly correct the result. Inspect who owns the assembly, which code writes its velocity, and whether an animation/root controller separately moves the body. A server-authoritative hit decision does not automatically imply that forcing every physical object to server ownership is the best presentation choice. The source explicitly identifies responsiveness tradeoffs. Measure the actual operation under the existing architecture before proposing a change.

Do not accept a client Touched event or a client-owned body's reported trajectory as sufficient proof of a hit. Keep eligibility and hit identity under the authoritative combat contract. Cosmetic motion may follow approved server decisions with a different presentation strategy, but it must not alter cooldown, damage or target selection. This boundary is particularly important when a powerful cinematic move temporarily controls the camera and makes physical disagreement hard for the attacker to notice.

## Falsifiable engine pilot

On an authorized isolated duplicate, capture assembly identity, mass, center of mass, initial velocity, impulse vector, application position, ownership state and subsequent motion. Test centered and offset input, two masses, an anchored case, an interrupted ability and an existing velocity writer. Compare attacker, victim and bystander views. The relevant acceptance is the declared response and absence of conflicting corrections, not a single attractive camera angle.

Report timing separately from physical correctness. Fewer physics objects or different ownership can reduce some work while changing fairness or jitter. A candidate must retain the same approved control window and contact opportunity. Avoid global gravity edits or locomotion rewrites as a shortcut to tuning one impulse. Those changes reach far beyond the isolated ability and conflict with preserved project behavior.

## Claude task prompt

For one approved physical response, state whether its target is impulse, velocity change, displacement or cinematic presentation. Inspect current assembly and ownership before selecting an API. Derive the centered case and an offset negative control, retaining world-space units. Explain why angular momentum is not angular speed. Propose only a bounded isolated verification and identify all live behavior that must remain unchanged.

Related: [EP44 Swept contacts and the initial overlap blind spot](EP44%20Swept%20contacts%20and%20the%20initial%20overlap%20blind%20spot.md), [EP05 Directed jump arcs without global gravity changes](EP05%20Directed%20jump%20arcs%20without%20global%20gravity%20changes.md), [EP06 Frame pacing across hitstop and effects](EP06%20Frame%20pacing%20across%20hitstop%20and%20effects.md), [Delivery and contact witness guide](Tools/Delivery%20and%20contact%20witness%20guide.md), [INDEX](INDEX.md)
