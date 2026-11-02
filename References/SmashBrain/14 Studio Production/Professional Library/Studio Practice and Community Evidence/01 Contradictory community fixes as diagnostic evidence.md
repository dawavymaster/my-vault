---
title: Contradictory community fixes as diagnostic evidence
date: 2026-10-24
tags: [smash, professional-library, research, community, diagnosis]
type: applied-study
implementation: false
---

# Contradictory community fixes as diagnostic evidence

Evidence context: [Reddit R6 authoring discussion](https://www.reddit.com/r/robloxgamedev/comments/1c4f5sx/r6_animating_problem/) (community anecdote text; no independent reproduction); [Reddit reported animation fix](https://www.reddit.com/r/RobloxDevelopers/comments/1uldnue/animation_bug/) (community anecdote text; no independent reproduction); [Roblox AnimationPriority documentation](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/enums/AnimationPriority.yaml) (primary technical text). See [source boundaries](SOURCES.md). Methods and examples below are original proposals, not measured SMASH outcomes.

A community fix is most useful when it narrows a question. It is least useful when it becomes a universal command copied into every project. Two reports can describe similar symptoms while involving different rigs, editor versions, scripts, and animation assets. Treat agreement as a reason to investigate, not a vote that determines engine behavior. The practical deliverable is a diagnosis card with conditions, evidence, and a safe reproduction plan.

In the selected Reddit material, one author reports success after changing a rig property; another discussion includes a person saying the suggested condition already holds while the issue remains. This disagreement is not proof that either person is dishonest. It shows why a symptom label cannot establish one cause. The technical baseline must come from current documentation and inspection of the affected project, with community statements retained as unverified experience reports.

For SMASH, write the symptom without its assumed cause: the arm pauses briefly after a mirrored pose, for example. Record the rig identity, authored asset, playing tracks, runtime state, editor version when known, and whether the symptom appears in preview or only in play. Build at least two hypotheses. One may concern authoring structure; another may concern simultaneous playback. Choose a small test whose result distinguishes them rather than applying several forum suggestions at once.

The proposed test must preserve an accepted baseline. Do not replace BZ1 locomotion, change all priorities, or delete the current animation controller merely because a comment recommends it. Isolate a copy or a narrowly scoped scenario when implementation is authorized. If changing one property fixes the symptom, repeat the original conditions and check a relevant neighboring case. A single successful preview supports a local observation, not a general statement about every R6 rig.

Record negative results. If the recommended change makes no difference, that information prevents the next Claude session from repeating it. If it fixes one view but breaks another, retain both observations. Link the original report, the inspected technical rule, the local evidence, and the remaining uncertainty. Keep the community author's interpretation separate from the team's conclusion, and avoid presenting a reply count or popularity score as technical validation.

Pass when the proposed correction follows from a distinguishing test and preserves unrelated accepted behavior. Fail when the only rationale is that several people online said to do it. Claude's task is to turn a useful anecdote into a project-specific investigation. It should be able to say what evidence would make its favored explanation wrong before it edits anything.

**Prompt:** Preserve the reported symptom. Compare two plausible causes, identify the smallest separating test, and cite the current technical rule. Label community advice unverified until reproduced. Leave a negative-result record if the suggested fix fails.

Related:
- [[04 Rig provenance before animation comparison]]
- [[05 Per-joint priority experiments]]
- [[31 Diagnostic records that survive handoff]]
- [Competence benchmarks](BENCHMARKS.md)
- [Applicability hub](INDEX.md)
