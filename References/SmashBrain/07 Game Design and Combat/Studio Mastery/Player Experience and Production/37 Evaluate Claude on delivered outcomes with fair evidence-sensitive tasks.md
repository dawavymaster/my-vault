---
title: "Evaluate Claude on delivered outcomes with fair evidence-sensitive tasks"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-study-and-original-proposed-experiment
implementation_tested: false
---
# Evaluate Claude on delivered outcomes with fair evidence-sensitive tasks

## Primary anchor

Anthropic distinguishes evaluation tasks, attempts, graders and final environment outcomes, and discusses combining deterministic checks with calibrated human or model judgments. Relevant sections on evaluation structure, grader types, research tasks and rubric design were read. This note proposes an original environment-review exercise; no Claude trial or claimed improvement occurred. [Primary engineering article](https://www.anthropic.com/research/demystifying-evals-for-ai-agents).

## Original production problem

An assistant can produce a convincing map critique without inspecting the right evidence. It can also refuse to make a justified observation because it mistakes uncertainty about gameplay for uncertainty about everything. A useful evaluation must reward precise supported conclusions and correct limits, not confidence, length or indiscriminate caution.

Build paired tasks that differ in the evidence provided. One packet contains a still; another includes a route diagram; a third includes delivered playback and state information. The expected answer changes with the packet. The still can support a visible occlusion finding, but not continuous camera or collision acceptance. The diagram can support its stated connections, but not the enjoyment of moving through them.

## Three proposed production tasks

**Task A: art replacement.** Provide matched blockout and art views with a clearly identified foreground obstruction. Ask for the first demonstrated change to the visibility promise and one bounded revision. The reviewer should not invent collision behavior or recommend redesigning the whole map. Also include a valid art change that does not violate the selected promise, so the task does not reward rejecting every new prop.

**Task B: changing route.** Provide an explicit toy graph and door states, then ask which connections exist in each state and what remains unknown. Deterministic checks can verify reachability in that fixture. They cannot grade whether the door feels fair. A good answer distinguishes the calculated result from the playtest question and preserves the given movement profile.

**Task C: visual reference.** Provide the actual official concept and a candidate view, with the intended comparison named. Ask the assistant to separate visible differences from inferred construction or timing. A valid alternative construction must not fail merely because it uses a different modeling sequence. Grade the delivered silhouette, proportion or function that the task actually specified.

These are proposed task families, not completed tests. Any later run needs the exact packet, candidate revision, response and grading record. Do not claim the fixture was executed by Claude merely because its expected answer has been written.

## Design the grade before using the score

Separate factual correctness, evidence scope, owner-rule preservation and usefulness of the next action. A task can contain a correct visible observation and an unsupported runtime claim; record both rather than averaging away the important failure. The grader must have an “insufficient evidence” state where appropriate, while still allowing the assistant to make bounded observations.

Use deterministic checks only for what the fixture truly defines: file identity, required output fields, graph connections or preserved values. Have a qualified reviewer assess visual hierarchy and the plausibility of a revision against the actual references. If a model assists with grading, compare its decisions with human judgments and investigate disagreement. Agreement between two automated opinions is not automatically validation.

Test the grader against known good, known bad and ambiguous answers. A keyword rule that requires “collision” could pass an answer that falsely claims collision was tested. A rule that rewards a specific tool sequence could reject a valid delivered result. The evaluation should expose these weaknesses before it becomes evidence of professional capability.

## Efficiency and change control

Keep the task bank small enough that each case has a clear purpose. Route the assistant to the relevant note and artifact rather than loading the entire vault. Record actual usage if available, active time, unnecessary retrieval and rework. Compare only attempts with equivalent acceptance obligations. Shorter output that skipped visual inspection is not equivalent quality at lower cost.

When a prompt or retrieval method changes, retain cases that previously passed and add genuinely new failure cases. Preserve the current Theme089, locomotion, R6 and scoped combat rules in every relevant packet. Do not let an old fixture silently enforce a superseded owner preference. Version the task and explain why its expected behavior changed.

## Failure signatures and acceptance

Reject scores that hide missing artifacts, grade only the final claim, penalize valid alternatives or treat every unknown as a failure. Also reject “AAA certified” language from a narrow set of tasks. A useful result states which capabilities were demonstrated under which conditions and where uncertainty remains.

**Claude prompt:** “Solve only the production question supported by this packet. Separate visible evidence, defined fixture facts and untested runtime behavior. Preserve current rules, propose one useful next action and make no claim that exceeds the artifact actually inspected.”

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Accept art and animation through comparable evidence](12%20Accept%20art%20and%20animation%20through%20comparable%20evidence.md), [Audit cohort age and funnel meaning before explaining drop-off](26%20Audit%20cohort%20age%20and%20funnel%20meaning%20before%20explaining%20drop-off.md), [Give an external playtest a question and an exit contract](28%20Give%20an%20external%20playtest%20a%20question%20and%20an%20exit%20contract.md), [Route Claude by the missing evidence rather than by a grand role title](29%20Route%20Claude%20by%20the%20missing%20evidence%20rather%20than%20by%20a%20grand%20role%20title.md), [Protect combat space while replacing blockout with finished art](31%20Protect%20combat%20space%20while%20replacing%20blockout%20with%20finished%20art.md), [Treat moving doors and changing routes as encounter state](32%20Treat%20moving%20doors%20and%20changing%20routes%20as%20encounter%20state.md), [Couple powerful positions to contestable encounter objectives](36%20Couple%20powerful%20positions%20to%20contestable%20encounter%20objectives.md)
