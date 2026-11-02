---
title: Modular kits UV density and material consistency
date: 2026-10-14
tags: [smash, research, modeling, uv, materials, modular]
review_scope: Primary creator pages and Roblox texture documentation inspected. Dimensions and exercises are proposed design choices, not measurements of the current maps.
---

Related: [VFX modeling and map curriculum](VFX%20modeling%20and%20map%20curriculum%20INDEX.md)

A modular kit should repeat a construction rule without repeating an obvious visual stamp. For a battleground arena, the most important rule is usable space: door openings, curb heights, wall thickness, cover dimensions and camera clearance should remain predictable. Facade ornament, surface wear and window rhythm can vary around those constraints. Randomization should not quietly change whether a player can escape a corner or aim past an obstacle.

[Polygon Runway’s modular building tutorial](https://www.youtube.com/watch?v=I53joCFVJmo) is a verified public video lead whose description mentions array-based assembly and variation. [Josh Gambrell’s trim-sheet tutorial](https://www.youtube.com/watch?v=sny8ot97Ixc), linked from his [own portfolio](https://wooden_rain.artstation.com/projects/2qx6Oa), is a complementary surface-detail study. Neither video has been watched in this lane, so the exercise below is an original SMASH proposal rather than a reconstruction of either lesson.

## Establish a small kit contract

Begin with a straight wall bay, an outside corner, an inside corner, an opening, a cap and one transition piece. Use a consistent origin convention and connection locations. Assemble a closed test loop before building a district. This exposes accumulated gaps, mismatched trim heights and incorrect corners while the kit is still cheap to change.

Keep visual modules and collision modules distinguishable. A decorative column can have a complex silhouette while the nearby playable boundary remains simple. Conversely, an arch must not use a collision approximation that fills its opening. The visible design and the playable space must agree at the points players interact with. Do not assume a mesh that snaps correctly in Blender will arrive with the same pivot, scale or orientation in Studio; verify the project’s existing import contract.

For variation, change broad attributes first: floor count, roof profile, window grouping and restrained accent placement. Then add a few wear variants. A repeated crack in every wall bay is more obvious than a repeated neutral wall. Place unique damage at meaningful locations, such as exposed corners or impact zones, while keeping the kit’s structural dimensions stable.

## Make texel density an intentional relationship

Texel density describes how much texture information covers a given surface area. It should be consistent among nearby surfaces with similar viewing importance. If a small trim piece is crisp while the adjacent wall is blurry, the mismatch makes both feel artificial. A huge atlas alone does not solve this: UV allocation determines which surfaces receive its pixels.

For a simple exercise, imagine a square surface ten studs wide using a 512-pixel-wide image across its full width. That gives a nominal 51.2 pixels per stud along that direction before considering padding, packing or perspective. This is a calculation for planning, not a recommended global budget. A distant roof and a close cinematic emblem may need different allocations. Compare them at their intended distances and record the reason for any difference.

The current Roblox texture specifications discuss single UV sets, supported material maps and tangent-space normal conventions. They also contain guidance that varies by asset context. Avoid extracting a single maximum-resolution line as a universal prescription; validate the actual import path and device behavior for the asset being produced. [Roblox texture specifications](https://create.roblox.com/docs/art/modeling/texture-specifications)

## Use trim sheets for repeated detail

A trim sheet can allocate image strips to repeated ledges, frames, seams or decorative bands. It is useful when many pieces share a surface language. It is less useful when every asset needs unique damage and the same signature mark repeats conspicuously. Keep a neutral reusable trim family and add limited unique accents where they improve the composition.

Plan padding around UV regions so reduced-resolution sampling does not pull unrelated colors across an edge. Inspect small-scale views for seams, not just the full-resolution texture. Check mirrored UVs against directional text, symbols and asymmetric wear. A mirrored blank panel may be acceptable; a reversed sign is not. Material maps must remain aligned to the same intended surface regions.

Figma can help author consistent graphic motifs, labels and vector trim designs, then export them as raster images. It does not automatically produce physically meaningful roughness or normal maps. Use a material-authoring or baking workflow for those channels, and test them in Roblox under more than one lighting condition. Keep color, roughness and relief responsibilities separate so baked highlights do not fight the scene lighting.

## Arena kit acceptance exercise

Build a small combat pocket from the kit: an entry, a central obstacle, a side escape and a raised edge. Test it with placeholder materials first. Add final materials only after the routes and camera work. Compare a wide view, a close view against the wall and a turning camera behind the obstacle. Check whether repeated texture patterns distract from opponents and whether decorative bevels create collision snags. A useful kit makes later map iteration faster while preserving gameplay clearances and a coherent visual scale.

<!-- knowledge:concepts -->
## Knowledge connections

Focused production notes derived from this research; the evidence scope above remains unchanged.

- [Choosing sprites beams trails or meshes](../../../../14%20Studio%20Production/Knowledge/Concepts/Choosing%20sprites%20beams%20trails%20or%20meshes.md) — Which representation fits the shape the player must perceive?
- [Silhouette detail and viewing distance](../../../../14%20Studio%20Production/Knowledge/Concepts/Silhouette%20detail%20and%20viewing%20distance.md) — Which model details survive the camera that players actually use?
- [Texel density and material responsibilities](../../../../14%20Studio%20Production/Knowledge/Concepts/Texel%20density%20and%20material%20responsibilities.md) — Why do adjacent objects look as if they belong to different games?
- [Modular kits and playable clearances](../../../../14%20Studio%20Production/Knowledge/Concepts/Modular%20kits%20and%20playable%20clearances.md) — Can repeated parts form varied spaces without changing their rules?
- [Arena landmarks routes and visual noise](../../../../14%20Studio%20Production/Knowledge/Concepts/Arena%20landmarks%20routes%20and%20visual%20noise.md) — Can a player find the next useful position during a fight?
- [Export contracts and round trip checks](../../../../14%20Studio%20Production/Knowledge/Concepts/Export%20contracts%20and%20round%20trip%20checks.md) — Which source assumptions survive into the game?
<!-- /knowledge:concepts -->
