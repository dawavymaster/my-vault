---
title: "Read spatial test coverage with opportunity and state attached"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-study-and-original-proposed-experiment
implementation_tested: false
---
# Read spatial test coverage with opportunity and state attached

## Primary source capsule

[Guerrilla's 2018 open-world QA presentation](https://www.guerrilla-games.com/read/horizon-zero-dawn-an-open-world-qa-case-study) and its official deck describe specialized ownership, exploratory sessions, risk-led testing and tools that connect spatial information to investigation. Focused speaker notes explain using visit information to identify underexplored areas. All extracted slide text and selected speaker notes were read; embedded videos were not played. The large original container was discarded after retaining small evidence extracts, so its unviewed videos are not counted as research footage.

## Original measurement problem

A map showing where testers walked answers a narrower question than where the game was tested. Standing beside a door does not prove the door was opened, approached during combat, revisited after a checkpoint, or observed by a second player. A dense route trace can conceal untested state transitions. A sparse region can be intentionally optional rather than defective. Spatial telemetry is useful when joined to the decision or failure under investigation.

Define coverage units as location plus relevant state. A hypothetical arena unit might be the north ramp while airborne, under a named ability state, with the camera facing the retreat route. A horror unit might be a service corridor before and after the lighting event. A racing unit might be a bend during normal travel versus a reset near its entry. Do not create an enormous Cartesian product without prioritization; the purpose is to expose important omissions, not to generate an impressive spreadsheet.

## Worked synthetic interpretation

Suppose a paper dataset contains forty visits to a plaza and three visits to a balcony. No actual game analytics are asserted. Before concluding that the balcony is unappealing, determine how many sessions had it available, how many players saw its entrance, and how many had a reason to go there. If only three sessions exposed the entrance, three visits mean something different from three visits among forty informed opportunities.

Now suppose the plaza's forty visits all occurred before the arena's state change. The map appears well covered, but the changed geometry is untested. Split the coverage by revision and state. Likewise, ten revisits by one specialist are useful repeated observations but not ten independent new-player interpretations. Preserve both kinds of value without merging them into a misleading total.

For a planned SMASH review, start with a small evidence schema: build revision, scenario identifier, region identifier, relevant player state, intended task, whether the opportunity existed, observation mode, outcome and unresolved question. Add coordinates only when they help reproduce the issue. Collect the least identifying information needed; do not copy an external studio's account identifiers into the design by habit.

## Separate instrument validity from design interpretation

Before collecting a larger dataset, define deliberately known cases: a person passes the entrance without seeing it; sees the entrance but chooses another route; enters while the relevant feature is disabled; and revisits after the feature changes. If all four collapse into the same event, the instrument cannot answer whether the feature was understood or used. Rename the metric to what it actually records, or change the event definition in a controlled test. Do not silently reinterpret old records after adding more detailed instrumentation.

The executed local fixture linked from the session lab only tests counting and filtering invented rows. It deliberately leaves these real observation questions unresolved. A production integration would still need an event-contract check, authorized data handling and representative scenarios before making player-facing decisions.

## Connect maps to investigation

Every highlighted region should route to a question or artifact. A red cluster of reports could mean a shared defect, a busy area, repeated reports from one session, or a misleading grouping rule. Attach reproduction evidence and classify the hypothesized failure. Conversely, an empty region may mean no issue, no exposure, failed instrumentation or missing reports. Empty is not automatically green.

Use a two-stage review. First audit the instrumentation meaning with deliberately known examples; confirm that a visit and a state change are recorded as intended. Then use collected observations to choose the next exploratory charter. If the event definition is unstable, historical maps cannot be compared casually. Record schema changes beside build changes so later Claude work does not treat incompatible datasets as a trend.

## Acceptance and prompt

Accept the measurement plan when its units, opportunity denominator and unknown states are explicit, and when a reviewer can trace one map marker to the underlying observation. Do not certify a map as thoroughly tested from path density. Runtime instrumentation, player visits and any resulting improvements remain untested in this study.

Prompt: Interpret this spatial evidence without equating visits with completed tests. Separate revision, opportunity, player state and repeated observations. Name one plausible reason for each sparse or dense region and the smallest follow-up that distinguishes them. Produce a bounded exploratory charter. Do not infer fun, retention, fairness or absence of defects from the heatmap alone, and do not invent missing telemetry.

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Audit cohort age and funnel meaning before explaining drop-off](26%20Audit%20cohort%20age%20and%20funnel%20meaning%20before%20explaining%20drop-off.md), [Give an external playtest a question and an exit contract](28%20Give%20an%20external%20playtest%20a%20question%20and%20an%20exit%20contract.md), [Evaluate Claude on delivered outcomes with fair evidence-sensitive tasks](37%20Evaluate%20Claude%20on%20delivered%20outcomes%20with%20fair%20evidence-sensitive%20tasks.md), [Give exploratory encounter tests a question result and follow-up owner](61%20Give%20exploratory%20encounter%20tests%20a%20question%20result%20and%20follow-up%20owner.md)
