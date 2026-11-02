---
title: Shield contact and refraction-like cues
tags: [research, vfx, non-mesh, shield, readability, production-recipe]
date: 2026-10-16
status: researched-production-proposal
implementation: false
evidence: primary-source-text-reviewed
---

# Shield contact and refraction-like cues

## State exactly what the shield must communicate

An effective shield study answers three questions: where is its boundary, where did something strike it, and is it still protecting its owner? Those are separate visual messages. A perfectly round glowing bubble can fail all three if its brightness hides the defender and every impact lights the entire surface. Use Green Lantern's construct language or Doctor Strange's geometric magic as existing character contexts, but do not replace either approved cinematic. The exercise is a new isolated appearance proposal, with current gameplay authority preserved.

Tyunev Vadim's Arcane-inspired shield project explicitly connects the effort of maintaining a shield to the character's performance. Its written breakdown describes animated texture parameters, sphere-flow experiments and repeated timing adjustment. This is a creator's account of an Unreal project with a different rig and renderer. It supports coordinating defensive acting and effect timing, not importing a shader recipe into Roblox. Only its written explanation was reviewed here; no video, screenshot or rig was inspected. [Creator shield breakdown](https://tyunev_vadim.artstation.com/projects/BXAwar).

## A non-mesh boundary with honest limitations

The proposed boundary uses a few curved native Beams, sparse particles and prepared original symbol artwork. It does not refract the rendered background. Moving highlights, layered contours and displaced accent paths may suggest an energetic or glassy boundary, but label them refraction-like cues. Do not call a UV distortion inside a texture screen-space refraction. Do not promise a custom material graph, depth fade or scene-color sampling merely because an Unreal breakdown uses those terms.

No new visible custom mesh is imported for this prototype. Transparent primitive supports hold attachments and planar graphics. A sparse curved scaffold is not a continuous collision surface or a genuinely volumetric shield. The actual defense remains the existing approved game logic. If the required silhouette is a solid construct viewed freely from every side, this study may prove inadequate; record that finding instead of quietly substituting a mesh and still claiming a non-mesh solution.

| Layer and job | Carrier and coordinate space | Orientation | Phase and failure |
|---|---|---|---|
| Boundary contour | Curved Beams on a small defender-relative scaffold | Attachment axes follow the intended local shell | Establish before defense read; check gaps and flat rear angles |
| Surface activity | Sparse particles or short moving beam accents | Tangent-like paths arranged explicitly around the scaffold | Low-energy sustain; random jitter must not resemble damage |
| Contact dent cue | Local short arcs around a confirmed cosmetic contact pose | Normal and tangents derived from the designated boundary | Impact pulse; do not light unrelated regions simultaneously |
| Returning ripple | Sequential short arcs with increasing distance from contact | Travel over the proposed scaffold, not through the defender | After impact; obvious world-space jumps break continuity |
| Strain accent | Narrow brightening near the supporting hand or focal symbol | Uses the same stable source transform as the pose | Only at selected stress beats; constant flicker reads as a bug |
| Release fragments | Brief detached particles from selected boundary points | Outward or inward according to release intent | Recovery; must not look like a damaging explosion without one |

## Make contact local before making it spectacular

Start with one incoming line and a visible contact marker in a disposable study. Define the shield's intended boundary mathematically or through a small set of authored anchors. The cosmetic hit location comes from the approved contact event or a deliberate test fixture, not from guessing the closest bright pixel. Orient the first response around that location. Establish a visible sequence: contact accent, adjacent spread, reduced residual motion, stable sustain again. This gives the viewer evidence that the surface received energy.

Avoid an instantaneous uniform scale pulse for every hit. Uniform scaling moves every boundary point, so even the far side appears to respond before the local impact has meaning. It can be a deliberate major-failure beat, but weakens small defensive contacts. A more specific proposal keeps most anchors stable while a few nearby arcs compress or brighten. The motion need not simulate elasticity; it must remain spatially consistent enough for the audience to understand cause and effect.

