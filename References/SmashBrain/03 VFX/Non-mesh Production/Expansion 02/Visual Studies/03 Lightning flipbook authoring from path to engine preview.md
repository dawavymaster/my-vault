---
title: Lightning flipbook authoring from path to engine preview
tags: [research, vfx, visual-study, authoring, flipbook]
date: 2026-10-16
---

# Lightning flipbook authoring from path to engine preview

Source: [DazMuky — Roblox FlipBook After Effects Guide](https://www.youtube.com/watch?v=lLrRlUMWX14). [Saved video](../References/Media/lLrRlUMWX14/reference.mp4), [sample sheet](../References/Frames/lLrRlUMWX14/overview.jpg), [native-size engine frame](../References/Frames/lLrRlUMWX14/1080.000.jpg).

## Evidence receipt

Sixteen requested times span 0–1140 seconds of the approximately nineteen-minute video. The 1080-second frame was additionally inspected at native size. These are selected samples, not nineteen minutes of continuous viewing; narration was not reviewed.

The samples begin with a white zigzag path in After Effects, then show an irregular contour, partial strokes, small broken segments and a blue luminous version. Later samples show Roblox Studio. At 1080 seconds the visible property panel identifies ParticleEmitter with Attachment as its parent, while a ColorSequence dialog overlays part of the interface. The frames demonstrate an authoring-to-engine progression and a native particle object in that moment. They do not reveal every export setting or verify all steps between the sampled times.

## Original transfer into an AI-assisted workflow

The most useful separation is path design, temporal reveal, appearance treatment and engine placement. Do not ask AI for a finished glowing lightning screenshot and assume it contains those editable decisions. Start with a path whose endpoints and broad bends communicate the intended direction. Add smaller deviations that preserve that direction. Then choose which portions appear, brighten, split and vanish over time. Glow should support an already readable contour.

This can be authored in any available approved tool capable of producing the required frames. The reference uses After Effects, but the research does not install it or require a new subscription. If using Blender, a procedural texture tool or a simple mathematical generator, state the capabilities actually available and export the same documented frame/alpha contract. A tool substitution must preserve the useful controllable decisions rather than merely approximate the final thumbnail.

Adobe's current [render/export documentation](https://helpx.adobe.com/after-effects/desktop/render-and-export/basics-of-rendering-and-exporting/basics-rendering-exporting.html) distinguishes output channel and alpha choices. Its [alpha/mask guide](https://helpx.adobe.com/after-effects/desktop/work-with-transparency-and-compositing/work-with-alpha-channels-and-masks/alpha-channels-masks-mattes.html) separates transparency from the shape controls that affect it. These support an explicit export contract; the exact source video's settings were not recovered from the selected frames. Consult the [texture-alpha study](../Engine%20and%20Lifecycle/01%20Texture%20alpha%20is%20a%20production%20contract%20not%20a%20glow%20fix.md) before choosing an import interpretation.

## A production exercise with useful controls

Create three original lightning strips from the same main path: a plain contour, a temporally broken contour and a final color/glow treatment. Preserve their framing and duration. Put each through the same in-engine placement test so the comparison isolates appearance rather than different carrier motion. If the final version loses the start/end read, reduce secondary breakup or glow before redesigning the whole path.

The [stable-lightning recipe](../../Design%20Recipes/04%20Lightning%20with%20stable%20connections%20and%20brief%20branches.md) handles connections between actual world endpoints. A flipbook strip is useful when an authored contour is the desired accent; it is less suitable as the sole representation of an arbitrary moving connection that must remain attached at both ends. Pair it with a native Beam only when each layer has a distinct job. The [Beam axes contract](../../Engine%20and%20Lifecycle/02%20Beam%20paths%20need%20attachment%20axes%20and%20texture%20units.md) prevents a convincing image from hiding an incorrect path.

Test the frame sequence at the intended lifetime, then at a slightly faster and slower variant. A dramatic peak in the authoring timeline can vanish between displayed frames at another duration. The [atlas sampling experiment](../Lab/Atlas%20integrity%20and%20temporal%20sampling%20counterexamples.md) demonstrates a bounded version of this failure. It does not establish the exact scheduling of Roblox, so actual playback still decides acceptance.

## Failure analysis and handoff

Check alpha-only output, a neutral background, a dark arena and a bright surface. Look for a rectangular black matte, pale edge contamination, abrupt cell changes and a glow that obscures the contour. Do not assume an additive-looking preview guarantees transparent export. Inspect the decoded asset rather than trusting the file extension. Keep the original editable source alongside the exported atlas and a manifest of cell order, dimensions and timing.

Claude should return the selected reference receipt, an original path rationale, the frame contract and the comparison captures. Identify whether the effect belongs to a hand, a projectile, a target contact or an environmental point. Follow the [event-ownership contract](../../Engine%20and%20Lifecycle/05%20Separate%20effect%20birth%20cancellation%20and%20replay%20authority.md) for interruption and reuse. State clearly when only an offline asset has been checked and when native engine behavior has actually been inspected.

Related: [Expansion index](../INDEX.md) · [Visual index](INDEX.md) · [Failure-driven Claude protocol](../Prompts/Claude%20non-mesh%20failure-driven%20authoring%20protocol.md)
