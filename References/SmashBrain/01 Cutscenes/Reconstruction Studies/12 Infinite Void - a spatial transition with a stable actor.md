---
title: "Infinite Void: a spatial transition with a stable actor"
tags: [cutscenes, r6, production, research]
date: 2026-10-26
status: source-study-and-original-production-guidance
implementation_tested: false
---

# Infinite Void: a spatial transition with a stable actor

## Evidence

[SappVFX, Domain Expansion: Infinite Void Cutscene](https://www.youtube.com/watch?v=cn5cq_f_neI) is a Roblox showcase. [Overview](../Study%20Frames/Session015/cn5cq_f_neI-overview.jpg), [decoded frames](../Study%20Frames/Session015/cn5cq_f_neI-detail.jpg), [video](../Media/Creator%20Showcases%202026-10-26/cn5cq_f_neI.mp4). Twelve overview and sixteen targeted samples were inspected; no continuous playback or audio review occurred.

At 2–3 seconds a yellow block avatar, hair, angular glasses and blue torso dominate the frame. A white background region grows behind the actor by 3.5–4.5; the character remains visible while the background becomes predominantly white. By 8 seconds, purple cloud-like forms and magenta lines replace that field. The camera is wider around 8.5–9.5, showing more of the body. Later overview samples show a second block figure and a large dark circular region with a purple rim. These observations identify a visual sequence, not the implementation of its geometry, textures or post effects.

## Preserve a readable anchor through the transition

The original exercise is to change the surrounding world while keeping one character relationship legible. Choose the actor's head, upper torso or hand as the anchor. During the environment transition, keep that anchor within a deliberately chosen screen region unless the camera move has another clear purpose. If the actor, camera, light, background and effect shape all change independently, the viewer has little basis for understanding what happened. A stable anchor permits the surrounding change to feel larger.

Build the transition in stages. First, show the actor's preparatory intention. Next, establish an advancing region or change of environment. Then reveal the new spatial arrangement. Finally, show a consequence for the other actor or for the available space. Do not start with a full-screen white flash and hope the audience infers the missing preparation. An intense image can bridge two states, but it cannot replace the causal relationship between them.

Keep a plain version of the shot that contains only the actor and a few background depth markers. Match the camera path and the actor's framing in that version. Once those are readable, add the large environment replacement. This prevents texture motion from concealing a camera that unexpectedly jumps or a character that slides across the scene. The goal is a controlled transformation of the view, not simply a growing particle count.

## Proposed nonmesh spatial construction

For a SMASH study, use separate effect families with explicit spatial ownership. Near the actor, a small attachment-based cue can signal initiation. In the surrounding volume, particles at different depths can create drifting material. Beams can describe long directional lines between attachments. A circular visual may be approximated with permitted beam arrangements or particle textures, but the chosen representation must be tested from more than one angle. These are proposed building blocks, not a claim that the source used them.

Assign depth bands and opacity responsibilities. One faint far layer can establish the environment, a middle layer can describe motion and a restrained near layer can create parallax. Avoid filling every band with equally bright opaque cards. A texture that appears circular from the directing camera may become a thin strip from another view; that is acceptable only if the effect's camera contract intentionally permits it. If it must work during free gameplay, judge it from the player viewpoints that actually occur.

A dramatic circular void also needs a clear relationship with the receiver. Place the receiver deliberately relative to the rim and the camera. Decide whether the actor is approaching, suspended, watching or being affected. If the figure is only pasted in front of a decorative circle, the sequence may look impressive but communicate no ability. The receiver's head direction and body lean can provide that explanation even on a rigid R6 rig.

## Control whiteout and cost

Roblox's performance guidance identifies overlapping partial transparency as a rendering cost and warns that particles and frequent emitter changes can contribute to expensive scenes. That supports measuring this kind of effect rather than assuming nonmesh means cheap. [Official performance guidance](https://create.roblox.com/docs/performance-optimization/improve). This research did not profile a live implementation.

Measure the large layers at the worst camera distance, including when the camera is inside them. Make an effect-disabled baseline, then add the far, middle and near layers separately. Compare frame time and visual meaning. If removing a layer changes cost but does not change the intended read, it is a strong reduction candidate. Preserve the signature shape and the actor's silhouette before preserving a uniform particle density. Use a reduced-effects variant that retains direction and timing.

## Claude assignment

Author an eight-second isolated transition with one initiator, one receiver, a clear preparatory pose and three effect phases. Deliver body-only, depth-marker and final-effect previews from the directing view and an offset diagnostic view. Name which objects own the effects, which effects remain in world space, and what happens on interruption or replay. Do not modify live map loading or combat state to stage the exercise. The current owner map policy keeps only Metropolis always loaded and loads other maps when needed; a visual study does not override that decision.

Related: [Frigid Rush phases](03%20Frigid%20Rush%20-%20contact%20and%20effect%20phases.md), [aerial camera ownership](10%20Black%20Meteorite%20-%20aerial%20scale%20and%20camera%20ownership.md), [VFX](../../03%20VFX/INDEX.md).
