---
title: Kahndaq sand rock and organic terrain transitions
date: 2026-10-14
tags: [smash, research, maps, kahndaq, terrain, materials]
review_scope: Owner art direction and official terrain documentation inform these proposals. Reference videos are verified leads; no terrain or downloaded asset has been adopted.
---

Related: [VFX modeling and map curriculum](VFX%20modeling%20and%20map%20curriculum%20INDEX.md)

Kahndaq should follow the owner’s dusty, gritty sand direction with minimal gold. Its identity should come from mass, erosion, warm mineral variation and the relationship between architecture and ground. Large gold surfaces would compete with that direction and with bright combat powers. Use metallic accents sparingly at a meaningful focal point rather than distributing them across every column and doorway.

The map is a battleground-fighter space. Its terrain should support readable engagement and escape, not merely resemble a landscape render. Keep the main fighting surfaces understandable from the normal camera. Use larger changes in height to define routes and boundaries, then place finer irregularity where it contributes to appearance without making movement unpredictable.

## Establish three scales of terrain

At the largest scale, define the horizon, the arena basin and the architectural landmark. The distant landforms should frame the playable space rather than compete with it. At the middle scale, shape banks, terraces and rock groups that organize routes. At the smallest scale, add surface breakup and sparse debris. If every scale is equally busy, the player cannot distinguish a route from decoration.

Ryan King Art’s [mountain tutorial part one](https://www.youtube.com/watch?v=n-c2MMLmNBw) and [part two](https://www.youtube.com/watch?v=O7o6lNBbaBQ) are useful terrain-study candidates. The creator’s [own series post](https://blenderartists.org/t/creating-realistic-rocky-mountains-in-blender/1441712) confirms the series context. They should be watched for transferable terrain decisions; a scenic mountain render is not automatically suitable arena geometry.

Avoid scattering rocks at uniform intervals. Group them according to an imagined cause: a weathered outcrop, debris at a wall base or a deposit along the inside of a curve. Leave deliberate empty areas for combat. Sparse open sand gives dust effects room to read and makes the more detailed rock groups feel intentional.

## Blend architecture into the ground

A building that meets a perfectly flat sand plane with a hard seam can look placed on top of the world. Create a transition in shape as well as material: a slight accumulation at the base, a worn step edge or a small change in ground contour. Keep it restrained enough that the entrance remains legible. Do not bury every foundation equally; exposure and use should create variation.

Where a mesh rock meets terrain, inspect the contact from the low camera angles players actually produce. Hide only the unavoidable intersection, not an entire weak model. Match the broad color and roughness relationship across the boundary, then let each surface keep its own detail. A ring of small rocks around every large rock is an obvious seam-hiding pattern and quickly becomes visual clutter.

Roblox’s Terrain Editor provides sculpting, smoothing, painting and flattening tools, with heightmap import as another option. Those are available approaches for future implementation, not commands to apply to the current map. The terrain and any imported mesh still need a deliberate playable collision surface. [Terrain Editor documentation](https://create.roblox.com/docs/studio/terrain-editor)

## Keep dusty surfaces distinct from metallic surfaces

Use color variation at several scales. A broad warm-to-cool change can separate sunlit sand from shaded stone. Smaller variation can describe wear without turning the ground into high-frequency visual noise. Roughness should support the material identity; polished highlights on every grain undermine the gritty direction. A small reflective accent can be effective precisely because the surrounding surfaces are subdued.

Avoid baking strong directional shadows into a reusable ground color texture. A dark mark can represent dirt or a stain, but a painted shadow may contradict the actual sun direction. Check the palette under the intended daytime lighting and a neutral test light. A surface should not depend on one dramatic grade to remain recognizable.

## Design destruction and reset together

For a destructible pillar or wall section, define the intact boundary, the damaged opening and the reset state before producing debris. Decide whether destruction changes movement or is cosmetic. If the visual opening changes but collision does not, a player may attempt to escape through an invisible wall. If collision disappears while the intact facade remains visible, cover becomes deceptive.

Dust should emphasize the event without hiding the resulting route for too long. Fragments near feet should not become unexpected persistent obstacles unless that behavior is intentional. A reset should restore both the appearance and the agreed collision state, and it should not trap a character in newly restored geometry. These are future design requirements to validate against the existing destruction system.

## Practical blockout study

Create a paper or digital plan of one sand court, a low ruin, a broad escape route and a sheltered side route. Mark camera pinch points and places where a bright power would be difficult to see. Make three grayscale thumbnails from player height. If the main route disappears without color, improve the forms before texturing. Add only enough ground variation to connect the ruin to the landscape. This gives Kahndaq a strong identity while keeping its arena function readable.
