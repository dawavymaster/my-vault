---
title: "Measure enjoyment without confusing it with retention"
date: 2026-10-17
verified_utc: 2026-10-18
tags: [studio-playbook, player-experience, analytics, experiments, playtesting]
status: researched-decision-guide
implementation: false
evidence: official-documentation-and-original-proposed-protocol
---

# Measure enjoyment without confusing it with retention

Related: [Player experience index](INDEX.md)

## Begin with the decision, not a dashboard

A metric becomes useful when it can change a decision. “Increase engagement” is too broad to diagnose why someone left. “New touch players cannot recognize when an ordinary attack is available” identifies a player problem, a context and evidence that might disprove it. Write the intended decision first: improve an affordance, investigate a failure, preserve the baseline, or defer a feature. Then identify the smallest useful observations. More events do not automatically produce better understanding.

Separate enjoyment, comprehension, mastery, fairness, social experience and return behavior. A player can enjoy a short session and leave satisfied. Another can stay because they are confused, waiting for a friend or repeating a failed transaction. A returning player may dislike a particular mechanic while valuing the group they play with. Treat behavior as a clue requiring context, not as a direct measurement of emotion. The business needs a sustainable audience, but the audience is made of people whose goals are not identical to maximizing session length.

Roblox defines retention by return after the first visit, with cohorts based on first-play date. Later windows are unavailable until enough time has elapsed; an empty recent D7 or D30 value is not zero retention. These are return measures, not tutorial-completion measures. [Official retention documentation](https://create.roblox.com/docs/production/analytics/retention).

## Establish an evidence dictionary

For each proposed measure, record the question, event meaning, authority, denominator, exclusions, revision and known blind spots. Consider a first-fight investigation. “Entered combat” could mean spawning in the arena, seeing an opponent, pressing attack or receiving an accepted combat outcome. Those definitions answer different questions. Choose one and keep it stable across comparisons. If the meaning changes, version the measure instead of silently joining incompatible histories.

Distinguish local intent from server-accepted behavior. A local input attempt may explain frustration; it is not proof that the player was permitted to activate the move. A server-confirmed hit can establish accepted damage but cannot reveal whether a pose looked convincing on a slow device. Pair telemetry with appropriate observations. Do not fabricate events for historical sessions that were never instrumented.

Use bounded, purposeful fields such as build revision, config revision, move identifier, outcome category, input family and human-versus-bot context. Avoid recording raw chat, personal descriptions or high-cardinality arbitrary strings because they might be useful later. Store only what the question needs, with a retention and access plan. For a limited playtest, a small annotated event ledger may be more useful than introducing a permanent event family into the game.

Roblox’s documented funnel semantics include automatic completion of earlier steps when a later step is logged. The first step supplies attribution filters. Consequently, an ordered funnel is not a reliable record of every independently demonstrated skill, particularly when players skip or switch inputs. [Funnel-event documentation](https://create.roblox.com/docs/production/analytics/funnel-events).

## Interpret comparisons before naming a cause

Suppose a new hero appears and return behavior changes. Several explanations remain: different acquisition traffic, a popular franchise, a concurrent performance fix, school or weekend patterns, the novelty of the announcement, or the hero’s design. A before-and-after graph alone cannot isolate those explanations. Annotate releases, promotions, outages and measurement changes. Compare mature cohorts with compatible definitions and report important differences in who entered them.

For combat balance, do not combine all wins into a verdict. Hero access, experience, selection preference, map, encounter density and party context can change the observed sample. Batman enthusiasts who have practiced for weeks are different from newcomers trying an advertised character once. In FFA, a final elimination can reflect earlier damage by several players. Define what the outcome means before turning it into a power ranking.

Look for failure distributions as well as averages. A smooth experience for most devices can conceal a severe failure on a smaller supported device group. A long mean session can coexist with many immediate exits and a few very long sessions. Report counts alongside percentages when samples are sparse. Do not treat a noisy estimate as a precise trend simply because a chart draws a line.

## Use experiments only when the comparison is valid

Roblox’s experiment tooling supports in-game config variants and matchmaking experiments. The current documentation discusses rollout assignment, a goal metric and minimum detectable effect; it also limits simultaneous matchmaking experiments. Tool availability does not guarantee that a particular game has enough eligible traffic or that an experiment answers the intended question. [Official experiments documentation](https://create.roblox.com/docs/production/experiments).

Before proposing a test, state the hypothesis, assignment unit, exposure event, primary measure, guardrails, planned observation window and decision rule. A useful example is comparing two explanations for an existing cooldown state, with unchanged combat mechanics. The prediction concerns comprehension or successful subsequent use, not a vague claim that one color is more premium. Include a way for the candidate to fail: more accidental activations, less readable opponent space or worse access with enlarged text.

Competitive interaction creates interference. Two players in the same arena affect each other, so individually assigning different combat power or threat timing can change both treatment and control experiences. Do not covertly give paying or new players stronger damage to improve a metric. If an approved balance study needs different rules, design a fair, clearly scoped test environment and analyze the appropriate group structure. This guide does not authorize one or certify Roblox’s assignment tooling for every such design.

Choose a window and sensitivity based on actual traffic, expected effect and measurement stability. There is no universal sample size or retention target in this guide. Inspect early harm to protect players, but do not repeatedly peek and stop at the first flattering fluctuation while claiming a planned statistical result. An inconclusive result may mean the change is small, the sample is insufficient, exposure is broken or the hypothesis is wrong. Keep those possibilities separate.

## Ask people questions the event stream cannot answer

Use neutral prompts immediately after the relevant moment: “What did you expect?”, “What made you choose that?”, “What felt unfair?”, “What would make another round worthwhile?”, and “Was there a point you wanted to stop?” Ask for the event behind an opinion rather than debating the opinion. Do not reward positive answers or imply that criticism threatens someone’s access to testing.

For comparative sessions, avoid naming the favored build and vary presentation order where feasible. Note who needed help and what help was supplied. Ask participants to demonstrate their explanation: a claim that the range is clear is stronger when they can predict a safe position, but it still does not establish broad population performance. Preserve minority problems, especially accessibility or device-specific failures that an overall average can hide.

## Decide and archive the reasoning

Use an evidence table with four possible outcomes: adopt within the approved scope, revise and retest, preserve the baseline, or remain uncertain. Record the prediction, actual observations, guardrails, limitations and next discriminating test. A feature can improve a measured outcome and still be rejected because it pressures players, damages fairness or violates owner constraints. A small quality-of-life improvement can be worth keeping even when a commercial effect cannot yet be measured.

Claude’s efficient workflow is to retrieve the decision record, current metric definitions and the specific failed observation. Reuse stable definitions and validation fixtures rather than re-explaining the entire analytics library. Ask a specialist only for the unresolved statistical or delivery question. Never invent dashboard values, participant quotes or causal certainty to make the packet appear complete. No human sessions, live event delivery or production experiment were performed while writing this guide.

## Related

- [Player experience index](INDEX.md)
- [First-session protocol](03%20Make%20the%20first%20session%20understandable%20on%20every%20input.md)
- [Sustainable service](05%20Run%20a%20content%20cadence%20the%20team%20and%20players%20can%20trust.md)
- [Decision-first instrumentation](../../Development%20Studies/Analytics%20and%20live%20operations/Decision%20first%20instrumentation.md)
- [Confirmed outcomes](../../Development%20Studies/Analytics%20and%20live%20operations/Confirmed%20outcomes%20and%20event%20integrity.md)
- [Cohort interpretation](../../Development%20Studies/Analytics%20and%20live%20operations/Cohort%20interpretation%20and%20retention%20windows.md)
- [Balance telemetry](../../Development%20Studies/Analytics%20and%20live%20operations/Balance%20telemetry%20without%20false%20causality.md)
- [Experiment guardrails](../../Development%20Studies/Analytics%20and%20live%20operations/Experiment%20hypotheses%20and%20guardrails.md)
- [Data minimization](../../Development%20Studies/Analytics%20and%20live%20operations/Data%20minimization%20in%20gameplay%20analytics.md)
- [Batman](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Batman.md)
