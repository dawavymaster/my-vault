---
title: "Directional slashes and shape hierarchy"
tags: [research, animation, vfx]
date: 2026-10-15
---

# Directional slashes and shape hierarchy

Related: [Research index](../INDEX.md) · [Sword arc study](Sword%20arcs%20and%20compact%20attack%20readability.md) · [Explosion study](Explosion%20contraction%20release%20and%20screen%20occupancy.md)

## Source and evidence

[Shanks & Mihawk VFX — Roblox Studio](https://www.youtube.com/watch?v=YDrrHwNNBy0), uploaded by hazu, presents several short sword-energy effects on a blue checker floor. [Local video](../Media/Tutorials/YDrrHwNNBy0.mp4) · [Overview sheet](../Evidence/YDrrHwNNBy0-s5-overview-sheet.jpg) · [First release samples](../Evidence/YDrrHwNNBy0-s5-target-sheet.jpg).

The local file measures 13.35 seconds. Thirty-two stills were inspected: sixteen spread across the file and sixteen between 1.40 and 2.90 seconds. The title names Shanks and Mihawk, but the sampled dummy-scale footage does not independently identify which exact attack belongs to which character. This note therefore treats it as a named franchise-inspired VFX showcase. It does not mark either character's canon, model or moveset as verified. No continuous viewing, source-project inspection, audio study or live combat testing was performed.

## Observed progression

At the beginning, a small figure occupies the lower-left region of a broad empty test plane. A thin red line extends from the figure. The 1.60-second targeted sample contains a concentrated white-pink burst farther into the scene. By 1.70 seconds that area has a red vertical form, dark spikes and a bright perimeter. At 1.80 seconds a long bright diagonal slash dominates the composition. Later samples show large curved crescents, thin circular accents and straighter luminous strokes around a disturbed dark patch of floor. Smaller arcs also remain close to the source figure.

The first effect leaves a dark debris-like footprint before the next effect begins. Around 5.42 seconds a compact red circular arrangement appears, expanding in the following overview sample into a broad horizontal red-white crescent. Later, a pale blue-white slash sequence rises into a much taller spiraling form. The overview does not resolve every intermediate shape or prove the exact amount of forward travel, but it clearly demonstrates different dominant silhouettes within one visual test space.

The floor grid and relatively consistent elevated view are valuable. They make it easier to compare effect footprint and source position without a new background competing for attention. This presentation is appropriate for a visual study. It is not sufficient evidence that the effects remain readable against a detailed map, at ground level, behind a player avatar or in a crowded match.

## Original design interpretation: one dominant gesture

The most useful distinction is between the primary gesture and its supporting energy. A long diagonal line reads as a cut. A broad crescent reads as a sweeping passage. A rising spiral reads as upward accumulation or a vortex. Their colors can reinforce those meanings, but the shape should communicate first. If every attack is surrounded by identical rings, sparks and smoke, the roster loses visual specificity even when each effect looks individually expensive.

For a new move, describe the main gesture in one sentence before choosing textures: a narrow thrust escaping along the weapon axis, a lateral sweep expanding across the ground, or a rising cut that leaves a vertical remnant. This sentence becomes the test for every layer. If a decorative streak points in the opposite direction and weakens the gesture, remove or reorient it. If a particle cloud hides the leading edge, reduce it. An effect can contain complexity while still giving the viewer one dominant action to follow.

The sampled red sequence combines a large distant formation with smaller energy close to the caster. That suggests a useful connection between cause and result. A detached explosion with no visual connection to the sword can feel arbitrary. A restrained near-weapon cue can establish that the fighter produced the distant effect. It need not be an unbroken line across the entire screen. A consistent orientation, timing relationship and color family may be sufficient, provided gameplay testing confirms that players understand the source.

## Readable damage versus decorative aftermath

The dark floor disturbance is visually effective because it survives after the brightest strokes disappear. In SMASH, such residue must not misrepresent collision or damage. A cracked-looking patch can be decorative without changing the map's physical surface. If it remains after the move becomes harmless, its value and motion should make that inactive state clear. A fresh warning should not look identical to an expired mark. This is especially important when several players use related colors or when a player returns to a location after briefly looking away.

Avoid copying a showcase's apparent launch or floor eruption into non-G crowd control. The owner's current rule reserves stun and knockdown for G. A non-G energy slash can still feel forceful through the attacker's pose, directional streaks, sound and localized visual response. It should not secretly acquire forced enemy movement because an implementation assistant interprets words such as devastating, explosive or cinematic as permission to alter mechanics.

## Candidate primitive choices

Roblox beams provide textured connections between attachments, with controllable widths and curvature. They can be useful when a designer needs explicit endpoints and a shaped span. That makes them a candidate for some linear or curved energy features, but this showcase does not expose whether its creator used beams, meshes or another method. [Roblox beams](https://create.roblox.com/docs/effects/beams).

For a future prototype, test one primary stroke and one secondary edge before assembling a large library of effects. A mesh-based crescent can offer a stable volumetric silhouette, while a simpler textured representation may suffice for a brief camera-facing accent. Compare them from the actual gameplay angles. A shape that disappears edge-on may be acceptable in a controlled cutscene and unacceptable in a free-camera arena. The choice should follow the intended coverage, not a blanket rule that non-mesh effects are always faster or more professional.

Keep the texture's directional information aligned with the movement. A pointed tip facing backward can make an advancing projectile look as if it is being pulled toward the caster. Repeated decorative marks can also crawl at a different apparent speed from the main shape. Review the effect against a still grid before introducing camera motion, because camera movement can conceal those disagreements. Document which motion belongs to the geometry, which belongs to the texture and which belongs to the camera.

## Cinematic adaptation without losing the arena version

A cinematic version can begin close to the hand, follow the weapon's intention and reveal the larger footprint after release. Establish the attacker-target axis before using an orbit or a rapid angle change. A momentary crossing of the action axis can be deliberate, but the next shot must restore the audience's understanding of who is attacking whom. Dynamic camera work should clarify scale and intention rather than continually move to a new angle because movement itself seems impressive.

Retain a separate gameplay-readable presentation if the cinematic is optional or local to the participants. Spectators and uninvolved players need the authoritative move footprint without being forced into the same camera. Do not assume that a client-side cinematic can pause the whole match. The actual project architecture must be inspected before any implementation. This research only supplies a proposed visual grammar and review questions.

## Useful tests and next study

Compare the primary shapes in grayscale and at a distant camera scale. If a straight slash, wide sweep and rising spiral all collapse into the same white blob, reduce overlapping brightness and restore their silhouettes. Check the effects over a light building, a dark alley and a character-colored background. Turn off secondary particles to confirm that the core action remains understandable. Then add two unrelated nearby abilities and inspect whether the source figure and target remain distinguishable.

A continuous review would help establish whether the red formation is one complex attack or a sequence of repeated actions. Source-project access would be required to identify primitives or optimization techniques. Neither is claimed here. The present study preserves the visible differences between dominant gestures, connects them to concrete arena-readability tests and avoids assigning unsupported character canon to generic demonstration rigs.
