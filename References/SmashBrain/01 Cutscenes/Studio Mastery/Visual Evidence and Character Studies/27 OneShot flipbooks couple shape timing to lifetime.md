---
title: OneShot flipbooks couple shape timing to lifetime
tags: [vfx, flipbook, timing, animation, diagnostic]
date: 2026-10-25
---
# OneShot flipbooks couple shape timing to lifetime

## Verified API distinction

The official ParticleEmitter source documentation says OneShot plays the sequence across the particle's lifetime and ignores FlipbookFramerate. FlipbookBlendFrames selects crossfading versus instantaneous image changes. TimeScale controls simulation speed from normal speed to frozen. [Primary API source](https://github.com/Roblox/creator-docs/blob/847353f21e313cde42352ea873a809ce49340c0e/content/en-us/reference/engine/classes/ParticleEmitter.yaml). This is documentation evidence, not a tested claim about the installed Studio build or Forge preview.

## Why a tail adjustment can move the perceived impact

Suppose an authored sequence begins with a small bright onset, reaches its contact shape early, and spends most of its cells becoming smoke. If the whole OneShot sequence is stretched by increasing lifetime, the onset-to-contact interval stretches too. An animator trying to lengthen only the smoke can accidentally delay the visually strongest event. The combat marker did not move, but the viewer's perceived contact may have moved.

As a simple conceptual example, a feature located one quarter of the way through a sequence reaches that normalized phase at0.1 seconds for a0.4-second life and0.2 seconds for a0.8-second life. This is normalized timing arithmetic, not a measured renderer frame index or cadence. Frame presentation, endpoint conventions and quality settings require an actual preview. Do not infer that the example guarantees a particular number of displayed frames per second.

Randomizing lifetime can therefore randomize the timing of important visual phases. Random start positions can also be inappropriate for a chronological burst. These are proposed design concerns to inspect, not a prohibition on variation. Background smoke, drifting sparks and a primary hit cue have different tolerances. A useful effect brief states which timing relationships are fixed and which are allowed to vary.

## Separate the clock owners

Maintain a short timing table: animation contact marker, emission request, configured delay, particle lifetime, flipbook mode, simulation time scale and cleanup condition. Identify which values are authored in Eclipse, configured on the emitter, controlled by Forge or applied by runtime code. This prevents an assistant from trying to repair a delayed particle by shifting the entire character performance.

If only the atmosphere should linger, consider a distinct tail layer with its own lifetime rather than stretching the primary impact texture. That is an original construction proposal, not a requirement to split every effect into many emitters. The additional layer must justify its cost and remain subordinate to the action. A larger system is not automatically better directed.

## Crossfading is a style decision

An instantaneous shape change can preserve a crisp impact drawing. Crossfading can soften discontinuities, but it can also show two competing silhouettes during a transition. Inspect the result against both dark and bright backgrounds. Do not select blending solely because the brief says smooth; anime timing often depends on sharp shape changes with carefully controlled exposure.

Use the [official atlas study](28%20Study%20a%20flipbook%20as%20shape%20light%20and%20alpha.md) as a question generator. Its bright phase and broad smoke phase occupy different portions of the image sequence. That visual distinction is useful even before a runtime timing test. It does not establish the original author's intended seconds per cell.

## Proposed acceptance exercise

Preview a single isolated burst with fixed parameters and mark the observed onset, strongest contact impression and last visible tail. Change only lifetime, then compare those three events. Repeat with the intended blending choice and camera cut. Finally restore the final configuration and confirm the animation's contact is still readable without the effect.

Record actual preview evidence separately from this plan. The current campaign did not emit this flipbook in Studio, listen to its sound or test a synchronized ability. The practical lesson is to ask which clock caused the mismatch before shifting keys or adding more brightness.

Related: [Atlas analysis](28%20Study%20a%20flipbook%20as%20shape%20light%20and%20alpha.md), [Forge clocks](29%20Trace%20Forge%20particle%20clocks%20before%20changing%20the%20animation.md), [Directed energy exercise](24%20Direct%20a%20twelve-second%20R6%20energy%20study%20from%20evidence.md).
