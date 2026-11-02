---
title: "Audit cohort age and funnel meaning before explaining drop-off"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: platform-text-and-example-still-plus-unverified-community-report
implementation_tested: false
---
# Audit cohort age and funnel meaning before explaining drop-off

## Source and community boundaries

Roblox documents retention cohorts by first-play date and delayed availability of later retention windows. Its funnel documentation explains that skipped steps can be filled automatically and device filters attach to the initial step. These details can change interpretation. [Retention guidance](https://create.roblox.com/docs/production/analytics/retention) and [funnel guidance](https://create.roblox.com/docs/production/analytics/funnel-events) were read; no dashboard account was accessed.

A [Reddit report](https://www.reddit.com/r/robloxgamedev/comments/1xcbr2g/player_retention_issues/) describes tutorial and stage-three departures, followed by a difficulty hypothesis and an author's description of an armed gate. This is an unverified anecdote. No game, telemetry or suggested fix was tested; it supplies a diagnostic question, not proof of cause.

## One documentation image inspected

The [official cohort example](Records/References/Roblox-Retention-Cohort-Example.png) shows weekly rows with later cells left as dashes. The triangular availability pattern makes observation-window differences visible. It is documentation data, not SMASH telemetry or an achieved benchmark.

## Original production problem

A chart can appear precise while answering a different question from the one the team asks. A recent cohort may not yet have reached the observation window. A funnel may summarize progression rather than preserve every attempted step. Before interpreting the shape, establish what population, time interval and event behavior produced it.

Write an observation-window receipt. Include the cohort's entry date, the requested outcome window, when the data was retrieved and whether that window has fully elapsed. An unavailable future observation is not zero retention. Keep incomplete cohorts separate from complete ones instead of allowing a visualization to imply that recent players already failed to return.

Next write a funnel semantics receipt. List each step, its trigger and the meaning of reaching it. In a hypothetical onboarding path, a later completion may be logged after a player bypasses a teaching area. If the platform fills earlier steps, the chart cannot prove the bypassed teaching actually occurred. Review the raw behavior or a dedicated measure appropriate to the question before calling the tutorial successful.

## Diagnose one drop-off without inventing its cause

For a reported stage-three departure, distinguish at least four explanations: an unclear objective, an execution barrier, a long repetition requirement and a technical interruption. Define the observation that would discriminate each. A participant who repeatedly aims at the wrong target needs a different revision from one who understands the task but is disconnected before completion.

Construct a proposed trace with entry, first meaningful action, relevant failure, retry and exit states. The exact event implementation must be reviewed by engineering, including current platform limitations and validation. Do not add arbitrary tracking to the live game. The goal is a compact decision-relevant record, not maximal collection or unnecessary personal detail.

Compare contexts deliberately. A mobile entrant who later changes devices may remain attributed to the initial funnel device under the documented behavior. That matters if a team is interpreting a device-specific barrier. Record the attribution rule and seek supporting evidence rather than concluding that all actions occurred on the labeled device.

## Use the community report carefully

The armed-gate description makes a difficulty-transition investigation plausible, but it does not establish that difficulty caused the departure. The comment suggesting an immediate reward is an intervention idea, not a measured remedy. Applying it before understanding the barrier could leave confusion or failure intact while merely attaching a reward to the same point.

This is the useful relationship between community and primary evidence: a report supplies a concrete concern; platform documentation explains what a measurement means; actual observation tests the causal story. None replaces the others. The same method can examine an arena fighter's first match, a tycoon's first upgrade or a puzzle game's first multi-rule stage.

## Failure signatures and acceptance

- **Incomplete equals failed:** a recent cohort is treated as having completed its return window. Check cohort age.
- **Funnel equals full trace:** automatic step completion is taken as proof of every action. Check semantics.
- **Device label equals every device used:** attribution is interpreted as continuous history. Preserve the documented boundary.
- **Plausible comment equals diagnosis:** a reward is added because one reply suggested it. Test the competing causes.

Accept an interpretation when its population, observation window and event semantics support the claim, and causal uncertainty remains visible. This study contains no measured SMASH or community-game results.

## Claude prompt

“Audit cohort age, observation completeness, step-filling behavior and device attribution before explaining this drop-off. Treat community suggestions as hypotheses. Propose the smallest discriminating observation, preserve unknowns and do not invent retention targets or improvements.”

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Test onboarding through unassisted transfer](07%20Test%20onboarding%20through%20unassisted%20transfer.md), [Plan a social games growth without spending its reliability](20%20Plan%20a%20social%20games%20growth%20without%20spending%20its%20reliability.md), [Separate challenge dimensions before changing the difficulty ramp](23%20Separate%20challenge%20dimensions%20before%20changing%20the%20difficulty%20ramp.md), [Budget progression rewards by the decisions they unlock](25%20Budget%20progression%20rewards%20by%20the%20decisions%20they%20unlock.md), [Give an external playtest a question and an exit contract](28%20Give%20an%20external%20playtest%20a%20question%20and%20an%20exit%20contract.md), [Make a setback preserve a useful next decision](30%20Make%20a%20setback%20preserve%20a%20useful%20next%20decision.md)
