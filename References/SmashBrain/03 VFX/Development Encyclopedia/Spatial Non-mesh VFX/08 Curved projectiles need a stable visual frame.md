---
title: "Curved projectiles need a stable visual frame"
date: 2026-10-17
tags: [vfx, non-mesh, projectile, frames, research]
status: researched-proposal
implementation: false
---

# Curved projectiles need a stable visual frame

## Source and scope

In the [FastCast creator thread](https://devforum.roblox.com/t/making-a-combat-game-with-ranged-weapons-fastcast-may-be-the-module-for-you/133474/1), Xan describes using raycast-based projectile simulation to avoid problems encountered with physical bullets. Later creator updates discuss changing velocity, acceleration, and position through library-specific objects. These are the author's design claims and versioned APIs, not a requirement to install the library or proof of performance in SMASH Universe.

This note proposes the visual coordinate system for an already approved projectile path. It does not implement hit detection, homing behavior, or damage. A curved energy shot needs a stable head orientation and wake even when it turns sharply, slows, or passes vertically. The earlier recipe covered spacing along the path; this extension focuses on orientation continuity and the difference between direction, roll, and visible history.

## A direction vector is not a complete frame

The path tangent establishes forward direction but leaves roll around that direction unspecified. If a ring or asymmetric flame is attached to the projectile, that missing roll becomes visible. Rebuilding orientation from a fixed world-up vector can become unstable when forward approaches that same vector. The result may be a sudden half-turn, a spinning collar, or a wake whose side accents swap places.

Define a visual frame containing forward, side, and up directions, and decide how it evolves. One proposed approach transports the prior frame along the changing tangent with the smallest necessary rotation, then re-orthogonalizes it. This is a mathematical design option, not supplied tested Luau code. An explicit fallback is necessary when the tangent reverses almost exactly or becomes too small to normalize safely.

For near-zero speed, preserve the last reliable frame or use an authored hold orientation. Do not derive direction from numerical noise. When motion resumes, blend toward the new valid tangent under a bounded policy. A projectile that pauses as a deliberate dramatic beat should not jitter simply because its direction calculation is divided by a tiny displacement.

## Distinguish roll from curvature

If the projectile should spin, add an authored roll channel on top of the transported frame. Do not let the frame's numerical fallback become the spin animation. That separation allows the artist to change the spin's speed or phase without changing the path. It also makes debugging simpler: disable roll and confirm that the remaining frame follows curvature smoothly.

For a stylized magic projectile, side accents can orbit the head while the wake follows the actual path. The orbit belongs to the head frame; historical wake points belong to the places where the projectile previously traveled. Rotating the entire historical wake with the current head can make the trail sweep through unrelated space. Keep those data responsibilities distinct.

Pressure collars should use the appropriate local plane, with timing tied to distance traveled or a deliberate beat. If each collar is independently aimed at the camera, it may lose the impression of being perpendicular to motion. That might be acceptable for a flash accent but should be identified as a presentation choice. The camera-orbit test establishes whether the projectile still communicates direction from the threatened player's view.

## Sharp turns and path revisions

An approved path may change after a target moves or an authoritative correction arrives. Treat that as a revision with a documented cosmetic reconciliation policy. A small correction can be blended if it does not misrepresent contact. A large discontinuity may require terminating the old wake and beginning a new segment. Do not stretch a bright beam through the correction distance merely to maintain visual continuity.

Separate current head pose from predicted future decoration. If the system draws a faint future guide, label it as such in the design and ensure it cannot be mistaken for an active hit path. Most combat projectiles do not need this layer. Adding it solely because the authoring graph can produce it increases ambiguity and screen occupation.

The frame data should include a generation or revision identifier. Old scheduled pulses must not emit along a path that has been replaced. A delayed contact callback must not attach a flash to a pooled projectile now serving another player. These lifecycle issues can look like orientation errors unless the diagnostic log preserves event identity.

## A focused test path collection

Use a straight line, a broad arc, a vertical loop, a helix, a tight turn, a pause, and a near-reversal. Give the projectile an asymmetric diagnostic cross-section with distinguishable left and right accents. A perfectly circular texture can hide roll flips, so it is a poor diagnostic asset. Compare the neutral diagnostic result before restoring the final texture.

Review at several update cadences in an isolated scene. The goal is to expose gaps and orientation instability, not to claim that lowering the preview frame rate precisely simulates a particular mobile device. Then run actual device tests when permitted. Record the maximum visible angular jump and whether it occurred at a mathematically degenerate part of the path or during an event revision.

The reduced tier may remove orbiting accents and pressure collars while preserving the head direction and a restrained wake. It should reuse the same stable frame solution. Changing to an unrelated orientation rule at lower quality can make the projectile look like a different move.

## Claude prompt and rejection rule

Specify a non-mesh magic projectile visual driven by an approved path. Define tangent estimation, near-zero handling, frame transport, intentional roll, historical wake storage, and correction handoff. Explain the distinction between library-specific projectile simulation and the visual frame. Include the seven diagnostic paths and an asymmetric test texture. Do not change gameplay hit authority, approved movement, or G-only control denial. Reject a design that normalizes zero vectors, rotates old residue with the current head, or interprets a library announcement as proof that this game's projectile is tested and optimized.

## Related work

- [Rotating supports require release-frame decisions](04%20Rotating%20supports%20require%20release-frame%20decisions.md)
- [Late arrival reconstructs meaning before particles](05%20Late%20arrival%20reconstructs%20meaning%20before%20particles.md)
- [Curved ribbons expose sampling and twist errors](11%20Curved%20ribbons%20expose%20sampling%20and%20twist%20errors.md)
- [Projectile wake recipe](../../Non-mesh%20Production/Expansion%2002/Design%20Recipes/03%20Projectile%20wakes%20and%20air-pressure%20intervals.md)
- [Beam attachment axes](../../Non-mesh%20Production/Engine%20and%20Lifecycle/02%20Beam%20paths%20need%20attachment%20axes%20and%20texture%20units.md)
- [Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)
- [Spatial VFX section index](INDEX.md)

<!-- current-owner-precedence -->
Current owner precedence (2026-10-17): all visual effects use spatial non-mesh carriers except Green Lantern constructs. Solid physical props, weapons, costume pieces and sets remain meshes. The owner R6 standard intentionally permits upper-leg overlap into the torso for a tucked crouch and requires whole-body kicks; rigid legs still have no anatomical knee. Its numbers are project requirements, not universal biomechanics. Always record authoring FPS when converting frame counts. Research does not authorize changes to movement authority or live controls. [Owner standard](../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)
<!-- /current-owner-precedence -->