Bind defensive performance to the same authored beat sheet. On rigid R6, show effort through whole-arm placement, torso lean, head attention and a credible support leg. There are no elbow or knee joints to bend. A local shield ripple should not arrive well before the arm takes weight unless the story deliberately gives the shield independent action. Body motion must retain its approved root/footwork authority. This research does not authorize adding a new defensive idle or replacing locomotion.

Choose one shape identity. Green Lantern can use restrained green construct traces; Doctor Strange can use ordered orange geometric motifs. Do not add all motifs to both. The incoming impact may temporarily change value and shape, but should not erase the owner's identity with a white disc. If a decorative symbol resembles an actionable UI reticle, relocate or redesign it within the effect instead of changing Theme089 or Inked Steel.

## AI authoring and reference acceptance

Ask Claude to author a boundary graph with named anchors, contact neighborhoods and phase envelopes. Require explicit local-to-world conversion points. A spreadsheet or JSON preview can validate anchor adjacency and envelope continuity, but cannot verify transparent sorting or perceived depth. The visual proof must come from the actual renderer in a later authorized prototype. A clean mathematical hemisphere is not evidence that the beam arrangement looks spherical.

Texture creation should begin with a monochrome boundary accent and a small symbol family, not a finished cinematic still. Each graphic needs padding, an intentional transparent edge, a stable pivot and provenance. If AI generates several alternatives, compare their silhouette at actual gameplay size before building an atlas. Tiny ornate runes often disappear while their glow remains, turning carefully prompted detail into generic luminous noise. Generated art is not automatically approved for reuse, upload or production rights.

Test outside, inside, edge-on and behind the defender. Observe the same contact against pale and dark backgrounds. Temporarily remove bloom and secondary accents to see whether the boundary itself exists. Do not use camera shake to hide surface intersections. At a near-camera angle, a thin contour can cover much more screen than expected; its projected width matters more than its world-size label.

## Failure handling and lower tier

A reduced tier keeps the boundary's critical portion and one local contact response. Remove wandering ornaments and secondary echoes before removing the only indicator of where protection begins. If the full shell is mostly decorative, a compact hand-side contour may be clearer and cheaper, but only if it still matches the approved gameplay message. Do not shrink the perceived protected area below the actual protected area without documenting the resulting ambiguity.

Review cancellation during establishment, sustain, local impact and release. An old impact callback must not brighten a shield assigned to a new cast. A destroyed source must not leave orphaned arcs around the former defender position. Separate a routine timeout from a dramatic break: their animation, audio and perceived gameplay meaning should differ. No audio review or implementation has been performed in this research.

## Claude construction prompt

“Inspect a relevant defensive-performance reference and a shield breakdown, record exact viewing evidence, then build an isolated non-mesh shield appearance study. Return named anchors, local-contact mapping, phase envelopes and original textures with provenance. Explicitly label every refraction-like cue as an illusion unless real background displacement is demonstrated. Show inside, outside and edge-on playback, plus the same impact with secondary layers removed. Reject uniform flashing, hidden defenders, detached contact, misleading protected range and stale-cast residue. Preserve the approved hero, UI, locomotion and gameplay authority. Explain the angle or solid-surface requirement this representation cannot satisfy.”

## Related

- [Green Lantern](../../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Green%20Lantern.md) — construct identity, without changing the current finale.
- [Doctor Strange](../../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Doctor%20Strange.md) — geometric identity and gesture.
- [Spatial magic recipe](../../Design%20Recipes/05%20Spatial%20magic%20with%20an%20open%20center.md) — clear centers and ordered motifs.
- [Beam axes](../../Engine%20and%20Lifecycle/02%20Beam%20paths%20need%20attachment%20axes%20and%20texture%20units.md) — scaffold path construction.
- [Cancellation authority](../../Engine%20and%20Lifecycle/05%20Separate%20effect%20birth%20cancellation%20and%20replay%20authority.md) — stale contact callbacks.
- [Abyss camera-background study](../../Visual%20Studies/02%20Abyss%20Blitz%20and%20the%20camera-background%20test.md) — contrast and weak-angle checks.
- [Water and frost](01%20Water%20momentum%20and%20frost%20deposition.md) — contact-specific material response.
- [Teleport boundaries](05%20Teleport%20handoffs%20and%20honest%20dissolve%20illusions.md) — visibility and transition ownership.
