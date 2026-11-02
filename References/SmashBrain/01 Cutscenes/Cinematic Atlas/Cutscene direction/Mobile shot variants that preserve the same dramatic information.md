---
title: "Mobile shot variants that preserve the same dramatic information"
tags: [research, cutscenes, cinematic-direction]
date: 2026-10-16
status: researched-design-proposal
implementation: false
---

# Mobile shot variants that preserve the same dramatic information

Related: [Cutscene direction index](INDEX.md)

## Original SMASH production proposal

A cinematic designed for a wide monitor can lose its essential action on a narrower viewport even when no model clips. The problem is often information placement: the hero commands on one edge while the consequence occurs on the other. A mobile variant should preserve the same dramatic information and timing, not simply zoom out until everything becomes too small to read.

Identify the indispensable elements of each shot. Mark the acting hand, target relation, construct silhouette, text if any and the next movement direction. Determine which elements must be visible together and which can be revealed sequentially. A narrower composition may need a different actor arrangement, a slightly different camera relation or a motivated cut, but it should not hide a warning or suggest a different outcome.

Keep variant changes bounded and explicit. The base animation can remain shared while the camera chooses a safer framing, provided that the resulting perspective still supports contact and scale. If a variant requires different staging, document the participant and environment dependencies rather than silently moving actors. Preserve approved UI placement and letterbox/subtitle requirements; the cinematic should not solve framing by redesigning the HUD or covering essential controls after return.

A failure is a “safe” wide shot in which every character fits but the decisive gesture becomes unreadable. Another is a mobile crop that reveals an unfinished edge the desktop frame never showed. Test side-by-side captures at actual supported viewport shapes with the same event time. Ask what the viewer believes happened, not merely whether all objects are inside the screen. Deliver a shot equivalence sheet: required information, desktop solution, mobile solution and unresolved compromises. Include target disappearance and normal return in the comparison. This is an authored planning exercise; no viewport simulation or device playback has been performed here, and a desktop preview cannot certify mobile performance or readability.

## Production evidence and limits

The Wing It lighting article describes pre-lighting blocked animation, obtaining paintover feedback and refining exposed parameters. [Lighting — From Concept to Render](https://studio.blender.org/blog/wing-it-from-concept-to-render/)

Retrieval scope: Primary Wing It shot 020_0040_A article text returned by search; no production file or video opened. The SMASH procedure above is original design synthesis and an unexecuted experiment, not a claim that the source implements or endorses it.

## Connected production decisions

- [An attention schedule for three or more active characters](An%20attention%20schedule%20for%20three%20or%20more%20active%20characters.md) — sets the attention hierarchy when several actors compete.
- [A readable value window inside dense energy spectacle](A%20readable%20value%20window%20inside%20dense%20energy%20spectacle.md) — preserves the protected value region in narrower frames.
- [Action-safe framing across viewport shapes](../../Development%20Studies/Cinematography/Action-safe%20framing%20across%20viewport%20shapes.md) — tests the same dramatic information against different viewport shapes.
