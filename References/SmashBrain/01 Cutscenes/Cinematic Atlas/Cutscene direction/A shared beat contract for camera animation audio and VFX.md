---
title: "A shared beat contract for camera animation audio and VFX"
tags: [research, cutscenes, cinematic-direction]
date: 2026-10-16
status: researched-design-proposal
implementation: false
---

# A shared beat contract for camera animation audio and VFX

Related: [Cutscene direction index](INDEX.md)

## Original SMASH production proposal

A cinematic assembled from separately polished departments can still feel weak if each department interprets “impact” differently. The animation may reach contact while the camera is still moving into position, the sound may emphasize a later flash and the effect may peak before the receiver reacts. Establish a shared beat contract that defines the significant events before refining each track.

For each event, record its meaning, owner, required participants and visible evidence. Distinguish preparation, commitment, contact, accepted result, release and recovery. These terms should not all map to one timestamp by default. A contact animation can be authored in advance, but the game still owns whether a gameplay outcome is accepted. Presentation tracks should respond to the appropriate state rather than inventing authority because a marker fired.

Give each department a useful relative relationship. The camera must establish the contact region before the strike arrives. The effect may begin with preparation but should not announce a confirmed hit early. Audio can support a whoosh separately from the impact transient. Supporting actors should not introduce a new attention demand during the most important contact. Record any intentional lead or lag as a design choice, not an unexplained offset.

A failure is fixing synchronization by moving the damage event to whichever visual looks best, potentially changing gameplay. Another is adding independent delayed callbacks that survive cancellation. Test a stripped-down timeline with labeled events and diagnostic colors before full assets. Review actual playback at varied frame rates when implementation is authorized, and record which track disagrees first. Deliver the beat table, track ownership map and cancellation dependencies. The table should remain versioned with the animation and shot data so later revisions cannot silently invalidate it. This note proposes the contract; it does not claim current Studio scripts use markers, share a clock correctly or have passed interruption tests.

## Production evidence and limits

Roblox documents named animation markers and GetMarkerReachedSignal for responding to authored timeline events. [Roblox — Animation events](https://create.roblox.com/docs/animation/events)

Retrieval scope: Current official page text read, including marker creation/detection and parameters. The SMASH procedure above is original design synthesis and an unexecuted experiment, not a claim that the source implements or endorses it.

## Connected production decisions

- [Battery charging as visible causality rather than a pause](Battery%20charging%20as%20visible%20causality%20rather%20than%20a%20pause.md) — uses the contract for battery connection and release.
- [Diagnose cue offsets by finding the first disagreement](Diagnose%20cue%20offsets%20by%20finding%20the%20first%20disagreement.md) — diagnoses discrepancies between the tracks.
- [Sampling camera motion from time instead of frame count](../../Development%20Studies/Cinematography/Sampling%20camera%20motion%20from%20time%20instead%20of%20frame%20count.md) — gives synchronized tracks a common time reference instead of separate frame counters.
