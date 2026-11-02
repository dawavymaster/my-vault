---
title: "Claude art review contract"
date: 2026-10-24
type: production-study
created: 2026-10-24
tags: [smash, studio-practice, prompting, evaluation]
status: research-and-original-guidance
implementation_tested: false
---

# Claude art review contract

## Evidence and scope

The [blender-agent-studio reference guide](https://github.com/ifBars/blender-agent-studio/blob/main/docs/reference-modeling.md) distinguishes optional silhouette measurements from aesthetic judgment and supports identifiable landmarks without claiming automatic reconstruction. That separation is useful for AI review: measurement answers a narrow question. I read the guide, not its implementation code. The review contract below is original synthesis from this study set, not evidence that Claude's model weights or artistic capabilities have been trained.

## Make expertise observable

An “expert” instruction alone does not force careful observation. Require the agent to retrieve relevant evidence, expose uncertainty, produce an inspectable artifact, diagnose failures, and revise against stable criteria. Those behaviors can be checked. A claim of AAA quality cannot replace them. Large vault size is valuable only when the right information is retrieved and applied to the current work.

Use a short task packet instead of loading the whole archive. It should contain current project constraints, the specific asset or sequence, binding references, relevant existing studies, known defects and the required evidence. Ask for expansion only when a concrete unknown appears. This reduces repeated reading while retaining quality through targeted verification rather than skipped verification.

## Review stages

First establish the question. Is the task faithful reconstruction, a stylized adaptation, or a shot-specific treatment? State which visible features are binding and which are inferred. Preserve approved work unless a mismatch requires a local change. A model review should not silently become a character redesign.

Second classify defects before editing. Use camera, pose, geometry, UV, material, lighting, effect, sound or integration as diagnostic categories. More than one can apply, but identify the first test that distinguishes them. “Looks wrong” is a useful signal; “the wrist silhouette is too broad in the fixed comparison camera” is an actionable finding.

Third revise one meaningful hypothesis at a time. Keep previous evidence and output version identifiers. A revision should explain what improved, what regressed and what remains uncertain. A successful tool call is not artistic approval. If a tool cannot inspect a result, report that limitation and provide the missing review step rather than inventing a visual judgment.

Fourth combine disciplines. Approve motion without VFX, then with VFX and camera, then with audio where available. Check the intended viewpoint and the reverse or gameplay viewpoint. A close-up success does not imply all-angle readiness. An isolated asset success does not imply integrated performance.

## Worked critique packet

For a Wolverine claw animation, the packet contains the approved R6 rig, physical claw reference, current clip, three failure observations and the intended camera. The agent retrieves the reference-fit, silhouette and trail studies. It first checks whether the hand and claw geometry align; then whether the motion has a credible arc and clean recovery; then whether the trail history supports the movement. It does not begin by adding dramatic effects to disguise an unresolved pose.

The critique lists a specific frame or event, visible symptom, likely cause, confidence, smallest repair and acceptance evidence. For example: “During the second sweep the residual trail covers the next anticipation; shorten or retime that residual, keeping the approved strike timing unchanged; compare identical attacker and defender previews.” This is a testable revision request. “Make it more anime and polished” is not.

## Reusable master direction

“Use the current SmashBrain constraints and only the relevant source-backed studies. Inspect the actual references and current artifact before editing. State whether the work is faithful, adapted or shot-specific. Diagnose the largest three defects by category. Repair the highest-confidence defect with the smallest durable change. Preserve successful regions. Show controlled before/after evidence and an independent view, then test integration conditions appropriate to the change. Distinguish observed, inferred and untested claims. Do not claim expertise, visual review, audio review or runtime success without evidence.”

## Failure modes and acceptance

Reject giant repetitive prompts, source lists that were never opened, aesthetic scores without examples, and endless iteration without a stated hypothesis. Reject increasing detail count as a substitute for fixing shape or timing. Reject automation that modifies unrelated approved assets.

Acceptance is a review packet another person can audit: relevant sources, exact artifact version, evidence views, defects repaired, checks performed and remaining limits. No universal perfection guarantee is possible. The practical goal is a repeatable process that catches the errors currently harming the work and makes each revision accountable.

Related: [Reference-fit cameras](01%20Reference-fit%20cameras%20before%20geometry.md), [Silhouette review](02%20Silhouette%20and%20interior%20shape%20reviews.md), [Authoring handoff](13%20Artist-to-engine%20motion%20handoff.md), [Index](INDEX.md).
