---
title: Portal opening and collapse use different visual sentences
tags: [research, vfx, visual-study, portal, timing]
date: 2026-10-16
---

# Portal opening and collapse use different visual sentences

Source: [Sirhaian — Sketch 2 Portal WIP 03](https://www.youtube.com/watch?v=KZKT9zOU8Bc). [Existing vault video](../../../References/vfx-reference-hunt-20261014/videos/KZKT9zOU8Bc.mp4), [overview](../References/Frames/KZKT9zOU8Bc/overview.jpg), [opening/closure samples](../References/Frames/KZKT9zOU8Bc/open-close.jpg). The creator's saved description identifies Unity as the authoring engine. Roblox compatibility is therefore an adaptation question.

## Evidence receipt

Sixteen overview and sixteen targeted requests were inspected. The shared 6-second request gives 31 distinct seek targets. No audio or continuous playback review occurred. The samples do not reveal the shaders or the full object hierarchy.

At 1.0–1.4 seconds a luminous marked arc grows around a dim center. At 1.6 a bright central accent crosses the circle, and 1.8 shows a darker interior bounded by a bright rim. During 5.0–5.4 the rim and interior change; at 5.6 the image becomes a blurred luminous ring around darkness, followed by a small dark remnant and sparse fragments at 5.8–6.4. The overview contains later repetitions. These observations support an opening/closure contrast but not exact timing guarantees or a claim of real view-through portal rendering.

## Original design principle

Opening and closing should communicate different events. An opening can establish a boundary, reveal a center and then settle into a persistent state. Closing can withdraw the interior, collapse the boundary and leave a brief residue. Reversing every animation curve mechanically may not preserve the intended read, because the viewer already knows the portal exists during closure. For an original SMASH effect, define the information needed at each stage before choosing the renderer.

Use the [teleport handoff recipe](../Design%20Recipes/05%20Teleport%20handoffs%20and%20honest%20dissolve%20illusions.md) to separate a visual opening from actual movement authority. A decorative aperture does not establish that an actor can pass through it, see another location or become invulnerable. If the approved move includes teleportation, the gameplay system owns the departure and arrival decision; the effect must present that decision without inventing a second destination.

For a non-mesh candidate, consider a boundary assembled from authored arc graphics or curved beams, a restrained interior sprite treatment and short-lived debris-like accents. Each has a planar or compositing limit. A dark center over a scene is not a physically correct hole, and a scrolling image is not an actual view of another room. The [shield/refraction recipe](../Design%20Recipes/02%20Shield%20contact%20and%20refraction-like%20cues.md) is a useful companion for stating these optical limitations honestly.

## Maintain continuity across the handoff

The caster's gesture, the aperture's orientation and the arrival direction should describe one coherent event. A portal that faces one way while the actor exits sideways looks disconnected even if its texture is attractive. Test a plain contour and simple character proxy first. Use the [earlier spatial-magic recipe](../../Design%20Recipes/05%20Spatial%20magic%20with%20an%20open%20center.md) for negative space and the [Abyss camera study](../../Visual%20Studies/02%20Abyss%20Blitz%20and%20the%20camera-background%20test.md) for angle/background comparisons.

When the aperture changes scale, decide whether markings preserve their apparent stroke width or stretch with the whole graphic. Either choice can be intentional, but uncontrolled stretching may make a precise symbol look rubbery. Separate the marked boundary from the inner turbulent treatment so each can have its own timing. A brief central accent should support the opening beat rather than hide a discontinuous actor relocation.

## Failure-driven review

Test interruption before the center appears, during the persistent state and during collapse. The [lifecycle contract](../../Engine%20and%20Lifecycle/05%20Separate%20effect%20birth%20cancellation%20and%20replay%20authority.md) should define which residue survives and which callbacks become invalid. If a paired arrival effect is scheduled, cancellation must not leave an orphan arrival flash. Pool reuse must reset both endpoints and the interior state, not merely hide the rim.

Inspect a side view and a close camera crossing. A planar interior may become a line or intersect the camera. If the effect is only valid from a constrained cinematic angle, document that restriction and keep the gameplay presentation simpler. Do not imply a universal volumetric solution from a face-on reference. The [Beam-axis contract](../../Engine%20and%20Lifecycle/02%20Beam%20paths%20need%20attachment%20axes%20and%20texture%20units.md) matters if curved beam arcs are used.

## Claude assignment

Describe the observed opening and closure separately, then propose an original SMASH adaptation with explicit engine limits. Supply a state diagram, departure/arrival ownership and a layer timeline. Return the worst side-angle capture, cancellation evidence and a reduced variant. Consult the [failure-driven authoring protocol](../Prompts/Claude%20non-mesh%20failure-driven%20authoring%20protocol.md) before claiming completion. A beautiful portal preview is not evidence that teleport gameplay, multiplayer visibility or cleanup works.

Related: [Expansion index](../INDEX.md) · [Visual index](INDEX.md) · [Offline lifecycle experiment](../../Lab/Logical%20timing%20does%20not%20guarantee%20identical%20rendering.md)
