---
title: Separate contact clarity from correctness
date: 2026-10-24
tags: [studio-practice, combat-feel, animation, networking, review]
status: researched-proposed-method
implementation: false
---

# Separate contact clarity from correctness

Related: [Study index](INDEX.md) · [Counterplay](02%20Counterplay%20as%20a%20defender%20contract.md) · [Claude packets](12%20Claude%20packets%20that%20preserve%20quality.md)

## Primary evidence and its limits

VALORANT engineer Kevin Lee separates incorrect hit outcomes from correct outcomes communicated misleadingly. His article explains how delayed confirmation effects and target movement can create apparent contradictions, and why client feedback must not misrepresent server-confirmed results. Its gunfire examples are not a recipe for Roblox melee networking. [The State of Hit Registration, 2020-08-06](https://playvalorant.com/en-gb/news/dev/the-state-of-hit-registration/). Article text was examined; its embedded clips were not watched, and no SMASH latency experiment was run.

## Original diagnosis procedure

When a player says an animation feels twitchy, weak or disconnected, preserve the complaint as an observation before naming the cause. Several systems can create a similar impression: discontinuous poses, competing animation tracks, root correction, sliding support feet, delayed impact effects, rejected attacks, and a camera jump. Enlarging VFX or increasing damage treats none of these reliably.

Build an event strip for a single failing exchange. Identify input receipt, local anticipation, server acceptance or rejection, accepted contact, confirmation arrival, reaction start, recovery and next permitted action. Capture attacker and defender views when possible. Align views using shared event identifiers or an agreed synchronization marker; visual similarity alone does not establish synchronized time.

Then inspect the motion independently. Use a fixed gameplay camera, effects disabled where possible and normal-speed playback, followed by frame stepping around the failure. A contact sheet can reveal shape changes but cannot prove smoothness. A video export reviewed without sound cannot establish audio timing. Record exactly what was reviewed so another agent does not promote sampled frames into a complete quality verdict.

## Worked example: the fist appears to pass through

Suppose a punch is accepted, but the defender's reaction begins after the attacker's fist has withdrawn. First ask whether acceptance, damage and target eligibility are correct. If they are, the remaining problem may be presentation timing. If the server rejected the target, a local hit flash should not have announced a confirmed hit. These require different fixes.

For the accepted case, compare the scheduled animation contact pose with the event that currently triggers feedback. The apparent hand path may cross the torso only between key poses, or the reaction may wait for an unnecessary second message. Record the cause rather than adding a long explosion that masks the gap. For the rejected case, distinguish the attacker's commitment effect from result confirmation: an action can visibly start without falsely promising damage.

The correction proposal should state what remains authoritative, what is predictive, and how a rejection is communicated. Do not claim a client effect proves a hit. Do not add lag compensation simply because another studio uses it; inspect the actual architecture and gameplay constraints first. This note establishes a diagnostic packet, not an implementation.

## Animation-specific evidence

For R6, track the planted foot in world space across the anticipation and contact interval. Mark intentional pivots separately from unintended translation. Check torso rotation and whole-limb spacing for sudden reversals. Inspect the transition from approved locomotion into attack and back, because a polished isolated clip can fail during blending. Compare at consistent playback speed and camera settings.

Ask the animator to explain why each intermediate pose exists. More keys do not automatically make motion smoother, and uniformly smoothing every key can remove the desired accent. A failed transition should produce a local revision request such as “remove the unintended direction reversal before contact while preserving the final silhouette,” not “make everything more cinematic.”

## Failure signatures and acceptance

Mechanical failure includes mismatched eligibility, duplicate accepted damage or incorrect control state. Presentation failure includes a confirmed miss shown as a hit, support-foot drift with a supposedly planted stance, and a contact effect suggesting a different target. Review failure includes relying on one attractive screenshot or claiming latency was tested without a recorded setup.

A change passes only the cases actually replayed: clean hit, intended miss, rejection, moving target, interrupted transition and relevant crowded encounter. Compare against the unchanged clip. Record remaining uncertainty, device, frame rate and network conditions rather than reporting universal perfection. If two causes coexist, fix and recheck them separately to avoid losing the causal explanation.

## Useful connections

- [Visible attack promises](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Combat%20design/Hit%20geometry%20and%20visible%20attack%20promises.md)
- [Input buffering](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Combat%20design/Input%20buffering%20and%20unintended%20commitments.md)
- [Reference fidelity reviews](11%20Reference%20fidelity%20and%20production%20reviews.md)
