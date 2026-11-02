---
title: Time bases and animation review
date: 2026-10-24
tags: [smash, professional-library, animation, timing, evidence]
type: applied-study
implementation: false
---

# Time bases and animation review

Evidence context: [Roblox AnimationPriority documentation](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/enums/AnimationPriority.yaml) (primary technical text); [Reddit Eclipse learning discussion](https://www.reddit.com/r/Robloxanimation/comments/1x73zpw/how_do_you_feel_about_eclipse_animator/) (selected community thread text; embedded media unviewed). See [source boundaries](SOURCES.md). Methods and examples below are original proposals, not measured SMASH outcomes.

A motion can look twitchy because its authored spacing is poor, because playback timing is inconsistent, or because the capture used to judge it is misleading. These possibilities require different fixes. Before adjusting keys, establish the time bases involved: authoring timeline, playback speed, simulation events, render cadence, and recorded video. The review should state which clock each observation belongs to.

Create a timing sheet for one short action. Mark anticipation, commitment, contact, recoil, and settle using both timeline positions and intended elapsed time. Do not assume that a frame number means the same duration in every application. If an export or playback setting changes speed, record that explicitly. A comparison made at different speeds cannot establish that one version has better acceleration or weight.

For a proposed R6 kick, first inspect the unedited take at normal speed. Then inspect selected intervals slowly to locate spacing discontinuities. Slow viewing helps diagnosis but changes perception of rhythm; it should not be the only basis for approval. If the source footage contains repeated or dropped frames, avoid assigning precise timing from it without verifying the recording. A cinematic edit can also create apparent acceleration that does not exist inside one continuous shot.

Separate artistic holds from accidental pauses. A deliberate hold should support thought, anticipation, or impact and should remain coherent when the whole phrase plays. An accidental pause often appears at a copied segment boundary or an unexpected transition. Test the boundary with neighboring keys and the original intended speed. Do not smooth every hold away merely because a graph looks discontinuous; strong stylization can intentionally use sharp timing changes.

The practical artifact is a comparison receipt containing the two versions, playback settings, capture conditions, observed difference, and chosen explanation. If only still frames were inspected, report spacing hypotheses rather than motion conclusions. If the issue appears only in runtime, inspect integration and performance evidence before rewriting the authored take. Preserve the accepted movement baseline and avoid compensating for uncertain playback by globally slowing the character.

Pass when the review compares equivalent conditions and distinguishes intentional timing from recording or playback artifacts. Fail when a frame count is quoted without a frame rate, a slow-motion impression is presented as normal-speed behavior, or a choppy video is treated as conclusive engine evidence. Claude should be able to reproduce the comparison conditions before recommending a timing edit.

**Prompt:** Identify every time base in this animation report. Build an equivalent-speed comparison and mark what was actually watched. Diagnose the segment boundary before changing keys. Preserve intentional holds unless the full phrase shows they undermine the intended action.

Related:
- [[05 Per-joint priority experiments]]
- [[09 Repetition without mechanical sameness]]
- [[10 Offscreen causes in action scenes]]
- [Competence benchmarks](BENCHMARKS.md)
- [Applicability hub](INDEX.md)
