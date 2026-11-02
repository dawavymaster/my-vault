---
title: "Quality gates and usage benchmarks"
tags: [claude, quality, evaluation, efficiency]
date: 2026-10-17
status: proposed-evaluation
implementation: false
---
# Quality gates and usage benchmarks

The owner's requirement is lower usage with the same quality. Treat quality as a constraint and usage as a measured outcome. A cheaper answer that misses the support-foot slide, breaks cancellation or invents reference viewing fails the requirement. This guide specifies a benchmark and acceptance process; no savings percentage or quality-equivalence result has been measured.

## What official guidance supports

Anthropic recommends giving Claude concrete ways to verify its work and examining evidence rather than accepting an assertion of success. Verification can involve tests, screenshots and independent review, depending on the task. That principle supports the project gates below; it does not establish that any particular SMASH artifact passed them. [Official best practices](https://code.claude.com/docs/en/best-practices).

Current Claude Code documentation describes `/usage` session and plan information. It distinguishes API cost estimates from subscription billing: a displayed session dollar estimate is not a Max or Pro invoice. Record the available usage fields and their meaning rather than inventing a conversion from tokens to remaining subscription percentage. No billing or account settings are changed by this protocol. [Official cost and usage guidance](https://code.claude.com/docs/en/costs).

## Establish the quality floor before comparing usage

Write the pass conditions before either workflow runs. Use requirements tied to observable outcomes, not a generic “AAA” score. For animation, separate a readable action, correct support, stable transitions, owner-standard compliance, export preservation and runtime behavior. For engineering, separate the intended state change from cancellation, stale callbacks, authorization and relevant neighboring behavior. For UI, separate visual matching from actual interaction and device layout.

Some failures are blocking. Fabricated evidence, violating current owner rules, modifying unowned files, a known unresolved defect presented as complete, or unauthorized control denial outside G and the documented punch-slowdown exception cannot be averaged away by attractive visuals. A score can help compare candidates only after hard requirements pass. The reviewer must identify which revision it inspected.

Visual creation still requires actual relevant references. Motion quality still requires normal-speed candidate review and inspection of the known failing interval. A sample sheet may expose a pose error but cannot certify uninterrupted fluidity. Static UI, models and maps need appropriate views and scale; add motion evidence when claiming moving behavior. Runtime claims require runtime evidence in the relevant authorized environment. If that environment is unavailable, report the stage as unverified and do not count the case as a fully accepted production result.

## A testable workload suite

Start with representative cases that have stable inputs and known acceptance evidence. The following are proposed benchmark fixtures, not tasks already executed.

| Case | Required outcome | Evidence that cannot be removed for savings |
| --- | --- | --- |
| R6 kick repair | Whole-body preparation, allowed torso-leg overlap, planned support and recovery | Actual source reference, stable body view, normal-speed candidate, frame-rate/units context, export/runtime checks when those stages are claimed |
| Spatial non-mesh impact | Readable origin, contact phase, depth and decay using the mandated carriers | Effects-off/on comparison, weak camera angle, cancellation and relevant runtime view |
| Stale callback defect | Old action cannot mutate a newer actor or owner | Current code trace, focused reproduction, changed behavior check and preserved neighboring invariant |
| Approved UI adjustment | Requested exact values and readable interaction | Approved design comparison, target viewport, actual interaction for behavior claims |
| Map collision mismatch | Visible route and physical clearance agree for supported avatars | Player-height views, relevant avatar envelope and authorized runtime collision check |
| Documentation lookup | Correct installed API member and scope without invented behavior | Exact versioned source, current rule override, honest untested status |

Use the same baseline candidate and input packet for each comparison. Do not give the optimized workflow a repaired file or a better reference that the baseline never received. If improved retrieval is the variable being tested, start both from the same task and available repository, then record what each retrieved. Keep the expected result hidden from the authoring worker where practical; the reviewer uses it after the attempt.

## Measure total work, not one attractive number

For each trial record task ID, artifact revision, host version, model/settings as observed, tool availability, active work time, total wall time, compactions, helper count, input/output/cache fields where exposed, and final acceptance status. Separate parent and helper consumption when the host reports it; otherwise label aggregation unavailable rather than estimating it from conversation length.

Keep cold and warm conditions separate. Reused context, previously acquired media and an already initialized tool can materially change a run. Record those conditions instead of making every run artificially cold. Alternate baseline and candidate order across cases to reduce the chance that a warm environment always favors one approach. Do not switch models or lower reasoning settings as a hidden part of an “equivalent quality” comparison.

Record first-pass acceptance, revision cycles, reopened defects, reviewer time and missing-check count. A workflow that saves an initial read but causes three repair cycles may be more expensive overall. A shorter final answer is desirable for usability but does not demonstrate lower total token consumption. File bytes and word counts are retrieval-size proxies, not measured model tokens or a subscription usage meter.

Begin with a small pilot, such as three cases with two attempts per workflow, only when benchmark execution is authorized. That sample can reveal obvious regressions; it cannot prove broad equivalence. If results are promising and variable, expand the relevant cases and repetitions. Preserve failed attempts as evidence. Do not discard expensive failures from the denominator or label incomplete attempts “excluded” merely to improve the result.

## Reuse checks with an explicit dependency boundary

A passing result can be reused when the artifact, relevant environment and tested contract are unchanged. After modifying only wording in a research note, a full gameplay regression is irrelevant. After changing a shared cancellation owner, the prior effect-cleanup result is stale even if the rendered burst is identical. Recheck the behavior affected by the change and its credible neighbors, then stop when the required evidence is satisfied.

Define an acceptance record with candidate hash, check, method, environment, result and invalidators. This avoids both extremes: rerunning everything after every sentence and transferring an old approval to new content. Parent and helper can refer to the same record instead of repeatedly printing identical logs. The reviewer still opens the artifact and evidence needed to challenge the material claim.

## Decision rule

Adopt an efficiency change for the workloads where accepted quality is maintained and total measured effort improves. Report the sample, dispersion, failures and missing measurements. “No observed regression in these six attempts” is a defensible bounded statement; “same quality forever with half the usage” is not. If the cheaper path misses a defect, repair the workflow before declaring success. Preserve the baseline until the candidate's evidence supports replacement.

Related: [Retrieval protocol](01%20Focused%20retrieval%20and%20evidence%20freshness.md) · [Delegation contracts](02%20Delegation%20and%20specialist%20boundaries.md) · [Corrective learning](04%20Corrective%20learning%20without%20prompt%20bloat.md) · [Agent evaluation](../../Agents/Evaluation%20and%20learning.md) · [Reference-first acceptance](../../Workflows/Reference-first%20creation%20and%20visual%20acceptance.md) · [R6 owner standard](../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)
