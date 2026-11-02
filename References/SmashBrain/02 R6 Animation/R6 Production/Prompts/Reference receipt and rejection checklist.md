---
title: "Reference receipt and rejection checklist"
tags: [research, animation, r6, claude]
date: 2026-10-17
status: researched-guidance
implementation: false
---

# Reference receipt and rejection checklist

Related: [Research index](../../../90%20Research%20Archive/Campaigns/R6%20Animation%20and%20Non-mesh%20VFX%202026-10-17/INDEX.md) · [Production directive](Claude%20R6%20animation%20production%20directive.md) · [Reference studies](../../../90%20Research%20Archive/Campaigns/R6%20Animation%20and%20Non-mesh%20VFX%202026-10-17/References/INDEX.md)

## A receipt that proves useful retrieval

The receipt is a compact record of evidence and decisions, not a ceremonial bibliography. A list of fifty video titles is less useful than three clearly inspected excerpts tied to a concrete design change. Keep enough information for the next worker to reopen the same material and challenge the observation. This is an original project reporting format, not an automated claim that the reviewer paid attention.

| Field | Required content |
| --- | --- |
| Task and candidate | Character/action, revision and exact output path. |
| Source | Creator, source URL, local file path, source identity or hash where available. |
| Excerpt | Start/end time for motion; requested timestamps for samples; exact image filename for a still. |
| Review mode | Metadata only, thumbnail, sampled frames, continuous playback, audio review, or tested implementation. Multiple modes can be recorded separately. |
| Observation | What is actually visible or audible, without claiming hidden implementation. |
| Adaptation | The concrete pose, spacing, support, camera or effect change this evidence informs. |
| Limitation | Missing angle, unseen feet, unknown rig, omitted audio, untested export or different gameplay contract. |
| Acceptance evidence | Candidate capture and test method, including failed or unrun checks. |

Example: “hazu sword study, requested samples 4.55–5.35 seconds; sampled frames only. The bright curved streak occupies a short portion of the attack and is absent again in later samples. Adaptation: limit the effect to the active sweep and keep a clean recovery silhouette. Limitation: the source does not disclose whether the streak uses a mesh or Trail, and samples do not certify continuous smoothness.” This is specific enough to guide a change without overstating what was learned.

## Questions Claude must answer before generating

What is the character trying to accomplish in this phrase? What supports the torso? Which part moves first, and what must remain still? Where should the viewer look before and after the attack? Which reference demonstrates that exact problem? What has to change because this rig has rigid legs and arms? Which approved timing or control behavior is protected? What failure would be hidden by the final camera? Which apparent improvement could make the gameplay worse?

These are production questions, not a request to expose private reasoning or narrate every thought. Record the short decisions and observable rationale. If an answer is unknown, mark it and choose the smallest inspection that resolves it. Do not fill the brief with plausible numerical claims that were never measured.

## Questions the reviewer must answer after delivery

Can I see the action's preparation, direction, contact or pass, and consequence at normal speed? Does the stance change for a reason? Does a planted support remain planted through the interval rather than only at its endpoints? Does the returning limb settle into an intended pose? Is there a visible unplanned direction reversal? Does the intended camera support the action instead of forcing me to infer it from flashes? Does the effect start at the source, follow the phase and clear in time?

Was the source file reopened and inspected after saving? Are the tested files the same revision as the delivered files? Was the target avatar tested, or only a proxy? If runtime blending is involved, were active tracks and ownership inspected rather than guessed? If cancellation or replay matters, were lingering effects and callbacks checked? Is G-only control denial preserved? These are separate acceptance questions; one green checkmark cannot represent all of them.

## Reject these shortcuts

- “I used the vault” with no source or excerpt: request the actual receipt before accepting the evidence claim.
- “The file has 1200 frames, therefore it is smooth”: inspect interpolation, spacing and support; frame density is not quality.
- “The foot moves less than a per-frame limit”: also evaluate maximum displacement from the intended support across the whole plant.
- “The model looks R6”: inspect actual rig topology and playback mapping before claiming compatibility.
- “Every effect must be a mesh”: apply the current representation guidance and newest owner preference.
- “It looks three-dimensional, so it uses geometry”: visible appearance is not implementation evidence.
- “The automated QA said OK”: identify what that QA actually tests, then supply visual evidence for the remaining gates.
- “A reviewer rated it 10/10”: require concrete observations and reproducible checks; a score cannot erase an open defect.
- “The reference library is huge, so Claude is trained”: the library only helps when relevant material is retrieved and used.

## Three useful levels of completion

**Authored candidate:** files exist and their format has been checked. This is not a visual approval. **Visually reviewed candidate:** specified views and motion intervals were inspected and known visible failures addressed; state whether this happened in Blender or Studio. **Integrated candidate:** target runtime playback, relevant transitions and cleanup were checked in addition to visual review. These labels describe evidence, not universal release permission.

Use “blocked” only for the actual missing dependency. If the source clip is accessible but sound is unavailable, visual study can continue; audio conclusions remain absent. If import is unavailable, offline authoring can continue; runtime claims remain absent. Do not say an entire action is finished because the available subset passed. Preserve a short list of required remaining checks that the next session can execute without repeating the whole research pass.
