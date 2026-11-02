---
title: Flipbook library previews reveal contour and context differences
tags: [research, vfx, visual-study, flipbook, non-mesh]
date: 2026-10-16
---

# Flipbook library previews reveal contour and context differences

Source: [Kajuro — I Made 40+ Particle Flipbooks](https://www.youtube.com/watch?v=IsbbYSKjTYo). [Saved video](../References/Media/IsbbYSKjTYo/reference.mp4), [sample sheet](../References/Frames/IsbbYSKjTYo/overview.jpg). The tutorial/reference video was retained; the advertised asset pack was not downloaded or installed.

## Evidence receipt

Sixteen requested times cover 0–75 seconds. Selected frames were inspected, with no audio or continuous playback review. The creator's title identifies the package as particle flipbooks. The sampled presentation does not expose a full renderer hierarchy or establish the license of individual textures.

Early samples arrange Smoke, Fire and Lightning in separate rows, followed by a pixel-variant label. Later rows show ambient smoke, water and miscellaneous circular forms. Some cells are empty at particular samples, while others are at an expanded or dissipating phase. At 65 seconds a gray spiral surrounds a character; 70–75 show fire/light accents in a character scene. Promotional interludes appear between examples. A shape's absence at one sampled moment cannot establish that the example is broken or deliberately blank throughout its cycle.

## What to learn from a catalog without copying it

A useful reference library separates contour families. A soft filled smoke mass, a ragged fire tongue, a thin lightning line and a circular water ripple solve different visual jobs. A single generated texture tinted into four colors will usually preserve the same underlying material read. For an original SMASH texture set, define what must change in silhouette, breakup, timing and spatial distribution before changing hue. The [poison/acid/smoke recipe](../Design%20Recipes/04%20Poison%20acid%20and%20smoke%20with%20different%20visual%20grammar.md) uses that distinction to prevent unrelated powers from becoming recolored clouds.

Make a contact sheet for the proposed original set, but label it with design intent rather than only element names. Useful labels include compact origin pulse, directional release, expanding contact, persistent hazard edge and low-cost aftermath. The same water-looking circle might serve an impact ripple or a charge indicator; those jobs need different timing and placement. Read the [earlier particle-shape study](../../Visual%20Studies/05%20Particle%20shape%20tests%20as%20controlled%20comparisons.md) before confusing a circular birth distribution with an animated ring graphic.

The source's catalog view and character view are different tests. Catalog rows make contour comparisons easy because backgrounds and scale are controlled. Character scenes reveal whether the texture dominates the body, floats away from contact, or has the wrong scale for the action. Both are necessary for a future production review. An attractive catalog cell alone cannot approve a combat effect.

## Original authoring and selection protocol

Ask AI to generate a specification for one texture family at a time. Include a stable framing rectangle, the active silhouette region, intended alpha interpretation, whether the texture must tile or end, and which phase contains maximum contrast. A request for forty unrelated images is less useful than a smaller coherent family whose registration and motion can be inspected. The [texture-alpha contract](../Engine%20and%20Lifecycle/01%20Texture%20alpha%20is%20a%20production%20contract%20not%20a%20glow%20fix.md) should govern export rather than a black preview background.

Before accepting an atlas, extract its cells back into a row. Look for unintended scale jumps, wandering centers, duplicate cells, sudden contour changes and a last-to-first seam when looping is intended. The [offline atlas experiment](../Lab/Atlas%20integrity%20and%20temporal%20sampling%20counterexamples.md) supplies concrete controls for several of these failures. It does not grade whether a smoke shape is beautiful or whether the animation feels energetic; those still require visual judgment and playback.

At runtime, separate texture animation from particle motion. A swirling texture can be placed on a moving particle, creating two simultaneous motions. If both rotate aggressively, the result may feel incoherent. Test the animated texture on a fixed carrier, then add the carrier trajectory. Use the [birth/carrier contract](../../Engine%20and%20Lifecycle/01%20Specify%20particle%20birth%20and%20carrier%20motion%20separately.md) to describe what follows the fighter and what remains in the world.

## Rejection cases and Claude prompt

Reject an effect whose strongest cell is never visible at the intended lifetime, whose repeated texture becomes obvious across many particles, or whose low-quality version loses the only threat boundary. Do not hide these issues by turning up bloom. The [quality-tier study](../../Engine%20and%20Lifecycle/06%20Measure%20non-mesh%20cost%20without%20erasing%20the%20attack.md) should control what is preserved when density is reduced.

Claude should inspect the selected source frames, identify two contrasting contour families, and propose original assets for two specific SMASH layer jobs. Return a cell strip, alpha-only preview, dark/light composites, an intended timeline and a character-context comparison. Keep source material as reference rather than treating a storefront preview as authorization to reuse its texture. State which checks are automated, which are visual and which remain unperformed in Roblox.

Related: [Expansion index](../INDEX.md) · [Visual index](INDEX.md) · [AI authoring and review prompt](../Prompts/Claude%20non-mesh%20failure-driven%20authoring%20protocol.md)
