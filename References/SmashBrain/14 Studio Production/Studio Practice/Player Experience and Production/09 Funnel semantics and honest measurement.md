---
title: Funnel semantics and honest measurement
date: 2026-10-24
tags: [studio-practice, analytics, telemetry, onboarding]
status: researched-proposed-method
implementation: false
---

# Funnel semantics and honest measurement

Related: [Study index](INDEX.md) · [Learning transfer](06%20Learning%20transfer%20and%20unbiased%20playtests.md) · [Balance](04%20Balance%20interventions%20without%20erasing%20identity.md)

## Primary evidence and its limits

Roblox's funnel documentation specifies server-side logging in published experiences, first-instance counting for repeated steps, automatic completion of earlier skipped steps and cohort/filter attribution from funnel entry. Repeated events still consume logging capacity. These semantics can make dashboard completion differ from independently demonstrated learning. [Roblox Creator Hub, Funnel events](https://create.roblox.com/docs/production/analytics/funnel-events), accessed 2026-10-24 local date. The documentation text was read; no events were sent or dashboard data inspected.

## Original event-contract method

Every metric should answer a decision. Before adding an event, write what action the team might take if the value changes and what alternative explanation could produce the same result. If neither is clear, the event may be unnecessary. Collecting more telemetry is not automatically equivalent to understanding players.

Use an event dictionary with name, trigger, authority, denominator, version and known exclusions. Distinguish a button press, accepted action, successful outcome and understood outcome. The server may establish acceptance and damage; it cannot directly establish comprehension or enjoyment. A client can report a presentation state, but that report needs validation appropriate to its use.

Keep identity and privacy minimal. Prefer bounded categories and short-lived diagnostic identifiers over raw chat, unnecessary personal information or indefinite recordings. Do not attach high-cardinality arbitrary strings to every event. This is a proposed data design, not a request to install analytics or change the live game.

## Worked example: a misleading tutorial completion

Imagine a three-step tutorial: observe an attack, avoid it, then land a response. A skip action records the final step. Under the documented funnel behavior, earlier steps may appear complete despite the player never demonstrating them. A dashboard could therefore suggest successful teaching when the implementation only recorded advancement.

The remedy is to define two distinct questions. A navigation funnel answers whether the player reached the practice exit. A separate verified behavioral record answers whether the approved response was performed under the intended conditions. Do not rename the first metric mastery. If a player skips, record that route explicitly and preserve the distinction in reporting.

Now consider device attribution. A player enters on mobile and later completes on desktop. An entry-cohort funnel does not necessarily describe the device used at completion. For a device-specific learning investigation, design the record to answer that exact question rather than assuming a dashboard filter does so. Confirm supported fields and limits against current documentation before implementation.

## Validate the measurement before interpreting it

Create a small deterministic event walkthrough: new entry, repeated step, reconnect, skip, invalid client request and revised tutorial version. Compare intended events with emitted records and dashboard interpretation after ingestion. A local Studio test can verify proposed control flow but cannot prove analytics delivery when the service requires a published environment.

Keep revisions separate. Changing a step's meaning halfway through a report can manufacture an apparent trend. Save the definition and effective date beside the chart. Likewise, a crash spike, matchmaking change or popular creator visit can alter a retention curve without the revised animation being responsible.

Use observational evidence alongside aggregate counts. If a funnel loses players before the first accepted action, inspect a few relevant sessions or technical failures with appropriate consent and access. The chart localizes a problem; it does not name the cause. If the population is small, describe the observations and uncertainty instead of presenting unstable percentages as strategic truth.

## Failure signatures and review gate

Fail a metric when its name claims learning but its trigger is merely a click, when repeated logging inflates operational load, or when a version change is mixed into the same comparison without explanation. Fail a conclusion when it lacks a denominator, counts bots as new humans, or combines technical disconnects and voluntary exits without qualification.

A measurement proposal passes when another developer can reproduce its trigger, explain its denominator, identify known blind spots and predict the test walkthrough. A product conclusion requires actual validated data and relevant qualitative evidence afterward. No retention improvement, conversion increase or player preference is claimed by this note.

## Useful connections

- [Existing enjoyment versus retention guide](../../../07%20Game%20Design%20and%20Combat/Studio%20Playbook/Player%20Experience/04%20Measure%20enjoyment%20without%20confusing%20it%20with%20retention.md)
- [Rewards and live operations](10%20Rewards%20and%20live%20operations%20without%20coercion.md)
- [Claude evidence packets](12%20Claude%20packets%20that%20preserve%20quality.md)
