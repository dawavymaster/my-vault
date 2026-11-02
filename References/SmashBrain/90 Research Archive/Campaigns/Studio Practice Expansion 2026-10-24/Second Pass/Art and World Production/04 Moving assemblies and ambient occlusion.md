---
title: Moving assemblies and ambient occlusion
date: 2026-10-24
tags: [smash, modeling, baking, props]
type: production-study
related: [INDEX.md]
implementation_tested: false
---

# Moving assemblies and ambient occlusion

## Primary source

In [Baking and Presenting a Mech in Toolbag](https://marmoset.co/posts/baking-and-presenting-a-mech-in-toolbag/), Dmitry Danilenko describes named texture sets, organized component positions and selective separation of parts during baking. He also discusses avoiding certain static occlusion assumptions on moving machinery. I read his authored account; I did not inspect his interactive model or execute his workflow. The assembly tests below are original SMASH guidance.

## A resting pose is not every pose

Ambient occlusion can suggest contact and depth, but a baked shadow is tied to the conditions under which it was created. When one component moves, a dark patch baked from its old position may remain. This can look like dirty material rather than an obvious technical failure. For an animated prop, identify which shading relationships are permanent and which are state-dependent before baking.

Separate geometry into functional components. A hinge, sliding panel, removable piece and fixed housing have different relationships. Do not merge them solely to simplify the object list. Record pivots, local axes and intended ranges. A physical prop may use meshes; its energy, smoke or magical emission still follows the current non-mesh rule.

## Production exercise

Create an assembly-state table before surface polish. Include closed, partially open, fully open and any cinematic extreme that is actually intended. For each state list surfaces newly exposed and surfaces that stop touching. Those are the regions most likely to reveal false permanent shading. The table also identifies geometry that needs an interior rather than a single-sided shell.

Prepare a dedicated bake arrangement with stable source names and a clear mapping back to the assembled asset. If components are separated for projection, preserve a record of their original transforms. An exploded bake layout is a technical setup, not the final model. Avoid manual reconstruction from memory after baking.

Review the assembled low asset with baked maps in every relevant state. Use a neutral light and then the intended shot lighting. Disable the occlusion contribution temporarily when diagnosing suspicious dark regions. If a patch stays when its supposed occluder moves away, investigate whether the map is encoding a relationship that should be dynamic.

## Worked SMASH example

An Iron Man shoulder attachment has a small mechanical panel that opens during a cinematic. In the closed state, a dark seam looks convincing. In the open state, the inner surface still shows the silhouette of the closed cover. The correct response is not automatically to brighten the entire material. Determine whether the cover contributed inappropriate baked occlusion, whether the interior lacks geometry, or whether the texture assignment is wrong.

Keep a consistent base material for the fixed housing. Treat state-dependent shading separately where the actual engine and approved asset design support it. If the chosen workflow cannot reproduce the intended mechanical behavior reliably, simplify the opening design rather than claiming the problem is solved by a still render. The opening must be reviewed in motion and in its exported state when implementation is undertaken.

A Batman grapnel prop raises a related issue: a cable outlet or moving latch should not inherit permanent shadows from a temporary staging pose. The character's hand may occlude the object during use, but a bake made with the hand in place can produce an implausible dark handprint when the prop is displayed alone. Decide whether the hand is a bake contributor deliberately.

## Failures and acceptance

Common failures include baked shadows from temporary supports, mirrored textures that put wear on the wrong moving side, shared maps whose names hide different component states, and pivots that drift after export. Another is polishing only the closed state because it occupies most of the preview.

Accept when all intended states have coherent surface appearance, newly revealed regions are complete, and component motion preserves expected clearances. Check that a repeated play returns to the same rest state. Keep model, map and animation versions linked. This note proposes those checks; it does not certify any mechanical animation or import.

## Claude direction

“List the prop's functional parts and intended states. Identify which occlusion relationships are permanent. Bake only the intended contributors, restore the assembled state deterministically, and inspect every newly exposed surface. Do not conceal state-dependent shading errors with global material edits.”

Related: [Bake triage](03%20Bake%20cages%20and%20skew%20triage.md), [Contact topology](01%20Topology%20for%20contact%20and%20moving%20clearances.md), [Panel interfaces](11%20Reusable%20panels%20and%20trim%20interfaces.md), [Index](INDEX.md).
