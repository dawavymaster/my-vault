---
title: "R6 twitch from competing pose writers"
date: 2026-10-25
tags: [smashbrain, research, engineering, r6, animation, diagnosis]
review_state: original-synthesis-primary-docs
runtime_tested: false
---

# R6 twitch from competing pose writers

## Production question and evidence

A well-authored R6 action looks stable in an editor but flickers during gameplay. Before replacing keyframes, investigate who writes the joints. Roblox documents that an Animator commonly writes `Motor6D.Transform` after `PreAnimation` and before `PreSimulation`; transform changes are batched before physics. The scheduler guide places manual transform adjustments at the appropriate simulation phase. Sources: [Motor6D](https://create.roblox.com/docs/reference/engine/classes/Motor6D) and [Task scheduler](https://create.roblox.com/docs/performance-optimization/microprofiler/task-scheduler), Roblox Creator Hub; descriptive API source reviewed in [creator-docs YAML](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/Motor6D.yaml), accessed 2026-10-25.

## Original SMASH adaptation

Separate authored motion quality from runtime ownership. Poor posing produces weak silhouettes or incorrect weight. Competing writers produce discontinuities that may appear even when the authored curve is smooth. Both can coexist, so the first diagnostic deliverable should be a writer map, not a promise that one smoothing constant will solve the animation.

For each affected joint, list every potential writer: animation tracks, procedural recoil, aim offsets, foot placement, camera-linked body rotation, cutscene posing and restoration code. Record the property written, scheduler phase, enable condition and cleanup owner. Include writes to root motion and `C0`/`C1`, not only `Transform`, because the visible result is a composition of several transforms. Search actual scripts in an authorized implementation task; a cached list of modules is not evidence of current behavior.

Avoid a common additive bug: multiplying the desired offset into last frame's already-offset transform. If the base pose is reused or throttled, this can accumulate rotation until the next animation evaluation resets it. The visible result is a slow drift followed by a snap. A correct composition must identify the intended base pose and apply an offset once for the current evaluation, with explicit ownership of restoration. “Set it later” is not a sufficient design when two systems both believe they own the final value.

## Concrete diagnostic ladder

Start with the same exported clip, same rigid R6 body and same camera. Capture the editor playback, a controlled runtime without procedural layers, then the normal runtime. If the first two are stable but the third twitches, narrow the runtime writers one at a time in an isolated test copy. If the clip itself twitches, return to curve, contact and pose analysis; do not use a code patch to disguise bad animation.

For a shoulder snap during a punch, inspect whether aim rotation remains enabled while the attack track owns the arm. Compare the track's intended shoulder transform to the final joint transform at the same phase. A continuously changing aim offset may be desirable before the attack and undesirable during the committed strike. Define a blend envelope at the ownership transition rather than switching two full-strength systems in alternating frames. Validate recovery because a stable impact can still return through an abrupt pose discontinuity.

Use observations to classify the signature. Every-other-frame disagreement suggests competing schedules or alternating state. Slow accumulation with periodic resets suggests an offset applied to an already-modified base. A discontinuity only at entry or exit suggests a transition or restoration mismatch. Remote-only twitch suggests replication or ownership, covered separately. These are hypotheses, not guaranteed diagnoses.

## Acceptance and preservation

An acceptable fix documents one authoritative composition path per affected joint and a defined transition back to the existing locomotion. It retains the clip's deliberate anticipation, sharp impact and follow-through. Smoothing everything can erase style while leaving the underlying ownership conflict intact. The owner specifically wants expressive, directed R6 movement; stability is a prerequisite, not the artistic finish line.

Capture foot contact alongside upper-body joints. A stable shoulder with a sliding support foot still fails the movement. Do not alter BZ1 Movement Pack 322 or approved flying animations to accommodate a new attack. Limit the proposed change to the attack's ownership window and verify cancellation, interruption and normal completion. The newer R15 joint-upgrade documentation is not an instruction to convert this R6 project.

## Claude task prompt

“Classify the twitch before editing curves. Build a per-joint writer and scheduler map, compare editor and runtime playback, and isolate one writer at a time. Show evidence for the cause. Preserve deliberate timing, silhouette, foot contact and approved locomotion. Propose a single composition rule and explicit restoration path; do not apply blanket smoothing.”

Related: [EP04 Replicated animation and local pose correction](EP04%20Replicated%20animation%20and%20local%20pose%20correction.md), [EP06 Frame pacing across hitstop and effects](EP06%20Frame%20pacing%20across%20hitstop%20and%20effects.md), [EP02 Cosmetic assemblies changing combat contact](EP02%20Cosmetic%20assemblies%20changing%20combat%20contact.md), [Batch index](INDEX.md)
