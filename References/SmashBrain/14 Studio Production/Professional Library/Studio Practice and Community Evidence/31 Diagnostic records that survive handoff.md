---
title: Diagnostic records that survive handoff
date: 2026-10-24
tags: [smash, professional-library, production, claude, knowledge]
type: applied-study
implementation: false
---

# Diagnostic records that survive handoff

Evidence context: [Riot 2XKO production and balance account](https://2xko.riotgames.com/en-us/news/dev/2xko-live-balance-philosophy/) (previously read primary historical studio account); [Valve playtesting presentation](https://cdn.fastly.steamstatic.com/apps/valve/2009/GDC2009_ValvesApproachToPlaytesting.pdf) (previously read primary presentation text). See [source boundaries](SOURCES.md). Methods and examples below are original proposals, not measured SMASH outcomes.

A useful diagnostic record allows a later session to continue the investigation without replaying the entire conversation. It should preserve the symptom, current evidence, rejected explanations, and next discriminating test. A long transcript is not automatically a good handoff. Important facts can be buried among speculation, obsolete instructions, and repeated attempts. The record must distinguish what is known from what merely sounded plausible.

Use a compact structure: current build or artifact, exact symptom, reproduction conditions, evidence links, hypotheses, tests performed, outcomes, and next action. Each outcome should name its evidence mode. Reading code, observing a preview, inspecting sampled frames, and running a multiplayer case establish different things. Do not compress them all into verified. Keep uncertainty explicit enough that the next Claude session does not overstate the previous work.

For a hypothetical R6 foot twitch, record that an isolated animation preview looked stable while the combined runtime case did not, if that was actually observed. This would narrow the next investigation toward integration without proving the asset perfect. A failed priority experiment should remain in the record so it is not repeated blindly. The next test should explain what result would distinguish remaining causes.

Preserve authoritative constraints near the task, but link to their current source rather than copying stale rules into every record. SMASH's BZ1 movement baseline, unchanged fliers, approved UI, and newest scoped combat limits must not be replaced by older notes encountered during retrieval. If a record contains a historical rule, label it historical. The handoff should make the current decision boundary easy to find.

Keep the record proportional. A small reversible visual adjustment may need only a few sentences and a comparison image. A recurring lifecycle defect may need a state trace and several test cases. Do not create a large template whose empty sections obscure the useful information. The purpose is reduced rework and better reasoning, not more graph nodes or ceremonial documentation.

Pass when another reviewer can identify the next useful action and the evidence behind it without guessing. Fail when the record contains only changed files, when rejected hypotheses disappear, or when completion is reported without limitations. A strong handoff is also a learning artifact: it explains why the correction worked so future work can avoid the same failure class.

**Prompt:** Write a compact continuation record with symptom, evidence modes, rejected causes, current constraints, and one next distinguishing test. Link large artifacts instead of copying them. Preserve uncertainty and historical context so the next session cannot mistake a hypothesis for a result.

Related:
- [[01 Contradictory community fixes as diagnostic evidence]]
- [[03 Stale forum advice and version receipts]]
- [[34 Review decisions with explicit authority]]
- [Competence benchmarks](BENCHMARKS.md)
- [Applicability hub](INDEX.md)
