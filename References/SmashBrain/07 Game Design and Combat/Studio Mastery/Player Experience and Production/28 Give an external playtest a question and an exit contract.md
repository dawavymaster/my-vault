---
title: "Give an external playtest a question and an exit contract"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-study-and-original-proposed-experiment
implementation_tested: false
---
# Give an external playtest a question and an exit contract

## Primary anchor

Steam Playtest documentation describes a test application separated from the main game, controlled admission and the ability to end or reopen testing. It emphasizes setting expectations when access ends. The relevant setup and access-lifecycle sections were read; no Steam account or test was created. Platform mechanics are cited as a production precedent, not Roblox functionality. [Official documentation](https://partner.steamgames.com/doc/features/playtest).

## Original production problem

“Let people try the game” is too broad to define a useful release decision. A test can investigate onboarding, technical reliability, combat comprehension or repeated-session value, but each needs a different participant context and evidence plan. Start by stating the decision that the test should inform and what the current build is capable of exposing.

For a hypothetical arena update, choose one primary question: can a new player understand the first exchange and recover after losing it? Record the exact build, relevant changes, known limitations and required evidence. Separate that question from whether the update can support a large population or whether every hero is balanced. A small focused test should not inherit claims it cannot support.

Write an admission rationale rather than treating all volunteers as interchangeable. Existing fans may know controls and terminology that newcomers do not. Available devices or regions may also shape the result. Document those limits without pretending a convenience sample represents the whole audience. The purpose is to know what can be learned from the actual group.

## Prepare the candidate and the evidence route

Before opening a test, verify that participants can reach the intended activity, understand any known limitations and report a problem through an approved route. Record the candidate's identity in the report so a later fix can be distinguished from the original build. A broken entry flow can prevent the intended question from being tested at all.

Define what would stop or narrow the test. Examples include an inaccessible core path, a persistent failure that invalidates every attempt, or a mismatch between the advertised test and the delivered activity. These are proposed categories, not claimed incidents. Assign responsibility for interpreting the evidence and for communicating any change; this research does not send messages or publish a build.

Use a small triage form: observed behavior, expected behavior, context, reproducibility and consequence. Keep player interpretation distinct from confirmed implementation cause. “The move ignored me” is valuable symptom evidence, but an input trace, state record or observed reproduction is needed to determine whether the cause is rejection, lockout, targeting or presentation.

## Plan the end before the beginning

The exit contract should explain when the test ends, what happens to test progress and how participants will know whether another session is available. Do not imply that test unlocks or temporary content persist unless the project has actually committed to that behavior. An abrupt unexplained removal can damage trust even if it is technically convenient.

Summarize the result around the original question. Include what changed, what remained uncertain and which reports could not be reproduced. A useful test can reveal that the question was poorly framed or that a blocking defect prevented evaluation. Do not convert participation counts or positive comments into a blanket release approval.

For SMASH, this plan remains a proposal. The current live game, roster, movement, Theme089 UI and scoped combat rules are not changed. A future test environment and any external communication require the appropriate task scope and actual tooling verification.

## Failure signatures and acceptance

- **Question drift:** a teaching test is presented as proof of server scale or global balance. Restrict the conclusion.
- **Build ambiguity:** reports cannot be tied to the tested revision. Fix the receipt before interpreting trends.
- **Volunteer certainty:** enthusiastic existing players are treated as representative novices. Record recruitment limits.
- **No ending plan:** access disappears without a clear expectation. Design the exit contract.
- **Feedback volume equals readiness:** many reports or compliments substitute for resolved release gates. Return to evidence.

Accept the test plan when its question, build, admission rationale, stop conditions and ending are coherent. Accept a release only after the relevant actual evidence supports it. No external playtest occurred in this session.

## Claude prompt

“Define the release decision this playtest can inform, its exact candidate and participant limits. Prepare entry, reporting, stop and exit contracts. Distinguish symptoms from causes and participation from readiness. Do not create accounts, publish builds or send invitations as part of writing the plan.”

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Test onboarding through unassisted transfer](07%20Test%20onboarding%20through%20unassisted%20transfer.md), [Accept art and animation through comparable evidence](12%20Accept%20art%20and%20animation%20through%20comparable%20evidence.md), [Plan a social games growth without spending its reliability](20%20Plan%20a%20social%20games%20growth%20without%20spending%20its%20reliability.md), [Define what social presence is allowed to change](24%20Define%20what%20social%20presence%20is%20allowed%20to%20change.md), [Audit cohort age and funnel meaning before explaining drop-off](26%20Audit%20cohort%20age%20and%20funnel%20meaning%20before%20explaining%20drop-off.md), [Review input burden across a complete play sequence](27%20Review%20input%20burden%20across%20a%20complete%20play%20sequence.md), [Route Claude by the missing evidence rather than by a grand role title](29%20Route%20Claude%20by%20the%20missing%20evidence%20rather%20than%20by%20a%20grand%20role%20title.md)
