---
title: Telemetry changes and comparable questions
date: 2026-10-24
tags: [smash, professional-library, analytics, live-ops, evidence]
type: applied-study
implementation: false
---

# Telemetry changes and comparable questions

Evidence context: [Riot 2XKO production and balance account](https://2xko.riotgames.com/en-us/news/dev/2xko-live-balance-philosophy/) (previously read primary historical studio account); [Valve playtesting presentation](https://cdn.fastly.steamstatic.com/apps/valve/2009/GDC2009_ValvesApproachToPlaytesting.pdf) (previously read primary presentation text). See [source boundaries](SOURCES.md). Methods and examples below are original proposals, not measured SMASH outcomes.

A metric can change because the game changed, because the audience changed, or because the event definition changed. Without a versioned question and event contract, dashboards can create confident but false stories. This study proposes a telemetry review method for comparing behavior over time. It does not invent SMASH data, prescribe a tracking vendor, or claim that analytics alone explains player enjoyment.

Define the question before the event. If the question concerns whether players can activate a move, distinguish selection, request, acceptance, execution, contact, and completion. Counting button presses may not answer whether the move worked. Counting successful contacts may ignore rejected requests. State the denominator and the relevant population so a percentage has an interpretable meaning.

For a hypothetical ability revision, suppose completion events increase after a patch. Check whether the new code emits completion on cancellation as well as success, whether players used the hero more often, and whether the tested audience changed. The increase may be good, bad, or merely definitional. Do not present a trend as a causal result until competing explanations have been examined.

Version event definitions and record migrations. If an event name remains unchanged while its meaning changes, historical comparisons can become invalid. Keep a small schema record with trigger, required fields, exclusions, and known limitations. Avoid collecting more detail than the decision needs. The aim is reliable evidence, not maximal data accumulation or unnecessary personal tracking.

Triangulate with other evidence. A reduced rejection rate may indicate clearer targeting, or it may indicate that the validation became too permissive. Inspect relevant cases and player understanding before celebrating. A telemetry anomaly can select a useful playtest question; a playtest observation can suggest a missing event distinction. Neither source should automatically override the other.

Pass when the metric definition, denominator, audience, and version support the comparison being made. Fail when unlike events are plotted as one continuous series, when correlation is presented as proof of cause, or when the report contains invented precision. If data is unavailable, produce a proposed measurement plan and label it accordingly rather than filling the gap with plausible numbers.

**Prompt:** State the decision, event semantics, denominator, and version before interpreting a trend. List alternative explanations and one corroborating check. Identify schema changes that break comparison. Do not manufacture telemetry or convert a correlation into a guaranteed design lesson.

Related:
- [[30 Performance experiments with comparable scenes]]
- [[32 Recruitment blind spots in player research]]
- [[38 Returning players and missed content]]
- [Competence benchmarks](BENCHMARKS.md)
- [Applicability hub](INDEX.md)
