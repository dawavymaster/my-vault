---
title: Sebastian whale summon and water scale
tags: [research, modeling, creature, water, sebastian]
date: 2026-10-15
---

# Sebastian whale summon and water scale

Related: [Research index](../INDEX.md) · [Sebastian](../../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Sebastian.md) · [Creature spectacle](Film%20action%20and%20creature%20spectacle.md)

## What the reference actually contributes

Sebastian is an original project character. His notes specify a giant blue whale for G. A documentary whale is therefore a component reference for shape and water interaction, not a canonical portrayal of Sebastian. Earlier whale-related searches surfaced other species and irrelevant game guides; those should not be promoted to exact identity references.

[Blue Whale, Blue Planet, BBC Studios](https://www.youtube.com/watch?v=1fzT6ifrhL8) · [Local video](../Media/Tutorials/1fzT6ifrhL8.mp4) · [Sixteen sampled frames](../Evidence/1fzT6ifrhL8-s4-overview-sheet.jpg). At 1.906–9.531 seconds, an elongated pale body is seen against dark water, leaving substantial empty space around it. The later samples show a rounded back near the surface and water collecting along its sides. At 43.844–51.469 seconds, the tail region and broad flukes become the main foreground shapes, with water draining from their edges. The final samples are branding and credits. The [BBC Learning Hub page](https://www.bbclearninghub.com/videos/blue-whale) independently describes a Blue Planet blue-whale excerpt. Sixteen stills cannot establish the exact swimming rhythm, scale in meters, fluid simulation settings or sound. No continuous motion or audio review was performed.

## Original modeling brief: identity before surface detail

A future Sebastian summon should be recognizable before glowing accents or water obscure it. Establish an elongated main body, an intentional head shape, a narrow tail connection and broad horizontal flukes. Keep the proportions tied to a selected blue-whale reference set. Do not casually combine the long fins of a different whale, a shark-like tail and a generic fantasy head merely because each individual asset looks attractive. If the game intentionally stylizes anatomy, document the specific exaggeration and its visual purpose.

Begin with a clean silhouette mesh in Blender. Give the largest forms enough geometry to hold their contour from the intended camera, especially around the head, back and tail. Internal topology should support bending without a visible waist pinch. A giant creature often exposes defects because its outline remains large on screen, even when the skin texture is not detailed. A sculpted skin pass cannot repair an unstable outline or a tail that folds like a piece of cardboard.

Create three provisional inspection poses: a neutral suspended pose, the strongest intended body curve, and the impact or disappearance pose. These are proposals for an isolated future asset task. Compare the mesh in all three before committing to surface detail. Check that the body’s apparent volume survives bending, that the tail base does not collapse, and that the flukes retain their broad shape. If the project uses a simpler model without skinning, choose a small number of separated forms whose motion is deliberate rather than simulating deformable anatomy badly.

Surface design should communicate broad mass first. Use a restrained tonal pattern, a clear top-to-underside relationship, and highlights that reveal curvature. Avoid tiny high-contrast scratches distributed uniformly across the entire creature. Those details will shimmer or vanish at gameplay distance while making the close view look noisy. The user requested Figma for texturing work in earlier briefs; Figma is appropriate for organized graphic masks, decals, color guides and review boards. It does not replace the need to inspect UV mapping, material response and deformation in the actual 3D pipeline.

## Original staging brief: make the size visible

The proposed summon needs a scale witness. That can be the player below it, a recognizable architectural span, or a warning footprint already tied to the G ability. A whale occupying the whole frame without a reference object can look like a small model filmed closely. Leave one familiar element visible long enough for the viewer to compare sizes. In live arena play, preserve the defender’s ability to read the warning rather than forcing a cinematic camera on every nearby player.

Separate the creature’s arrival from the impact. A future presentation could first show a broad overhead shadow or controlled luminous outline, then reveal the body’s volume, then resolve the tidal event. Choose the sequence that fits the current ability’s timing. Do not lengthen its warning or damage window merely to accommodate a more elaborate reveal. The project’s current G behavior must be inspected during an implementation task before any timing proposal becomes code.

If the creature is supernatural and suspended in air, establish that rule visually. A short emergence boundary, water gathering along the underside or a clearly stylized glow can explain the impossible placement. Do not imitate natural swimming so literally that the creature appears to paddle through empty air without support. Conversely, do not animate every joint at high speed simply because the attack is powerful. A large body can read as heavy through deliberate orientation and a coherent movement of the whole mass.

For a proposed downward impact, define the contact surface before adding splashes. The body, water volume and effect origin should converge on the same intended location. If the whale disappears above the ground while the splash appears somewhere else, the event feels like two independent assets. If the whale intersects the entire arena floor before reacting, it loses physical credibility. Choose whether the body visibly contacts, dissolves into water, or passes through a supernatural boundary, and make that choice readable.

## Original VFX decomposition: water is several events

Separate a water effect into a main body of water, a leading splash edge, droplets, mist and residual surface motion. Each component has a different communication job. The main body explains volume. The leading edge shows direction and expansion. Droplets add a short sense of breakup. Mist softens distant edges. Residual motion tells the viewer the event has finished without leaving the area visually dead. Not every quality tier needs every component.

A non-mesh treatment can use carefully authored textures on particle emitters, beams or trails where those primitives fit the intended image. A mesh may be justified for a curved sheet of water or a silhouette that must read from several angles. Select the primitive based on the shape and viewpoint, not on a claim that “non-mesh” is always cheaper. Large transparent layers can be expensive and visually muddy. Their cost and overlap must be measured in the actual engine and scene.

The leading edge should not become a solid white wall around the player. Preserve openings or a low enough profile to see opponents where gameplay requires it. Keep the warning footprint visually distinct from the decorative splash. If the splash expands beyond the actual damage region, make the outer material look like harmless spray rather than a second attack. The same distinction matters when the effect reaches a wall: an attractive plume should not imply the attack passes through geometry if the rules do not permit that.

Water attached to the creature must detach coherently. A proposed drip or ribbon should begin on a relevant surface and inherit a believable initial direction before separating. Do not leave all particles locked to the whale after it vanishes. On cleanup, stop new emission and let already emitted particles complete an appropriate short lifetime, unless the existing effect system requires an immediate removal for correctness. Test interruption and actor removal; a single complete playback is not sufficient.

## Review questions and future evidence

Compare the summon in plain shading, with water only, and with its final treatment. If the plain model has no recognizable scale or anatomy, the effects are carrying too much responsibility. If the water-only pass hides the floor and all nearby actors, reduce the overlap before adding more detail. If the combined pass makes the warning disappear, redesign the hierarchy around the combat information.

Future gameplay validation should include a defender near the edge of the warning, a high and low camera, a wall-adjacent cast, multiple simultaneous summons, a canceled cast, a missing target and a low-effects setting. Record whether the camera stays under player control, whether the warning remains readable, and whether the visual lifetime matches the existing gameplay lifecycle. Only G may stun or knock down. This note does not change any damage, movement or crowd-control rule.

The next useful reference would be a clearly identified blue-whale turn or underwater approach with continuous motion review, followed by a finished stylized water-impact showcase. A humpback breach can still inform spray breakup if labeled as a separate component study, but it should never silently replace the blue-whale anatomy reference. The present evidence is enough to guide a silhouette and layering brief; it is not enough to claim a finished animation or physically validated fluid effect.
