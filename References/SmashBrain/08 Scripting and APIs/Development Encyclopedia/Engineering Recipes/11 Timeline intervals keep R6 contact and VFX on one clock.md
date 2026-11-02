---
title: "11 Timeline intervals keep R6 contact and VFX on one clock"
tags: [research, engineering, roblox, development-encyclopedia]
date: 2026-10-17
status: researched-guidance
implementation: false
---

# 11 Timeline intervals keep R6 contact and VFX on one clock

## Exact equality loses short events

An authored contact cue may lie between two rendered samples. If the code asks whether current time equals the cue timestamp, the event can be missed entirely. Increasing the frame rate does not make equality a reliable event policy. Instead define how a playback interval crosses authored events, and separately define how continuous tracks are sampled. This distinction is essential when an animation, camera, particle burst and sound share a contact.

For SMASH, the goal is readable R6 motion supported by effects. The clock must not become a way to conceal poor poses or footwork. First author the actual support changes and contact in Blender, then export their timing into one reviewed schedule. VFX cannot establish a contact that the rigid limbs do not make. Preserve approved locomotion and keep gameplay consequences under the existing server authority.

## Scheduler evidence

The task-library announcement states that waits and delays resume through engine scheduling after elapsed duration; they are not exact animation-keyframe triggers. RunService documentation provides the frame events used by adapters. These sources support avoiding long chains of independent waits for a scene timeline. They do not prescribe the interval policy below, which is an original small model for cosmetic cue selection.

## Original interval contract

CueWindow collects authored cue IDs in the half-open interval previous less than cue time less than or equal to current. The left boundary is excluded so a cue selected on the previous update is not selected again merely because the next update begins at that same timestamp. The right boundary is included so an exact arrival is recognized. A forward jump can select several cues; their authored list order is preserved by the illustrative module.

The input cue list must be validated by the authoring pipeline: finite nonnegative times, unique IDs where required and deliberate order for simultaneous events. The module is not an untrusted-payload parser and does not sort arbitrary input. A cue at zero requires an explicit start event or a defined initial interval. These are contract choices that must be written down rather than left to an accidental first frame.

## Seeking, late arrival and catch-up

Backward seeking returns no cues in the supplied module. The caller must reset state and decide whether replayed cosmetic cues should fire after a seek. An editor scrubber may suppress audio and bursts while evaluating continuous transforms. A normal replay may intentionally rearm cues. Neither policy should cause server damage to be reapplied. Keep an independent authoritative action ledger for consequences.

Late network arrival creates another choice. If a client receives a scene after several decorative cues have passed, spawning all of them at once can create an unreadable flash and a performance spike. Classify cue importance and expiry. A persistent beam can be reconstructed at its current phase, an old spark can be skipped, and a required stage transition may need a fallback. CueWindow selects crossed IDs; a higher-level policy decides whether each is still useful to display.

## One time source, several outputs

Evaluate root motion, joint poses, camera, source attachments and continuous VFX parameters against the same scene time where they belong to the same authored performance. If a particle layer uses accumulated local frame deltas while the actor uses a synchronized start time, their phase relationship can drift. Document any intentionally independent simulation, such as decorative debris, and prevent it from becoming the source of truth for contact.

Treat time scaling as a composition decision. A brief localized impact accent should not slow the entire forty-five-second sequence by accident. If an authored segment changes playback rate, map all dependent outputs through the same segment-time transform or deliberately specify exceptions. Do not independently stretch the sound, beam release and camera cut until each looks acceptable in isolation; the contact must work as one event.

## R6 diagnostic application

Record the root transform, supporting foot region, target contact marker and relevant cue ID around a known twitch. First inspect the body with effects disabled and a stable camera. If the body is smooth but the flash jumps, inspect attachment sampling and cue catch-up. If both jump at the same time, inspect the exported timeline or ownership handoff. This order prevents adding extra keys or smoothing to compensate for a scheduling defect.

## Acceptance and limitations

Offline tests verify that a forward interval catches a skipped exact timestamp, boundary equality does not repeat a cue, rewind selects nothing and nonfinite times are rejected. They do not establish frame pacing, animation blending, audio timing or server synchronization. Required engine fixtures run the same short phrase at varying frame rates, with an intentional hitch, a late start, a cancellation and a replay.

Inspect complete motion at normal speed and then the known failure interval. Record whether the contact, sound and effect peak remain coherent and whether a catch-up produces unwanted simultaneous bursts. The visual acceptance criteria remain stricter than passing interval arithmetic: the audience must understand the attack, the feet must behave intentionally and the effect must originate where the body actually performs the action. This timing helper is one component of that production discipline.

## Sources evaluated

- [Task scheduler announcement](https://devforum.roblox.com/t/task-library-now-available/1387845/1/)
- [RunService API](https://create.roblox.com/docs/reference/engine/classes/RunService)

Evidence: rendered original DevForum author posts and primary documentation, with scope recorded in [source receipts](Records/source-receipts.json). Original production proposals are not Roblox guarantees. The [offline test log](Records/luau-tests.txt) covers six local modules only; no live-game or engine adapter tests were run.

Pinned local API retrieval: [AnimationTrack](../Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationTrack.md) · [RunService](../Official%20Roblox%20Reference/Documents/reference/engine/classes/RunService.md). Imported source status does not imply runtime verification.

Related: [Engineering index](INDEX.md) · [Profiling an effect burst without hiding its worst frame](04%20Profiling%20an%20effect%20burst%20without%20hiding%20its%20worst%20frame.md) · [Camera leases and recovery when cinematics overlap](06%20Camera%20leases%20and%20recovery%20when%20cinematics%20overlap.md) · [Effect pooling with generation-safe lifetimes](07%20Effect%20pooling%20with%20generation-safe%20lifetimes.md) · [Bounded observability that explains a bad cinematic](09%20Bounded%20observability%20that%20explains%20a%20bad%20cinematic.md) · [Six reusable Luau helpers with explicit adoption limits](12%20Six%20reusable%20Luau%20helpers%20with%20explicit%20adoption%20limits.md) · [INDEX](../../../90%20Research%20Archive/Campaigns/R6%20Animation%20and%20Non-mesh%20VFX%202026-10-17/INDEX.md) · [Atlas integrity and temporal sampling counterexamples](../../../03%20VFX/Non-mesh%20Production/Expansion%2002/Lab/Atlas%20integrity%20and%20temporal%20sampling%20counterexamples.md)
