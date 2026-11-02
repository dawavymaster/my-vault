---
title: "Diagnose cue offsets by finding the first disagreement"
tags: [research, cutscenes, cinematic-direction]
date: 2026-10-16
status: researched-design-proposal
implementation: false
---

# Diagnose cue offsets by finding the first disagreement

Related: [Cutscene direction index](INDEX.md)

## Original SMASH production proposal

When a cinematic feels late, moving every cue earlier may conceal the symptom while damaging correct relationships. Find the first disagreement between the intended beat contract and observed playback. The issue may be animation sampling, an effect's internal buildup, a camera arriving after contact, audio loading or a stale callback. These causes require different corrections and should not be collapsed into a single “lag” label.

Choose one short interval around the failed beat. Record the authored event time, the first visible change in each track and the moment the viewer can recognize its meaning. An effect may start on time but become readable too late because its opacity or size ramps slowly. A sound may begin correctly while its strongest transient occurs later in the asset. Distinguish start time from perceptual emphasis before shifting the event itself.

Compare a minimal diagnostic version with the final presentation. Replace complex effects with a simple marker, use the base camera without shake and isolate the relevant sound if listening is available. If the minimal version aligns but the complete one does not, investigate the presentation assets. If both disagree, inspect the shared clock, event wiring and ownership. Keep network outcome timing separate from local visual polish.

A failure is retiming an animation to compensate for one slow effect, then discovering that all other contacts are now wrong. Another is a repeated cast whose old callback fires during the new cast. Test normal completion, cancellation immediately before the event and rapid reactivation. Record actual timestamps only from captured evidence; do not infer precise milliseconds from a still or a written note. Deliver a discrepancy table with expected event, observed event, first divergence and narrow correction. Preserve accepted gameplay outcomes and G-only control rules. A successful static timeline review is not a runtime pass, and a single favorable playback is not proof that interruption or low-frame-rate behavior is correct.

## Production evidence and limits

Roblox documents named animation markers and GetMarkerReachedSignal for responding to authored timeline events. [Roblox — Animation events](https://create.roblox.com/docs/animation/events)

Retrieval scope: Current official page text read, including marker creation/detection and parameters. The SMASH procedure above is original design synthesis and an unexecuted experiment, not a claim that the source implements or endorses it.

## Connected production decisions

- [A shared beat contract for camera animation audio and VFX](A%20shared%20beat%20contract%20for%20camera%20animation%20audio%20and%20VFX.md) — defines the expected event relationships.
- [Compose the impact in screen space before adding shock](Compose%20the%20impact%20in%20screen%20space%20before%20adding%20shock.md) — separates perceptual impact from mere effect startup.
- [Sampling camera motion from time instead of frame count](../../Development%20Studies/Cinematography/Sampling%20camera%20motion%20from%20time%20instead%20of%20frame%20count.md) — distinguishes timing drift from the intentional offsets recorded in the beat table.
