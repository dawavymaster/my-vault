---
title: "Exercise - preserve a hand silhouette while energy changes ownership"
tags: [research, cinematography, animation, exercise, ai]
date: 2026-10-16
evidence: original-production-exercise
implementation_tested: false
---

# Exercise - preserve a hand silhouette while energy changes ownership

## The question to solve

Can the viewer tell when energy stops belonging to the performer's hand and begins traveling independently? This is an original blocking exercise, prompted by the sampled hand-centered passage in The Hex. Its proposed timing is not a measurement from that film. A common weak result is an attractive ribbon that seems glued to the wrist until it abruptly disappears. Another is a detached object appearing before the releasing gesture, making the hand irrelevant.

## Build the comparison

Use a neutral camera, one performer and one simple arc. Mark four poses: gathering fingers, open palm, release extension, and relaxed recovery. Choose an initial one-second exercise, with release around the middle, purely as a working scale. Keep the silhouette readable against a plain background. Check the thumb gap and the angle between forearm and palm before adding a luminous material. A frontal palm and an edge-on palm communicate differently; use the intended cinematic view as the main test and an offset view to expose accidental overlap.

Author ownership explicitly. Before release, the local arc follows the hand's transform. At release, an independent path begins at the currently evaluated origin. Afterward, a small local remnant may remain while the traveling shape leaves. Never solve the transition by snapping the origin to a convenient world point. Keep a simple visible marker at the release location in the diagnostic render. The final presentation can hide it, but the check must retain it.

Compare three finger timings with the energy path held constant: the finger gesture leads release, coincides with release, or follows release. Preserve the palm's position and orientation at the release instant across all three versions; compare those transforms explicitly before accepting the experiment. Retiming the whole arm would otherwise move the release origin and silently change the world path. Label the variants with exact times. View the sequence at its authored speed before examining stills. A delayed gesture could be an intentional supernatural choice, but the reviewer should be able to describe that choice rather than merely feeling that something is wrong.

## Revision and evidence

If the hand disappears, reduce local coverage before adding camera shake or brightening its outline. If the arc appears to drag the hand, reduce the duration of their shared motion or change the release direction. Record the first frame where the traveler is independently legible and the last frame where the palm is recognizable. These are visual review marks, not damage events.

An AI brief should ask for separate origin-follow and independent-travel phases, editable times, fixed random seed, and a diagnostic origin marker. Require the generated script to expose its transform assumptions. The deliverable is an animatic, parameter file and comparison recording. This exercise remains unexecuted; it does not authorize changes to approved character locomotion or live combat.

## Connections

- [The Hex - graphic magic that follows a readable gesture](../Visual%20studies/The%20Hex%20-%20graphic%20magic%20that%20follows%20a%20readable%20gesture.md)
- [Energy transfer joints and contact sockets](../../../03%20VFX/Cinematic%20Atlas/VFX%20and%20AI/Energy%20transfer%20joints%20and%20contact%20sockets.md)
- [Performance exercise index](INDEX.md)
