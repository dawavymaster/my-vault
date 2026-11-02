---
title: "Make tactical forecasts state exactly what is known"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-study-and-original-proposed-experiment
implementation_tested: false
---
# Make tactical forecasts state exactly what is known

## Primary anchor

Matthew Davis's Into the Breach postmortem links telegraphed attacks and single-screen readability to constraints on combat and iconography. The 49-page deck's extracted text was read, especially its combat and UI sections. The direct download returned 403, while web text extraction succeeded. No slide image, talk or gameplay was visually reviewed. This is historical design evidence, not a universal prescription for fighters. [Presenter's deck](https://media.gdcvault.com/gdc2019/presentations/Into%20the%20Breach%20Postmortem%20Final.pdf).

A separate 2018 interview with Justin Ma discusses collateral priorities and creative manipulation. Its main answers were read as historical design intent, without treating developer opinion as measured player outcomes. [Primary developer interview](https://www.gamedeveloper.com/game-platforms/road-to-the-igf-subset-games-i-into-the-breach-i-).

## Original production problem

A forecast is a promise about the future under stated conditions. If those conditions change, the forecast may need to change. The interface must distinguish an intention, a possible consequence and a committed result. Showing all three with the same marker can make a rich tactical system feel arbitrary even when its rules are consistent.

For an original tactics prototype, define a forecast record containing the actor, intended action, target or region, evaluation state and assumptions. Then identify what the player is allowed to know. A deterministic planning phase supports a different information contract from a simultaneous arena fight. Do not transfer perfect future knowledge into SMASH because it works in a turn-based reference.

## A hypothetical tactical board

Imagine an enemy preparing a straight-line attack toward a structure. The player can move the enemy, block the line or protect the structure. A useful forecast lets the player understand how the pending action relates to those choices. If the preview updates after displacement, show the current consequence clearly rather than leaving a stale marker that refers to the original position.

Now add an uncertain condition, such as an event that has not yet resolved. The interface should not silently represent the uncertain branch as guaranteed. It may expose the uncertainty, delay the forecast or communicate a bounded range, depending on the intended design. The correct choice requires the actual rules and the player's decision needs; there is no universal icon solution.

Review a case where the player selects an action, previews it and then cancels. Does the board return to the same informational state? Does an enemy marker remain falsely shifted? Does the preview appear to have committed a result? These are state-transition questions that a static screenshot cannot answer.

## Forecast complexity is a design constraint

If a move needs a long explanation every time it appears, ask whether the problem lies in the interface or in the move's interactions. More icons may preserve every rule while overwhelming the board. Simplifying a mechanic can sometimes improve decisions, but the tradeoff must be explicit: what expressive or strategic possibility is lost, and what clarity is gained?

Use a small set of difficult cases to evaluate the proposal: overlapping actions, collateral consequences, changed targets and a cancelled preview. Ask a future participant to predict the result before execution. Record the prediction and actual result separately. A correct click without a correct explanation may reflect guessing or familiarity rather than comprehension.

For SMASH moveset review, apply the method to anticipation and counterplay rather than importing a tactics overlay. The player should understand the relevant threat through the approved animation, spatial effects and current UI. Preserve timing and scoped combat rules. A proposed readability change must not secretly alter hit behavior or reveal hidden opponent information.

## Production handoff and validation

The designer owns the intended information contract; engineering verifies that the displayed forecast uses the appropriate state; art and audio make that meaning legible. Keep those responsibilities visible in the review record. A designer-approved icon is not proof that the forecast updates at the right moment, and a correct calculation is not proof that the player understands it.

Prepare known-answer fixtures only for explicitly defined rules. A fixture can establish that a target line changes when a token moves, but not that the resulting game is fun. If the implementation permits randomness or simultaneous change, include those assumptions in the expected answer instead of designing a grader that demands false certainty.

## Failure signatures and acceptance

- **Stale forecast:** the preview reflects a state that no longer exists.
- **False guarantee:** uncertain intent is drawn as a committed outcome.
- **Preview leakage:** cancelling leaves temporary information or state behind.
- **Icon accumulation:** every exception receives another marker without a coherent decision hierarchy.

Accept the forecast specification when its assumptions and update boundaries are explicit. Runtime and comprehension checks remain separate. No tactics game, prediction engine or live fighter behavior was implemented or tested here.

**Claude exercise:** “For each supplied marker, state whether it communicates intent, conditional consequence or committed result. Trace one state change and one cancellation. Identify the first unsupported promise, then propose the smallest rules or presentation revision that makes the forecast truthful.”

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Separate a correct hit from an understandable hit](01%20Separate%20a%20correct%20hit%20from%20an%20understandable%20hit.md), [Make counterplay visible at the moment it matters](02%20Make%20counterplay%20visible%20at%20the%20moment%20it%20matters.md), [Build a UI grammar around decisions rather than borders](09%20Build%20a%20UI%20grammar%20around%20decisions%20rather%20than%20borders.md), [Accept art and animation through comparable evidence](12%20Accept%20art%20and%20animation%20through%20comparable%20evidence.md), [Separate challenge dimensions before changing the difficulty ramp](23%20Separate%20challenge%20dimensions%20before%20changing%20the%20difficulty%20ramp.md), [Evaluate Claude on delivered outcomes with fair evidence-sensitive tasks](37%20Evaluate%20Claude%20on%20delivered%20outcomes%20with%20fair%20evidence-sensitive%20tasks.md), [Keep predicted feedback from becoming duplicate feedback](41%20Keep%20predicted%20feedback%20from%20becoming%20duplicate%20feedback.md)
