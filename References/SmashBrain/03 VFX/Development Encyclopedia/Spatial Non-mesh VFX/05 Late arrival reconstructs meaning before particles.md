---
title: "Late arrival reconstructs meaning before particles"
date: 2026-10-17
tags: [vfx, non-mesh, replay, networking, research]
status: researched-proposal
implementation: false
---

# Late arrival reconstructs meaning before particles

## Current evidence and the missing guarantee

In an October 2026 [feature request](https://devforum.roblox.com/t/allow-simulating-particleemitters-to-a-specific-time/4923758), animation-tool creator Neuroticxs reports restricted access to `FastForward` and describes an approximate custom simulation that still cannot reproduce native random rolls. This is a firsthand limitation report and a request, not an announced capability. The official [ParticleEmitter API](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/ParticleEmitter.yaml) documents `TimeScale` from zero through one, with zero freezing the effect. That is not arbitrary seeking, reverse playback, or an exposed deterministic particle seed.

The original protocol below reconstructs the semantic stage of an effect when an observer receives information late. It does not promise pixel-identical particles. No networked implementation, plugin simulation, or replay was tested for this note. The distinction is important for Claude: a plausible-looking replay is not sufficient evidence that authoritative timing and visible contact agree.

## Classify the event before deciding to replay it

Divide effects into instantaneous punctuation, sustained state, traveling state, and residue. An impact flash that ended before arrival may be best omitted. A sustained charge should show its current phase. A projectile needs its currently relevant pose and remaining path. Residual smoke may be optional if it conveys no ongoing threat. This classification avoids the common mistake of playing every effect from the beginning whenever its packet arrives.

Each approved event descriptor should identify its visual template revision, event identity, authoritative start time or equivalent synchronized timing basis, phase durations, relevant spatial anchors, and termination state. These are proposed application fields, not mandatory Roblox network APIs. Validate the descriptor through the existing gameplay authority. Cosmetic reconstruction must not create damage, extend an active window, or introduce stun or knockdown outside the G-only rule.

Calculate the event's age using the chosen time basis, then map that age to a semantic phase. Reject nonsensical negative or excessively stale values according to an explicit policy. Do not compensate for a clock problem by emitting a larger burst. If the event is already irrelevant to the observer, dropping decoration can be more truthful than showing a dramatic late hit that suggests current danger.

## Design late-arrival representations deliberately

For a charge received during its hold phase, instantiate the hold representation with a restrained settling transition. Do not replay the full anticipation burst. For a beam already active, show the current source-to-contact relationship and remaining active duration. For an expired attack with meaningful residue, show a simplified aged residue only if the design supports it. If no suitable aged representation exists, record the limitation and omit it rather than claiming an exact reconstruction.

A late-arrival representation is not automatically the low-detail representation. The former solves missing history; the latter solves limited visual or compute budget. They may share layers, but keep the policies distinct. A low-detail beam still needs a correct current contact point, while a late beam may need to omit its initial launch pulse regardless of detail level.

When native particles cannot be advanced to a requested age through supported runtime capabilities, use authored phase variants, fresh residual accents, or a separately implemented deterministic cosmetic system whose limits are documented. Do not write fictional methods such as `SeekParticles` into a production recipe and hope a plugin supplies them. Adapter-specific features require a verified installed version and a demonstrated runtime path.

## Replay needs more than the event's start record

A replay of an effect attached to a moving hand requires the hand or anchor trajectory, not just its initial position. A replay of a beam hitting a moving target requires the relevant contact history or a defined approximation. If only start and end poses were recorded, interpolation may be acceptable for a cinematic preview, but it must be labeled as reconstructed motion. It does not prove that the original contact traveled along that interpolated path.

Separate timeline scrubbing from ordinary playback. Scrubbing backward invalidates future residue, queued bursts, and trail history. A practical authoring tool can rebuild from a checkpoint or show a schematic phase preview, but should clearly display when it is approximating particles. An assistant should not use that approximate preview as the sole acceptance evidence for a final native effect.

Event revisions matter. If an old replay points to a template that has since changed its timing or texture layout, it may render a different effect. Store the revision and define whether replay uses the historical template or a compatibility approximation. Do not silently substitute the newest effect and label the result an exact historical capture.

## Verification matrix

Inject arrival at the beginning, middle, and end of every semantic phase. Include duplicates, cancellation before arrival, source removal, target streaming loss, and observer entry halfway through a sustained attack. For each case, specify whether to instantiate, approximate, or omit. The expected result should include both appearance and the time at which the effect finally disappears.

Use a two-observer review with different arrival delays. Compare the current threat cue rather than requiring random puffs to match. The same active beam should point to a consistent approved contact, even if decorative sparks differ. Log the timing basis and event age on a diagnostic overlay in the isolated fixture. Remove that overlay from production, but preserve the capture and event log as evidence.

## Claude prompt

Design late-arrival and replay policies for a charge, beam, projectile, and impact burst. For each, name which historical information is necessary and which appearance may be approximated. Provide phase-specific representations and reject stale or duplicate events. Explicitly distinguish native documented capabilities, plugin capabilities requiring verification, and proposed application logic. Do not claim deterministic native particles or use restricted methods. Preserve current combat authority and protected controls. Deliver a test matrix and an honest capability report before writing production code; this note itself remains an untested design.

## Related work

- [LOD should preserve phase and projected meaning](07%20LOD%20should%20preserve%20phase%20and%20projected%20meaning.md)
- [AI authoring needs editable semantics and versioned adapters](10%20AI%20authoring%20needs%20editable%20semantics%20and%20versioned%20adapters.md)
- [Prove spatial claims with adversarial review views](12%20Prove%20spatial%20claims%20with%20adversarial%20review%20views.md)
- [Approved replication intent](../../Non-mesh%20Production/Expansion%2002/Engine%20and%20Lifecycle/05%20Replicate%20approved%20effect%20intent%20without%20trusting%20cosmetic%20claims.md)
- [Logical timing lab limits](../../Non-mesh%20Production/Lab/Logical%20timing%20does%20not%20guarantee%20identical%20rendering.md)
- [Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)
- [Spatial VFX section index](INDEX.md)

<!-- current-owner-precedence -->
Current owner precedence (2026-10-17): all visual effects use spatial non-mesh carriers except Green Lantern constructs. Solid physical props, weapons, costume pieces and sets remain meshes. The owner R6 standard intentionally permits upper-leg overlap into the torso for a tucked crouch and requires whole-body kicks; rigid legs still have no anatomical knee. Its numbers are project requirements, not universal biomechanics. Always record authoring FPS when converting frame counts. Research does not authorize changes to movement authority or live controls. [Owner standard](../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)
<!-- /current-owner-precedence -->
