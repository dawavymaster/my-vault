---
title: LOD transitions and retained signatures
date: 2026-10-24
tags: [smash, lod, modeling, optimization]
type: production-study
related: [INDEX.md]
implementation_tested: false
---

# LOD transitions and retained signatures

## Evidence boundary

The retrieved body excerpt of Valve's [Dota 2 item requirements](https://help.steampowered.com/en/faqs/view/5FB8-4078-8B2A-C52B) distinguishes a normal gameplay model from an optional higher-detail close-view model and describes both reduction-first and refinement-first workflows. Direct page rendering returned incomplete content, so this is excerpt evidence. Those Dota-specific levels and budgets are not Roblox requirements. The retained-signature procedure below is original SMASH guidance.

## Reduce what the viewer cannot use

Level-of-detail work should preserve the information that remains visible at each distance. Uniform reduction can remove a defining notch while retaining many invisible interior faces. Begin by naming the asset's recognition signature: outer contour, large opening, material split, important protrusion and contact edge. These features deserve explicit protection during simplification.

Separate geometric detail from shading detail. A tiny groove may disappear safely from geometry while a broad notch cannot. A bevel that occupies a fraction of a pixel may no longer need its full close-view shape, but a change in silhouette can remain obvious. Material and texture transitions can also pop even when vertex reduction is visually mild.

## Design a transition test

Establish representative near, gameplay and far views, then move continuously between them. Fixed-distance stills are useful but cannot show a transition pop. Include a side angle where silhouette changes are most obvious and a lit angle where normals matter. Keep the camera route stable across revisions.

For each candidate level, write what was removed and why. Retain the source version so a failed reduction can be repaired locally. Automated decimation may provide a starting point, but its output still needs visual and structural inspection. The installed Blender inspection confirms decimation controls exist; it does not demonstrate that a particular reduction preserves quality.

Evaluate the asset in context. A distant building may need its distinctive roofline more than window mullions. A hero's weapon may need its main length and endpoint even when its bolts disappear. A background object can sometimes simplify aggressively without changing player decisions, while a gameplay-relevant edge cannot.

## Worked SMASH example

A Metropolis tower has a stepped art-deco crown, a broad vertical entrance and many repeated facade ribs. A naive reduction damages the crown silhouette but leaves thousands of repetitive rib details. Reallocate effort: preserve the crown's large steps and remove or simplify features that collapse into the same visual frequency at the intended distance. Check that broad material bands do not shift abruptly between versions.

Next place the tower behind a moving fighter. The tower is a landmark, so its identity should remain stable while the fighter changes position. If the transition produces a noticeable jump at the exact moment a cinematic camera pulls back, adjust the representation or transition policy for that use. Do not claim a Roblox-specific transition mechanism without verifying the actual asset/runtime path.

For a physical hammer prop, compare the head, handle and grip at the same distances. A reduced model that shortens the head or closes a visible opening can alter perceived contact. The low representation should preserve the relevant action signature even if the close engraving is absent. This is an asset presentation test, not a change to ability reach.

## Failure modes and acceptance

Reject percentage reduction as the only quality report. Reject approving levels independently without viewing their transition. Watch for changed normals, disappearing silhouettes, texture-coordinate discontinuities, inconsistent bounds and material-slot mismatches. A lower polygon count can still be expensive if it retains unnecessary material complexity or large textures.

Acceptance requires stable recognition, acceptable transitions, preserved meaningful contacts and actual performance evidence when optimization is claimed. Record the camera route, asset version and rendering conditions. A desktop preview does not certify mobile behavior. A Blender result does not establish that the game uses the intended representation.

## Claude direction

“Name the asset's retained signatures before simplifying it. Remove detail according to actual viewing conditions, inspect continuous transitions and preserve the source. Report geometry, materials, textures and measured runtime cost separately. Do not describe a percentage reduction as proof of optimization.”

Related: [Contact topology](01%20Topology%20for%20contact%20and%20moving%20clearances.md), [Modifier order](02%20Modifier%20order%20as%20an%20evidence%20experiment.md), [Terrain identity](09%20Biome%20identity%20and%20terrain%20transitions.md), [Index](INDEX.md).
