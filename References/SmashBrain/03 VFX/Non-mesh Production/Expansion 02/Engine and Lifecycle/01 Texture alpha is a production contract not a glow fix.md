---
title: "Texture alpha is a production contract not a glow fix"
date: 2026-10-16
tags: [vfx, non-mesh, textures, alpha, ai-authoring, production-contract]
status: researched-production-guidance
implementation: false
---

# Texture alpha is a production contract not a glow fix

## Evidence and purpose

This study connects source artwork, export interpretation, and the final particle silhouette. It documents a proposed production method, not a tested Roblox texture pipeline. No texture was generated, uploaded, or rendered for this study. The central problem is that an impressive image can become a muddy rectangular card when reduced, tinted, filtered, and overlapped in a fighting game. Increasing brightness cannot repair an incorrect alpha edge, a confused contour, or an export that already contains a background.

PNG stores color separately from alpha rather than storing already multiplied color. That file-format fact comes from the current [W3C PNG specification, alpha representation](https://www.w3.org/TR/png/). It does not establish every internal step in Roblox's texture conversion or renderer. Blender's [image settings documentation](https://docs.blender.org/manual/en/latest/editors/image/image_settings.html) distinguishes straight and premultiplied alpha interpretations. Match the interpretation to the actual source; do not change a dropdown merely because one option sounds more professional. The latest manual may differ from the locally installed Blender version.

## Author the visible shape before the surface detail

Give every texture a sentence describing its job. A flame tongue should communicate a rooted narrow base, a swelling body, and a tapered departing tip. A contact star should communicate an impact center and a few directional accents. A smoke puff should supply soft residual mass without becoming a second hit flash. These jobs require different alpha structures. Asking an image model for a beautiful cinematic explosion often mixes all three, producing a texture that cannot be separated cleanly into timed layers.

A useful art request names the silhouette, occupied area, pivot, directional bias, intended background range, and smallest expected screen size. For a sword accent, request an asymmetric tapered stroke with a clearly identified start and finish, isolated against transparency, with no typography, ground, camera bloom, or unrelated sparks. The absence of a painted background must be verified from the resulting alpha channel; writing “transparent” in a prompt is not evidence that the output contains transparency. If the output is a flattened image, preserve it as a concept and prepare a proper production texture separately.

Inspect the shape as a solid mask before inspecting its color. Reduce it to several anticipated display sizes and ask whether its main direction survives. A detailed lightning filament may disappear into disconnected dots after reduction. A dust ring may collapse into a filled disk because the central opening is too small. These are design failures with spatial consequences, not reasons to automatically raise resolution. Allocate detail to the screen sizes that matter, then check the larger cinematic view for unacceptable simplification.

## Keep alpha and RGB diagnoses separate

Review a suspect edge on black, white, middle gray, and a saturated contrasting background. A dark fringe that appears mainly on bright backgrounds suggests a different investigation from a hard rectangular boundary visible everywhere. Record whether the issue exists in the source image, an exported PNG, a neutral image preview, or only the engine. That sequence narrows responsibility. It avoids repeated edits to the emitter when the source was already matted against black.

Inspect RGB values in transparent and nearly transparent areas where the tool permits. Filtering can mix neighboring samples; unrelated border colors are therefore worth investigating. Edge-color dilation into transparent margins is a candidate remedy for some pipelines, not a blanket engine guarantee. Preserve the alpha contour while testing it, and compare an unchanged control. Do not solve a colored fringe by expanding opacity until the effect becomes a thick sticker. Likewise, repeated multiplication or division by alpha can amplify errors in very faint pixels. Keep one source-of-truth image and document each conversion instead of repeatedly exporting the export.

An offline compositing experiment can explain a suspected mismatch using a simple foreground and known alpha. It must state the color space and interpretation being tested. It cannot prove Roblox reproduces that calculation internally. A useful Claude response says, “This offline result supports an alpha-interpretation hypothesis; the uploaded texture still requires engine comparison.” An unhelpful response labels a spreadsheet or Python composite as a verified rendering fix.

## Preserve usable margins and controlled variation

Texture padding serves sampling and alignment, not just atlas packing. Keep the intended pivot consistent between related frames. Check the bounding shape and the luminous center separately: a moving bright core can create apparent jitter even when every image is centered. A frame sequence should not gain a second flash because a peripheral shape abruptly appears at full opacity. The existing flipbook study covers timing and frame selection; this study adds the upstream requirement that successive images remain artistically compatible.

Separate material variation from event variation. Make smoke softness a texture or tint decision; make the number and timing of puffs a birth decision. If every generated sprite has different perspective, lighting, and scale, random selection may resemble camera movement rather than turbulence. Curate a small coherent family with a common footprint before requesting many alternatives. More generated images are useful only when they expand a controlled vocabulary rather than increase inconsistency.

For an energy effect, retain a readable core without relying entirely on bloom. Examine the source in grayscale and at the planned opacity. Color tinting multiplies an existing texture's appearance; a strongly colored source may resist a different palette. Prefer an intentional neutral or limited palette where recoloring is required. This is a proposed authoring choice, not a demand that all characters share the same white texture. Ghost Rider smoke, a Lantern construct edge, and a magical rune need different shape language even when their export checks match.

## Claude production brief and acceptance

Ask Claude to return a texture receipt containing source file, authoring method, alpha interpretation, export format, dimensions, intended pivot, smallest reviewed size, and backgrounds inspected. Require a contact sheet of those conditions when visual tools are available. Reject vague claims such as “high quality transparent VFX texture” without the source and actual comparisons. Require the final engine receipt to identify the asset version, emitter settings, camera distance, quality setting, and whether the texture was cold-loaded or already cached.

Use this negative instruction: do not disguise edge artifacts with larger bloom, manufacture shader features that the target primitive does not expose, promise volumetric depth from a single card, or add duplicate layers before explaining the base silhouette. If the edge fails only during camera motion, examine filtering and screen-size changes before repainting the whole asset. If the failure occurs only under concurrency, compare overlapping alpha and screen coverage before blaming the source resolution.

Accept the texture stage when the shape remains intelligible at the agreed sizes, transparent boundaries do not create an unintended rectangle, tinting preserves the intended hierarchy, and related frames do not wander around their pivot. Accept the complete effect only after the engine comparison. A good source texture is necessary evidence, but it does not certify timing, sorting, cancellation, readability, or performance. The resulting receipt should name the remaining tests rather than close them by implication.

## Related

- [Flipbook lifetime and sampling](../../Engine%20and%20Lifecycle/04%20Flipbook%20lifetime%20and%20texture%20sampling%20change%20the%20performance.md) connects artwork to particle playback.
- [Particle birth and carrier motion](../../Engine%20and%20Lifecycle/01%20Specify%20particle%20birth%20and%20carrier%20motion%20separately.md) separates texture changes from motion errors.
- [Hellfire and smoke recipe](../../Design%20Recipes/01%20Hellfire%20tongues%20and%20detached%20smoke.md) gives two contrasting alpha jobs.
- [Asset readiness](04%20Prepare%20assets%20and%20streamed%20targets%20before%20the%20effect%20deadline.md) handles the uploaded texture's availability.
- [Screen feedback ownership](03%20Own%20screen%20feedback%20lights%20and%20highlights%20without%20hijacking%20the%20scene.md) prevents bloom from masking source problems.
- [Animation synchronization](06%20Synchronize%20R6%20attachment%20effects%20across%20animation%20and%20preview%20clocks.md) separates image pivot drift from attachment motion.
- [Accessible impact evidence](07%20Design%20accessible%20impact%20and%20record%20quality%20evidence.md) checks the composited result.
