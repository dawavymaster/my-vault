---
title: "Inspected visual references and study drills"
tags: [research, directed-production, modeling, cinematic-vfx]
date: 2026-10-19
status: researched-guidance
implementation: false
---

# Inspected visual references and study drills

Related: [Modeling and Cinematic VFX](INDEX.md) · [Plugin training](../../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md)

## Actual review performed

Two official Roblox documentation images were downloaded for the requested research archive and opened at their saved local paths on October 19, 2026. Both were visually inspected as static images. No video playback, audio review, Forge preview, Blender scene or live Studio effect was performed for this study. Their exact bytes and SHA-256 hashes are retained in Records/media.json. A sprite sheet contains multiple authored cells, but inspecting that sheet is one static-image review, not a claim to have watched an animation or sixty-four independent videos.

## Explosion flipbook: phase hierarchy in one sheet

![Official Roblox explosion flipbook](Media/Roblox%20explosion%20flipbook.png)

The 8-by-8 sheet begins with very small bright forms and progresses toward larger irregular fire shapes. Later rows lose much of the bright interior while dark smoke occupies a greater area. The visible progression separates a luminous early phase from a broader residual phase. There is substantial space between the individual forms. These are observations of the sheet, not measured playback timing. The source provides a useful phase reference; its exact frame rate, emitter size and integration into a shot were not tested here. [Official image](https://prod.docsiteassets.roblox.com/assets/lighting-and-effects/particle-emitter/8x8-Explosion.png), [documentation context](https://create.roblox.com/docs/effects/particle-emitters).

The original production lesson is to separate peak brightness from peak area. An impact does not need to remain brightest when its smoke is widest. For a SMASH shot, that separation can create a brief contact accent followed by a lower-priority volume that supports scale. The remaining question is whether the residue leaves the actor's reaction readable. That cannot be answered from this sheet alone; it needs the integrated shot.

Proposed drill: create three future candidates using an original or properly usable texture, with the same visible impact size but different residue duration. Keep the camera and animation unchanged. Review the actor's contact and recovery, then compare how soon the next action becomes readable. Do not use a longer lifetime as a substitute for a larger sense of force. Label the drill unrun until the candidates and review captures exist. The reference image is research material, not an automatic instruction to upload this file into the game.

## Beam curvature: endpoint orientation is part of the design

![Official Roblox beam curvature diagram](Media/Roblox%20beam%20curvature.png)

The diagram shows a blue arch between two lower attachment positions. Red control directions rise from the ends, and P1/P2 sit away from the visible endpoints P0/P3. It makes clear that the arch is shaped by controls beyond simply moving the two endpoints. The official text identifies a cubic Bezier relationship and attachment-axis directions. This is a diagram study, not an executed beam. [Official diagram](https://prod.docsiteassets.roblox.com/assets/engine-api/classes/Beam/Curvature-Diagram.png), [beam explanation](https://create.roblox.com/docs/effects/beams).

The production implication is that changing an attachment's orientation can change the apparent energy path even when the attachment position stays fixed. A wrist rotation may therefore alter a curve unexpectedly if the attachment is also serving as a grip reference. Separate the purpose of the source attachment from the curve-control intent where the implementation requires it. Verify which coordinate space owns each control rather than compensating with arbitrary curve values.

Proposed drill: author a future energy connection between a moving hand and a stationary target, then rotate the hand without moving the target. Compare the intended curve to the actual curve from the shot camera and a side view. Add a deliberate camera move to expose edge-on disappearance. Decide whether camera-facing behavior preserves the intended image or causes an undesirable orientation change. Keep all settings in the candidate record so a later reviewer can reproduce the result. No such test was run in this pass.

## Community case: why diagnosis needs evidence

The r/blenderhelp bevel discussion was read as text. Its commenters disagree about topology and normals, and the original scene was not available for this research. The linked preview resolved back to the thread rather than yielding a separately inspected mesh image. Therefore this collection makes no claim to have visually diagnosed that person's model. The case is useful because it demonstrates how similar-looking symptoms can lead to different suggestions without adequate evidence. [Community case](https://www.reddit.com/r/blenderhelp/comments/1vuq2xl/why_does_the_topology_look_like_this/).

For SMASH, convert that uncertainty into a better bug packet: source version, modifier stack, wireframe, normal-only comparison, imported view and the exact camera interval where the defect matters. Ask the reviewer to identify the failing layer before prescribing a fix. This is more efficient than trying every popular suggestion and losing the ability to explain which change helped.

## Production-source leads and access limits

Blender Studio's public search excerpts on sculpt presentation, simplified shape language, look-development comparison and set dressing were reviewed. Several full pages returned access errors, and subscriber-only lessons were not accessed. The character-retopology livestream was discovered but not watched or downloaded in this art track. It remains a specific next study lead: [Blender Studio retopology livestream](https://www.youtube.com/watch?v=KTpErtIfXcQ). No viewing credit is assigned for its title or description.

The next useful expansion is hands-on evidence: one rigid R6 costume envelope, one imported shading witness, one contact-led Forge effect and one cancellation/replay capture. Those would add a different kind of knowledge than more metadata. Use [visual acceptance](09%20Directed%20visual%20acceptance%20and%20production%20prompts.md) to keep discovery, source reading, static review, motion review and tested implementation separate.
