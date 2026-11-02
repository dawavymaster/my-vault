---
title: A charge aura that preserves the fighter
date: 2026-10-16
tags: [vfx, non-mesh, aura, goku, charge, production-recipe]
status: original-prototype-specification
implementation: false
---

# A charge aura that preserves the fighter

## Source boundary and intended result

Riot's portfolio guidance names shape, value, color and timing, with gameplay information as the primary read. This original recipe applies that hierarchy to a Goku charge; it does not copy a Riot effect. [Riot VFX portfolio guidance](https://www.riotgames.com/en/portfolio-and-reel-suggestions). Goku's local note describes a white-to-gold aura in the current cinematic. That identity is useful context; this document has not inspected the current live effect or approved a replacement.

The prototype uses world-space particles, beams and trails with transparent primitive carriers. It imports no visible custom mesh and changes no rig, moveset, transformation, damage or control duration. Its goal is a gathering power field through which the player's stance, head and hands remain readable. A larger oval around the character is not automatically a better aura.

## Layer plan

| Layer and job | Carrier and space | Orientation and phase |
| --- | --- | --- |
| Rising perimeter: establish the body-sized field | Hidden volume carrier around the stance | Mostly upward travel, with soft particle faces; begins during preparation. |
| Inward gathering: show charge direction | Sparse emitters distributed outside the hands | Paths converge toward the declared focus; ends before release. |
| Focus glow: identify stored power | Hand or torso attachment matching the animation | Compact camera-facing accent; grows in importance rather than covering the whole body. |
| Ascending ribbons: connect floor and upper aura | A few attachment-driven beams or trails in actual depth | Curved rising paths with staggered starts; remain subordinate to the pose. |
| Release fringe: show energy leaving | Birth at the charge focus, then world space | Outward accents at commitment; distinct from the inward preparation. |
| Dissipation: reveal the recovered stance | Sparse residual particles | Fades and separates after release; no continuous opaque shell. |

## Design the negative space

Reserve a clear region around the face and around the line between the hands and their target. Distribute the perimeter in depth rather than placing every element on one screen-facing plane. Roblox's emission-shape documentation distinguishes volume and surface births and notes parent requirements for some shapes. Use a suitable BasePart carrier for a volumetric emitter distribution; this produces a spatial distribution of surfaces, not physically volumetric rendering. [Particle emission shapes](https://create.roblox.com/docs/effects/particle-emitters).

Test three densities using the same camera and body pose. Judge whether the field still reads when the decorative layers are removed. If only the densest version communicates power, examine the main shape and timing before adding more particles. Make the field's upper and lower regions different: the base can gather and the upper region can stretch or shed. A perfectly uniform cylinder tends to read as an elevator enclosure rather than energy responding to a fighter.

Use a small number of recognizable curved paths for ribbons. Their motion can be offset in phase, but all should share a dominant direction. Do not randomize their endpoints every frame. A deterministic envelope lets the author compare revisions; bounded variation can be added after the main shape works. Keep the focus glow visually separate from the perimeter so the audience knows where the next action originates.

## Give the charge a measurable visual progression

Define a normalized charge phase independent of the render frame count. Early charge establishes direction. Middle charge strengthens coherence and contrast. Late charge compresses attention toward the source. Release reverses or redirects the relevant flow and clears the line of action. These are visual proposals inside the approved move duration, not permission to hold the player longer. Show the timing with a simple graph and actual previews rather than describing every stage as “intense.”

For AI authoring, request named envelopes for perimeter height, focus size, ribbon width and emission activity. Ask for two deliberately different styles using the same timing: one calm and concentrated, another turbulent but directed. Compare the normal-speed results against a selected reference. If the textures are generated, inspect repeated motifs, inconsistent contour motion and atlas borders. Preserve editable parameters and the exact revision used in the preview.

## Failures, reduced tier and prompt

Reject an aura that hides the support pose, appears detached below the feet, or keeps gathering inward after the beam has already fired. Check the inside view as well as the hero shot: a field that looks attractive from outside may cover the screen from the character's camera. Check movement and cancellation, because a source-relative field and detached residue need different cleanup behavior.

The reduced tier retains focus, dominant rise and release cue while dropping extra ribbons and fine motes. It must still communicate charge versus release. The recipe does not specify an allegedly safe universal particle count; profile the actual overlap and screen coverage.

Claude prompt: “Create a Goku-compatible charge whose strongest read is the fighter gathering power. Preserve face, hands and stance. Author source, perimeter and release as separately controlled non-mesh layers. Show two styles with identical phase timing, a low-density variant, an inside-camera view and a cancellation. Explain each layer's job and report unverified engine behavior.”

Related: [Recipe index](INDEX.md), [Beam attack](03%20A%20directed%20beam%20with%20source%20travel%20and%20contact.md), [Spatial magic](05%20Spatial%20magic%20with%20an%20open%20center.md), [Goku](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Goku.md).
