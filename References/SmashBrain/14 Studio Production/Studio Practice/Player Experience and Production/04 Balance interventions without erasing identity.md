---
title: Balance interventions without erasing identity
date: 2026-10-24
tags: [studio-practice, balance, game-design, measurement]
status: researched-proposed-method
implementation: false
---

# Balance interventions without erasing identity

Related: [Study index](INDEX.md) · [Roster opportunity](01%20Roster%20opportunity%20and%20identity%20contracts.md) · [Telemetry](09%20Funnel%20semantics%20and%20honest%20measurement.md)

## Primary evidence and its limits

Riot's 2020 framework examined several skill audiences, flagged overperformance and underperformance differently, and explicitly separated finding a balance problem from choosing its fix. It also recognized health problems outside numerical thresholds and compared predicted changes with actual later outcomes. Its large-population thresholds should not be copied into a small Roblox population. [Summoner's Rift Team, Balance Framework Update, 2020-06-30](https://www.leagueoflegends.com/en-us/news/dev/dev-balance-framework-update/). Historical article text was read; no current Riot policy or SMASH measurements are asserted.

## Original intervention record

Before changing a number, write the alleged problem in a way that permits disconfirmation. “This hero wins too often” is incomplete. “In the tested close-range matchups, defenders repeatedly fail to identify the recovery opening after this move” tells the team what to investigate. Separate outcome dominance, frustration, unreadability, technical failure and popularity. A popular hero can lose often; an unpopular hero can be oppressive when mastered.

Define the population before calculating a rate. Use build revision, input device, familiarity band, mode, map and opponent type when relevant. Do not subdivide a tiny sample into dozens of impressive-looking cells. Report counts and uncertainty. A single strong player trying a hero repeatedly is not independent evidence that all players find that hero strong.

Maintain an intervention card containing the observed problem, alternative explanations, proposed variable, expected direction, identity risk and rollback signal. A fix should preserve the character's recognizable opportunity when possible. If the fantasy depends on committed close-range impact, weakening every aspect at once may leave a balanced but pointless kit.

## Worked example with synthetic numbers

Imagine a deliberately invented test table: twelve experienced players use Hero A in forty duels, while six newcomers use Hero B in ten duels. Hero A's higher win rate cannot establish a hero advantage because familiarity and sample composition differ. These numbers are teaching examples, not collected project data. The next test should reduce the confound by alternating hero assignments within a purposeful matchup and recording order.

Suppose observation instead reveals that Hero A's recovery pose suggests the attack ended before another active interval. The appropriate first candidate may be correcting the visible commitment, not reducing damage. Predict that defenders will identify the second interval more accurately while accepted damage rules stay constant. If this does not change understanding, inspect whether the cue is off-screen or drowned by effects.

If dominance remains after the information problem is addressed, isolate a mechanical variable permitted by current design authority. Do not simultaneously change reach, damage, cooldown and stun, because the result will not identify which tradeoff mattered. A proposed reach change might preserve the close-range identity while reducing accidental safety; it still requires approval and implementation testing outside this research note.

## Evaluate improvement and collateral damage

Use an expected-outcome table for attacker, defender and observer. The attacker should retain the intended expressive moment. The defender should gain the specific decision named in the hypothesis. The observer should understand the result, but spectator readability is supplementary. Include ordinary misses, crowded fights and a difficult matchup so the intervention does not only optimize a staged demonstration.

Keep a baseline capture and configuration snapshot. After a candidate test, compare the predicted direction with what actually happened. An unconfirmed prediction is valuable evidence when saved clearly. Do not reinterpret every outcome as success. If a change reduces a complaint but destroys the character's only distinctive action, return to the identity contract instead of calling the tradeoff automatically acceptable.

## Failure signatures and review gate

Fail proposals that use global averages to hide a severe device-specific problem, treat a clip compilation as a prevalence estimate, or balance around a single expert without identifying that population. Also fail a nominal nerf that indirectly adds stronger control denial or removes approved locomotion. Read the current dated exceptions before reasoning about stun and pull interactions.

A pass requires a stated population, documented unchanged comparison, specific intervention, preserved identity and an honest result category: supported, contradicted or unresolved. No fixed win-rate target is prescribed here. Technical correctness and forbidden behavior are hard gates; enjoyment and fairness remain hypotheses requiring representative human evidence.

## Useful connections

- [Current owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)
- [Counterplay contract](02%20Counterplay%20as%20a%20defender%20contract.md)
- [Meaningful playtest evidence](06%20Learning%20transfer%20and%20unbiased%20playtests.md)
- [Existing enjoyment and retention guide](../../../07%20Game%20Design%20and%20Combat/Studio%20Playbook/Player%20Experience/04%20Measure%20enjoyment%20without%20confusing%20it%20with%20retention.md)
