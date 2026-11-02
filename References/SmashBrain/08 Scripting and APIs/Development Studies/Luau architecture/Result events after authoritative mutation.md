---
title: "Result events after authoritative mutation"
tags: [development, engineering, luau-architecture ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Result events after authoritative mutation

## SMASH production guidance

A hit is a decision; sparks, hit sounds, quest progress and scoreboard refreshes are consumers of that decision. Publish a small resolved outcome after the authoritative mutation succeeds. Include actor identity, target identity, action generation, outcome identifier and actual damage. Consumers should not recompute whether the hit happened from animation markers or health differences.

Some consumers need stronger delivery than others. Losing a cosmetic spark is tolerable; losing the only durable reward record is not. Keep reward settlement on a controlled service path, even if a notification event helps the UI catch up. A broad event name such as Hit is ambiguous when it can mean attempted contact, blocked contact, accepted damage or a confirmed knockout. Name outcomes according to their exact meaning.

One subtle failure occurs when a subscriber yields before marking a knockout processed. Another death callback then grants the same reward. Record the terminal state before notifying consumers, and make reward consumers idempotent using the outcome identifier. Bots and players should share combat outcomes while retaining separate economy eligibility.

Validation should attach a deliberately slow cosmetic subscriber and verify that damage resolution and other notifications continue correctly. Replay an outcome to each consumer and inspect duplicate suppression. Remove a consumer entirely and confirm the resolver still works. This exposes hidden dependencies where presentation accidentally became part of the combat transaction.

Basis: Modules can expose narrow service interfaces. [ModuleScript reference](https://create.roblox.com/docs/reference/engine/classes/ModuleScript). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Luau architecture](INDEX.md), [Module contracts that isolate combat policy](Module%20contracts%20that%20isolate%20combat%20policy.md), [Event subscriptions with explicit ownership](Event%20subscriptions%20with%20explicit%20ownership.md), [Error boundaries that preserve useful failure information](Error%20boundaries%20that%20preserve%20useful%20failure%20information.md), [Confirmed outcomes and visual feedback](../../../14%20Studio%20Production/Knowledge/Concepts/Confirmed%20outcomes%20and%20visual%20feedback.md)

<!-- development:bridge -->
## Cross-discipline consequence

[Confirmed outcomes and event integrity](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Analytics%20and%20live%20operations/Confirmed%20outcomes%20and%20event%20integrity.md) — Telemetry meaning depends on when authoritative state actually changes.
<!-- /development:bridge -->
