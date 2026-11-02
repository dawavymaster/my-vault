---
title: "Diagnose twitching by separating animation owners"
date: 2026-10-17
tags: [animation, r6, debugging, runtime, claude]
status: researched-guidance
implementation: false
---

# Diagnose twitching by separating animation owners

## A symptom is not a cause

"Twitchy" can describe an authored pose discontinuity, a rotation interpolation excursion, two animation tracks mixing, repeated playback restarts, procedural code fighting the Animator, duplicate root travel, physics correction, or a camera jump. These failures demand different repairs. Smoothing every curve before identifying the layer can destroy good attack timing while leaving the actual defect untouched.

Roblox documents that an Animator usually overwrites Motor6D.Transform each frame after PreAnimation and before PreSimulation. Transform is not replicated as a property. This is a reason to inspect phase and ownership, not to move arbitrary code blindly into an event. [Motor6D Transform](https://create.roblox.com/docs/reference/engine/classes/Motor6D/Transform). Keep a simple table of each writer, its target, its update phase, and the lifecycle that stops it.

## Isolate the failure progressively

Start with one saved clip on an isolated copy of the exact rig. Use a fixed camera, neutral materials, no effects, and a visible root marker. If the twitch exists there, examine source poses and interpolation. If it appears only after baking, compare source and baked motion. If it appears only after import, inspect transforms, missing channels, conversion, timing, and exporter assumptions. If it appears only inside gameplay, focus on active tracks, root writers, character-state transitions, replication context, and camera ownership.

Perform each comparison at the same action time. Comparing two captures at approximately the same wall-clock second can misdiagnose a normal fast pose transition as an export error. Include both the source clip time and playback speed in a capture log. Reproduce a problematic transition with controlled input rather than relying on an uncontrolled highlight reel.

The first practical runtime inventory should include active animation IDs, names, priorities, current and target weights, speed, time position, and who started them. Roblox's Animator exposes playing tracks, and AnimationTrack exposes timing and weight properties. Use these for temporary read-only diagnostics in an authorized test environment. Avoid creating a second animation controller while trying to inspect the first. [Animator](https://create.roblox.com/docs/reference/engine/classes/Animator/LoadAnimation) and [AnimationTrack](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack/SetParameter).

## Understand conflicts per joint

Priority is evaluated per affected joint. Concurrent equal-priority tracks blend according to weights; lower priorities can contribute while accumulated weight remains below one. Therefore, "this action has high priority" alone does not prove that its legs are isolated. Inspect which joints are actually keyed, the track's current weight during the fade, and competing tracks affecting those joints. Core's numeric enum value is not a usable ranking by itself. [Official AnimationPriority source](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/enums/AnimationPriority.yaml).

A common diagnostic pattern is a leg twitch when an action begins or ends, with a clean isolated clip. Investigate the entry and exit blends before editing the leg keys. Another is a shoulder that pops repeatedly at a nearly periodic rate. Check whether the action is being replayed or reloaded on repeated input/state events. A third is a body that moves smoothly while its camera jitters. Freeze the camera in a diagnostic capture before blaming the character animation.

Procedural offsets require an explicit composition order. A breathing or recoil system should not multiply its own previous offset into the next frame indefinitely. Establish whether it consumes the freshly evaluated base pose, a stored rest transform, or a previous result. Those are different algorithms. Likewise, distinguish an intentional local pose offset from world travel. Do not apply the same displacement once to the root and again through a cinematic wrapper.

## Prompt and acceptance evidence

**Prompt:** "Reproduce the twitch, state its earliest failing stage, and build an ownership table. Compare isolated source, isolated baked/imported clip, and gameplay with the same clip times. Capture active tracks and identify all root and affected-joint writers. Propose the smallest correction to the demonstrated cause. Preserve sharp intentional impacts and approved locomotion."

**Negative prompt:** "Do not call every sharp pose a bug; do not stop every animation globally; do not raise all priorities to Action4; do not add another controller; do not hide a camera artifact with joint smoothing; do not claim replication testing from one local preview."

Acceptance requires the original reproduction, a matched repaired capture, explanation of ownership after repair, and tests of cancellation, re-entry, death/respawn, and the relevant multiplayer view when authorized. If those tests were not run, label the result a hypothesis or local fix. This research pass has not inspected current live scripts or executed those runtime tests.

Related: [Mechanics index](INDEX.md) · [Blender export continuity](04%20Preserve%20rotation%20and%20contact%20across%20Blender%20export.md) · [Repair benchmark](07%20A%20falsifiable%20R6%20animation%20repair%20benchmark.md) · [Animation quality workflow](../../Production%20Guides/Animation%20quality%20workflow.md)
