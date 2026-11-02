---
title: "Late observers should see the current beat rather than replay history"
tags: [research, cutscenes, cinematic-direction]
date: 2026-10-16
status: researched-design-proposal
implementation: false
---

# Late observers should see the current beat rather than replay history

Related: [Cutscene direction index](INDEX.md)

## Original SMASH production proposal

A spectator or nearby player may encounter an ultimate after it has begun. Replaying every startup cue for that observer can create a confusing mixture of past and present: a charge begins audibly while the final construct is already active, or a camera assumes the opening positions of actors who have moved. Design a current-state presentation for observers instead of treating the cinematic as a video that everyone always starts together.

Describe which information a late observer needs at each phase. They may need the active construct, its current target relation and the remaining release state. They usually do not need every historical whoosh or formation entrance. Separate reconstructable state from one-time accents. This is a proposed presentation model; current networking and actor ownership must be inspected before selecting an implementation.

Keep observer cameras distinct from participant cameras unless the approved design explicitly changes them. A nearby player should not lose control merely because another player's ultimate started. The G-only stun rule does not authorize unrelated spectators to be frozen. An observer can receive coherent effects and audio while retaining normal movement and camera behavior. Any cinematic participant capture needs its own approved scope.

A failure is a late observer seeing the dragon in the final pose while its earlier assembly effects spawn through it. Another is loading an incomplete effect set and implying a damaging phase has already ended. Test entry at several meaningful phases in a future multi-client run, including before release, during the peak and after the authoritative outcome. Compare the entering observer's interpretation with an observer present from the start. Deliver a phase-to-visible-state table, one-time cue list and dependency fallback. Do not call the plan synchronized until actual clients have been compared. A source discussion of interactive animation supports the need to handle state, but it does not establish a ready-made replication protocol for SMASH.

## Production evidence and limits

Blender Studio distinguishes predetermined film choreography from game animation that must accommodate interactive logic. [Animating for Project DogWalk](https://studio.blender.org/blog/animations-for-dogwalk/)

Retrieval scope: Primary article excerpt returned by search; embedded game animation not viewed. The SMASH procedure above is original design synthesis and an unexecuted experiment, not a claim that the source implements or endorses it.

## Connected production decisions

- [A shared beat contract for camera animation audio and VFX](A%20shared%20beat%20contract%20for%20camera%20animation%20audio%20and%20VFX.md) — defines the phase meaning the observer reconstructs.
- [Cancellation must preserve what actually happened in the story](Cancellation%20must%20preserve%20what%20actually%20happened%20in%20the%20story.md) — handles missing dependencies without inventing outcomes.
- [Distant cinematic staging and streamed content](../../Development%20Studies/Cinematography/Distant%20cinematic%20staging%20and%20streamed%20content.md) — accounts for missing streamed content before presenting the current beat to a late observer.
