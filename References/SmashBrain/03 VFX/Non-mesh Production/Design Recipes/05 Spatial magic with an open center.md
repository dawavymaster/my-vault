---
title: Spatial magic with an open center
date: 2026-10-16
tags: [vfx, non-mesh, magic, doctor-strange, production-recipe]
status: original-prototype-specification
implementation: false
---

# Spatial magic with an open center

## Source boundary and intended result

Marie Guffroy describes her Unity smoke portal as a Houdini-derived flipbook accompanied by smoke puffs. Its six-way lighting is a Unity feature, not evidence of equivalent Roblox functionality. Only the creator's page text was inspected in this subtask. [Creator's portal breakdown](https://nholl.artstation.com/projects/WB0YvD). Riot's Spirit Blossom article also demonstrates developing an identity from chosen shapes, colors and textures; it is visual-design evidence, not a Roblox magic recipe. [Spirit Blossom design process](https://www.riotgames.com/en/news/complementary-visual-design-in-spirit-blossom).

The original prototype is a Doctor Strange-compatible spatial aperture or casting frame. It uses beam arcs, particles and trails with no imported visible custom mesh. Its center remains open so the performer or target is readable. It does not implement teleportation, a remote-world view, collision, shielding or new binding mechanics. A luminous ring is not a functioning portal system. Those behaviors require separate authorization and engineering.

## Layer plan

| Layer and job | Carrier and space | Orientation and phase |
| --- | --- | --- |
| Primary perimeter: establish the aperture | Ordered attachments around a defined plane | Curved beam spans in that plane; grows in a deliberate drawing direction. |
| Secondary arc: give depth and asymmetry | A smaller or offset ring in nearby real space | Different arc coverage and phase; never an equal duplicate at every angle. |
| Tangential sparks: show active energy | Small carriers following or distributed along the perimeter | Directional particles leave tangentially and then dissipate. |
| Interior wisps: suggest a boundary without blocking it | Sparse births near the inner edge | Soft particles with restrained opacity; center remains mostly clear. |
| Hand-to-frame connection: explain the caster's action | Actual hand attachment and selected perimeter point | Brief beam or trail during formation, then cleared. |
| Closing fragments: give the ending intent | Perimeter births in world space | Edges break up and clear along the chosen closing progression. |

## Build a plane that belongs in the world

Define the aperture's local center and two in-plane axes. Generate perimeter points in that basis, then place the actual attachments in space. This avoids treating the ring as an image permanently facing the camera. Divide the perimeter into a modest number of curved spans whose tangent directions agree. The visual author should inspect continuity where spans meet rather than assume a mathematical circle automatically looks seamless.

Roblox beams use cubic curves controlled by endpoint orientation and curve sizes. This makes curved spatial marks possible without importing a ring mesh. [Beam curvature](https://create.roblox.com/docs/effects/beams). The surface orientation still matters: a ring viewed edge-on can lose width or reveal its sheet construction. Test this explicitly. Do not describe the result as a solid torus unless solid geometry actually exists.

Give the perimeter a clear opening order. Activate contiguous arcs or animate a designated drawing front; do not randomly blink unrelated segments because the word “magic” permits anything. Let tangential sparks reinforce the front, then reduce them when the frame is established. During closing, choose whether the ring retracts, breaks into departing fragments or dims in a coordinated progression. Each option implies a different performance and should be compared at normal speed.

The existing project brief prohibits text, letters, logos and numbers in effect textures. Use original abstract geometric marks and irregular energy strokes rather than generated pseudo-writing. Avoid asking an image model for dense illegible runes and treating the gibberish as detail. The color palette can use Strange's documented warm identity, but hierarchy should come from value, scale and timing rather than making every mark maximally bright.

## AI authoring and evidence

Ask the AI to produce an editable graph of arc points, tangent directions, phase offsets and layer envelopes. A graphic texture can be authored separately from that graph, with its provenance recorded. Do not download a creator's portal atlas and assume publication rights. The procedural assembly should make it possible to change ring size and orientation without repainting every asset.

Review front, side, oblique and inside views with a visible character crossing behind the frame. If the frame hides the action, reduce the competing interior layers. If it reads as a flat sticker, inspect actual depth separation and edge behavior rather than merely adding more glow. A portal-like preview does not prove the center shows another world or that the effect occludes correctly against every scene object.

## Failures, reduced tier and prompt

Reject gaps at beam joins, sparks that travel inward when the opening gesture moves outward, an unintended camera-facing rotation, or a closing phase that leaves floating fragments indefinitely. The reduced tier keeps one readable perimeter and the hand connection during formation, then a restrained closure. Remove secondary marks and interior wisps first.

Claude prompt: “Build an open-center Strange casting frame from world-space beam arcs and particles. Supply its plane basis, editable arc graph and opening/closing envelopes. Use original abstract marks without text. Show side and crossing-character views, and identify the surface illusion's limits. Do not claim a working portal, shield or control ability from a visual prototype.”

Related: [Recipe index](INDEX.md), [Charge aura](02%20A%20charge%20aura%20that%20preserves%20the%20fighter.md), [Directed beam](03%20A%20directed%20beam%20with%20source%20travel%20and%20contact.md), [Doctor Strange](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Doctor%20Strange.md).
