---
title: 89 Eclipse Blender transfer - verify dependencies and discontinuities
date: 2026-10-26
tags: [R6, Eclipse, Blender, interchange, animation]
evidence: sampled-images-primary-text-original-exercises
implementation_tested: false
---

# 89 Eclipse Blender transfer - verify dependencies and discontinuities

## Pinned implementation evidence

The [Eclipse Blender companion repository](https://github.com/riftkuro/eclipse-blender/tree/7a55be9f5cd29d6279c1fd65e05ae5777ee18c41) identifies version 1.5.15 in its README. Selected pinned functions were read as text; the add-on was not installed or executed. In `authored.py`, dependency traversal includes parents, constraint targets, pole targets and object targets referenced by drivers. Automatic pairing prefers stored rig identity or matching names and rejects an ambiguous best match. In `interpolation.py`, sampling includes quarter-frame positions and values just before boundaries; refinement compares midpoint transforms and related values. In `engine.py`, bake jobs evaluate the dependency graph, refine samples, guard take size and restore the original scene frame. These statements are limited to the inspected functions.

The receipts preserve revision and file hashes in [primary026](../Records/primary026.json). Code reading does not prove that every Blender constraint transfers, that the receiving Studio code preserves every curve, or that the installed local plugin matches this revision. Those require an explicit round-trip test. Do not call this a verified production integration simply because the repository exposes plausible mechanisms.

## Why dependencies change animation

An animator may see motion that does not live directly on the visible bone's own action. A parent, constraint target, driver or time remapping can influence the evaluated result. A transfer procedure that looks only for direct keys can miss that result even when the scene looks correct in Blender. Conversely, baking every frame can create a large file without resolving an incorrect coordinate convention or a mismatched rig. The useful question is whether the evaluated pose at the required time survives the transfer.

Build a small witness take before a long cutscene. Include an intentional hold, a sharp change, a smooth arc, a root translation and a camera change if camera transfer is needed. Use a neutral floor and a clearly marked prop. Add complexity one cause at a time: first direct animation, then a parent or constraint dependency, then any intended time remapping. This isolates failures without forcing Claude to reason over a huge scene.

## Discontinuity and frame-rate checks

Record source frame rate, source time, destination frame rate and destination event time. A held pose followed by a sharp change needs samples on both sides of the boundary. Otherwise a reconstructed curve can invent a slow drift where the animator intended a snap. A smooth curve needs checks between keys, since matching endpoints alone can conceal an incorrect arc. Quarter-frame sampling and adaptive refinement in inspected code are reasons to test these cases, not guarantees that all cases pass.

Choose a compact comparison table: root position, torso orientation, head aim, selected hand endpoint, support endpoint, prop frame and camera field of view. Record values at major keys and at several midpoints. Separate numerical agreement from visual appeal. A transfer can faithfully reproduce a poorly directed action, while an attractive still can conceal a broken transition. Inspect normal-speed playback after numerical checks, with effects disabled first.

## R6 and ownership constraints

The visible character remains six rigid body parts. Blender helper controls may assist authoring, but they must not create visible elbows, knees or deformation contrary to owner rules. Verify paired objects explicitly when several similar rigs exist. Use a copied test scene and preserve the original take. Eclipse remains the animation/camera workflow and Forge the intended VFX workflow; this research does not authorize replacing approved locomotion or reconfiguring the live project.

## Claude handoff

Request the exact tool revision, a dependency sketch, the witness take and the comparison table before a full transfer. If pairing is ambiguous, resolve the identity rather than renaming arbitrary objects until the warning disappears. If the first mismatch occurs only after import, investigate transfer and runtime ownership separately from animation direction. Report unsupported channels and untested cases. Pair [88 AI animation enhancers - exaggeration needs a contact contract](88%20AI%20animation%20enhancers%20-%20exaggeration%20needs%20a%20contact%20contract.md) with [79 R6 twitch diagnosis - animation ownership before extra keyframes](79%20R6%20twitch%20diagnosis%20-%20animation%20ownership%20before%20extra%20keyframes.md): an automatic enhancer, an interchange tool and an animation controller solve different problems and require different evidence.
