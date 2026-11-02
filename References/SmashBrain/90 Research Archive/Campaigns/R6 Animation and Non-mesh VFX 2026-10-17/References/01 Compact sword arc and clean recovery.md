---
title: "Compact sword arc and clean recovery"
tags: [references, r6, animation, visual-study]
date: 2026-10-17
status: sampled-visual-study
implementation: false
---

# Compact sword arc and clean recovery

Related: [Reference index](INDEX.md) · [Production directive](../../../../02%20R6%20Animation/R6%20Production/Prompts/Claude%20R6%20animation%20production%20directive.md)

## Evidence receipt

Creator: hazu. Source: [Roblox Studio — Sword Combat 2](https://www.youtube.com/watch?v=TzhIKHlpWvM). Reused [existing vault video](../../Intensive%20Research%202026-10-15/Media/Tutorials/TzhIKHlpWvM.mp4); no duplicate download. Inspected the [16-sample overview](Frames/TzhIKHlpWvM/overview.jpg) and [16-sample attack detail](Frames/TzhIKHlpWvM/arc.jpg). Requested sample times are recorded in [samples manifest](../Records/samples.json). Review: 32 distinct requested source times, sampled frames only; no continuous playback, audio review or implementation inspection. This is an additional focused study of an already collected reference.

## What the samples show

The block-shaped figure stands against a dark grid with a sparse blue-block background. A blue blade is separated from the body during several poses. In the 4.55–5.35-second sample sequence, the figure turns through different sword positions. A thin pale curved streak appears through the sweep around 4.65–4.75, is absent in later samples, returns across the body around 4.95–5.10, and has cleared by the later recovery samples. Bright arms and green legs remain distinguishable from the torso. The demonstration includes a visible notice that it is not for a game. These images do not reveal the exact rig hierarchy, contact solver or effect implementation.

## Original R6 production exercise

Build one original sword phrase on the actual project rig with a preparation, a diagonal sweep, a redirected second sweep and a return to guard. Use the reference to pose the question of when a directional streak helps the reader. Do not reproduce the character, upload, watermark or choreography as a production asset. First render the body and weapon without effects. Identify whether the weapon tip's path and torso rotation communicate two distinct actions. If the second sweep only reads once a bright ring is added, revise the pose and spacing before treating the effect as a solution.

Author a support ledger that distinguishes the planted phase from a permitted pivot or step. The source's distant view is insufficient to certify zero sliding; it is therefore a composition and arc reference, not a solved contact recipe. Put a stable floor witness beside the project character and check the support in a closer diagnostic view. The rigid R6 leg may need a different root trajectory from the apparent reference motion. A visually plausible adaptation is preferable to forcing an unreachable body arrangement and hiding the mismatch at the camera cut.

Prototype the streak with a non-mesh option such as a weapon-edge Trail, while keeping that choice explicitly separate from what the original creator used. Give the two attachments a deliberate relationship to the blade edge and inspect the ribbon from the intended view. Check when emission begins, how old segments persist, and when the trail is cleared after any teleport or discontinuous reset. A trace that extends beyond the actual attack should be justified as a power effect, otherwise it confuses direction and contact.

## Review prompt for Claude

“Open the two linked sheets and the relevant video phrase when playback is available. Explain the observed alternation between visible streak and clean silhouette without claiming you know the source's effect object type. Author an original R6 phrase that retains a clear guard and short directional accents. Show effects-off and effects-on captures of the same candidate. Mark support intervals, prove that its planted support does not accumulate drift, and inspect the transition into recovery at normal speed.”

Reject a result that leaves an opaque curved band over the torso during the whole recovery, lets the weapon jump because of a rotation wrap, or describes the sparse source samples as proof of fluid motion. The reference is useful because its restrained presentation makes an effect's presence and absence easy to compare; it is not a benchmark establishing that all of its underlying motion is correct. Link the result to [support mechanics](../../../../02%20R6%20Animation/R6%20Production/Mechanics/INDEX.md) and [effect phase coordination](../../../../03%20VFX/R6%20Production/Direction%20and%20VFX/Animate%20the%20effect%20across%20the%20whole%20attack.md).
