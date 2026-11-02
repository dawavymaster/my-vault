---
title: 45 R6 playback triage - authored motion versus track mixing
date: 2026-10-26
tags: [cutscenes, R6, reference-study, production-guidance]
evidence: sampled-frames-and-primary-documents
implementation_tested: false
---

# 45 R6 playback triage - authored motion versus track mixing

## Primary facts and their limits

Roblox's [AnimationTrack source documentation](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/AnimationTrack.yaml) describes priority and weight behavior. Tracks at the same priority can blend by weight; higher-priority animation takes precedence where competing tracks affect a limb. Weight transitions have a fade time, and current weight can differ from target weight during that transition. AdjustSpeed changes playback speed, including pausing at zero. The [focused primary-source receipt](../Records/animationtrack-primary020.json) preserves the inspected members. The rendered documentation endpoint timed out; the official repository source was read instead. No downloaded code was executed.

These facts explain possible causes of a mismatch between an authored animation and its in-game presentation. They do not establish that the current SMASH code has any particular defect. No Studio scripts were inspected or changed in this pass. Approved locomotion remains intact. A diagnosis must compare current implementation evidence before proposing a fix, rather than replacing movement from an old export or assuming that every visual problem is caused by blending.

## A controlled diagnostic sequence

First establish the intended motion in a clean authoring preview. Use the actual rigid R6 rig, the intended time range and a fixed camera. Record the contact states and important intent poses. If the defect is already present there, inspect the pose design, root path and interpolation. If it appears only after playback integration, preserve the authored keys while investigating the runtime context. This distinction avoids spending hours polishing curves that are being overridden elsewhere.

In an isolated test copy, record which tracks are active, their priorities, current and target weights, playback positions and speed. Observe the interval around the defect. Look for an unexpected second track, a repeatedly restarted fade, a speed change or a controller that continues affecting the same body region. Treat these as hypotheses until the logs and image evidence coincide. A high-priority track is not automatically the right fix: it may hide a conflict while breaking another intended action.

Compare four controlled conditions: the authored action alone, action plus the intended idle, action plus intended movement, and the actual transition into and out of the action. Keep camera, actor state and input sequence stable. Do not disable approved locomotion permanently to obtain a clean demonstration. If temporary isolation is needed, perform it only in a test context and restore the expected integration. The goal is a reliable transition, not an animation that works only when the rest of the game is removed.

## Distinguish pose, support and camera defects

A foot can appear to slide because the root moves unexpectedly, because a leg pose is blended away, because the intended support is changing, or because the camera makes the movement difficult to judge. Use a fixed-wide floor reference to separate those possibilities. Consult [roll support states](36%20R6%20roll%20diagnosis%20-%20support%20changes%20are%20not%20foot%20sliding.md) before pinning a foot during an intended release. Compare the finished camera only after the body relationship is understood.

For rigid R6, preserve the whole-limb silhouette and the six-segment structure. Exaggeration belongs in meaningful anticipation, opposition, spacing and recovery. Random per-frame offsets do not make an action more anime-like. If a controlled hold is intended, its stability should be visible in the clean preview. If an accent is intended, its timing should survive integration without an unrelated track softening or reversing it. The [twelve-principle map](27%20Janxt%20fight%20-%20twelve%20principles%20for%20rigid%20R6%20contact.md) remains the artistic reference, while track logs answer a different engineering question.

## Compact Claude handoff

Retrieve current owner rules, the affected character/action note, this diagnostic and one relevant visual reference. State the observed defect, the clean-preview result and the runtime condition that reproduces it. Produce one smallest justified change and a before/after comparison using the same camera and input. Reject repeated restart loops used as a smoothing trick, priority escalation without understanding the competing tracks, or claims of a fix without replaying the transition. Record device, frame rate, latency conditions when relevant, and unresolved uncertainty. This is an evaluation plan; no runtime test, optimization result or live fix is claimed here.
