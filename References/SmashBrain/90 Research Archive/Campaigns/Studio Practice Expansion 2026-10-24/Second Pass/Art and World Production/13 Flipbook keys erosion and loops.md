---
title: Flipbook keys erosion and loops
date: 2026-10-24
tags: [smash, flipbooks, non-mesh-vfx, animation]
type: production-study
related: [INDEX.md]
implementation_tested: false
---

# Flipbook keys, erosion and loops

## Evidence and boundaries

The official [Roblox particle guide](https://create.roblox.com/docs/effects/particle-emitters) documents flipbook layouts, frame playback controls and memory-related limitations. That body was read in the first pass and retained here; no new runtime test is claimed. [VFX Apprentice's article](https://www.vfxapprentice.com/blog/10-league-of-legends-vfx-design-tips) additionally discusses evolving shapes and timing. The frame-design procedure below is original work, not a copied sheet or a claim that any current Forge export was inspected.

## Animate shape, not only opacity

A flipbook can encode changing contour, internal breakup and directional energy. If every frame is the same blob with less opacity, the result often feels like a fading picture. Plan a small number of meaningful shape keys before drawing intermediate frames. The keys should express formation, strongest structure, breakup and disappearance.

Distinguish a one-shot burst from a persistent loop. A burst has a beginning and a final loss of structure. A loop must return to its initial state without an obvious reset, or use a supported playback strategy that avoids requiring that seam. Do not accidentally repeat a burst's explosive beginning during a quiet sustained phase.

## Frame construction procedure

Sketch the main contour in low detail. Track its center of mass and dominant direction between keys. Decide which regions expand, split, curl or disappear. Add internal detail only after the outer progression reads. Fine noise cannot repair a jump in the main contour.

Keep the registration consistent. The effect's attachment point should not wander because each frame was centered differently. Where movement inside the sheet is intentional, distinguish it from world movement of the particle. Otherwise the combined result can double the motion or create an unexpected wobble.

Design erosion spatially. Let breakup explain the effect's material or energy: a smoke-like form may fragment differently from an electrical flash. Use the character's established visual language. Avoid presenting one generic erosion pattern as suitable for every hero. The art should remain readable at the intended game size, not only in a large sheet preview.

## Worked SMASH exercise

Create a proposed non-mesh impact burst for a heavy physical strike. The first key establishes a compact contact shape. The next expands decisively away from contact. Later keys break the perimeter and reduce the dense center so the target becomes visible again. The timing is fitted to the actual approved action rather than extending the move to accommodate the sheet.

Review the frames as a contact sheet and in normal-speed playback. The contact sheet reveals contour jumps and registration errors. Playback reveals rhythm, apparent speed and whether the final disappearance pops. Then place the effect in its spatial context. A sheet that looks excellent alone may cover the entire fighter when scaled to the scene.

For a looping aura, test several cycles rather than one. Watch for a recurring bright pulse that was never intended, a visible reset edge or particles whose separate lifetimes synchronize into an artificial rhythm. Varying start phase can help only if the underlying loop is appropriate; it should not be used to hide a fundamentally broken cycle.

## Failure modes and acceptance

Reject AI-generated frame grids whose topology changes arbitrarily, duplicated frames used to imply more animation, and forced upscaling presented as higher detail. If AI assists with concepts, curate and reconstruct the temporal progression into a controllable authored sequence. Do not call an image generator's output animation-ready without frame inspection.

Watch for alpha fringes, inconsistent crop, mismatched frame ordering, wrong playback rate and filtering artifacts. Test the actual exported texture and material setup. Memory pressure or lower visual settings can alter the result, so essential information needs a reviewed fallback rather than depending on decorative richness alone.

Accept when contour progression, registration, rhythm and disappearance support the intended event in context. Record source sheet, export dimensions, playback settings and evidence. No sheet was generated or tested here; these are proposed acceptance conditions.

## Claude direction

“Design the major shape keys before intermediate detail. Keep registration and causal motion coherent. Review both the sheet and actual playback, including repeated loops and the final frame. Reject arbitrary frame mutations, and prove that the exported effect still reads at gameplay size.”

Related: [Formation](12%20VFX%20formation%20as%20directed%20energy%20transport.md), [Perspective dialects](14%20Perspective-specific%20VFX%20dialects.md), [Cutscene scale](15%20Cutscene%20effects%20with%20visible%20cause%20and%20scale.md), [Index](INDEX.md).
