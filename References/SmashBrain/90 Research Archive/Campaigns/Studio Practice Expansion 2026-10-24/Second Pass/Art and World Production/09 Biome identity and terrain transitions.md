---
title: Biome identity and terrain transitions
date: 2026-10-24
tags: [smash, terrain, environment, composition]
type: production-study
related: [INDEX.md]
implementation_tested: false
---

# Biome identity and terrain transitions

## Primary source

Environment Art Lead Joanna Wang's [Crafting the world of Tsushima](https://blog.playstation.com/2020/07/09/crafting-the-world-of-tsushima/) explains the team's deliberate adaptation of real references and its use of restricted foliage variety, bold color relationships and quieter textures to establish memorable natural areas. I read the article. The terrain exercise below is an original SMASH proposal; it does not imply that the same palette or terrain system should be copied.

## A biome needs a few strong rules

A natural area becomes coherent when its landform, vegetation, surface material, weather and human use support one another. Scattering every available tree and rock produces variety without identity. Define a dominant landform and a small set of supporting species or shapes. Then decide what changes at boundaries and why.

In an arena, natural composition also serves navigation and combat. Large forms establish routes and visibility. Medium forms create cover or spatial rhythm where approved. Small detail supports scale and atmosphere. Do not let dense ground dressing hide the actual walkable surface or suggest impassable areas that players can cross freely.

## Terrain transition procedure

Sketch the broad elevation structure before local decoration. Mark ridges, depressions, routes, water direction if present, and the relationship between architecture and terrain. These are art-direction decisions informed by reference, not a claim of a scientific terrain simulation. Look for plausible causes: sheltered accumulation, exposed rock, worn paths and drainage low points.

Build transitions through overlapping causes rather than hard material rectangles. A path can change gradually through wear and surrounding debris; a wet low area can shift vegetation and surface response together. Keep changes legible at the player's scale. A technically smooth blend can still look arbitrary if the material boundary has no visible reason.

Establish a few review routes through the area, including the transition boundaries. Inspect from ground level, a normal gameplay camera and relevant elevated viewpoints. Fliers may reveal the whole terrain pattern; their approved movement remains unchanged. The area should remain coherent from above without requiring every ground detail to be visible.

## Worked SMASH example

A Kahndaq courtyard meets a sandy lane and a rocky perimeter. The courtyard's worn paving should not end in a perfectly clean straight texture line if the intended scene is old and dusty. Let sand collect where movement and shelter support it while preserving readable central traversal. The rocky edge can use larger forms to explain the boundary, with smaller fragments reinforcing scale.

Do not add many bright material colors to create variety. Existing direction rejects confusing colorful ground patchwork. A restrained palette can still vary through value, roughness, shape and local wear. Rare accents remain purposeful. If the material system cannot create the desired transition cleanly, simplify the design or author a suitable physical transition asset rather than layering unrelated decals indefinitely.

Review the area with a neutral character and then representative approved costumes. A ground treatment that looks attractive alone may reduce foot readability or hide a low effect. Keep the landing and contact regions clear enough to show action. For any proposed terrain change, collision, route and effect-contact tests remain separate implementation obligations.

## Failures and acceptance

Reject vegetation placed without regard to slope, scale or access. Reject uniform density and identical rock rotations across a boundary. Watch for terrain intersecting architecture, floating roots, inaccessible maintenance spaces, and material scales that change abruptly between neighboring surfaces.

Acceptance requires a describable area identity, plausible transition causes and readable movement space from intended viewpoints. Keep a reference sheet showing which features informed the proposal and which were adapted. No terrain or map was edited in this research pass; this is a production exercise awaiting application.

## Claude direction

“Define the area's dominant landform, palette and vegetation rules. Design boundaries from visible causes, then inspect ground, gameplay and elevated views. Preserve current map direction and traversal. Add local detail only after the broad terrain composition and transitions read coherently.”

Related: [Environment motion](10%20Environment%20motion%20around%20still%20combatants.md), [Reuse and stories](08%20Reuse%20without%20repeated%20stories.md), [Surface grounding](16%20Surface-aware%20effect%20contact%20and%20grounding.md), [Index](INDEX.md).
