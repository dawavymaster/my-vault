---
title: "Risk based test selection"
tags: [development, quality-assurance]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Risk based test selection

Related: [Discipline index](INDEX.md) · [Behavior oracles before automation](Behavior%20oracles%20before%20automation.md) · [Regression boundaries for approved behavior](Regression%20boundaries%20for%20approved%20behavior.md) · [Testing](../../Production%20Guides/Testing.md)

Testing effort should follow the consequence of failure and the uncertainty introduced by a change. A cosmetic label adjustment, a reward transaction and a combat authority rewrite do not need identical review. Identify the changed behavior, its dependencies, the affected players and the worst plausible failure before selecting scenarios.

Roblox offers solo, multi-client and device-oriented testing modes. [Studio testing modes](https://create.roblox.com/docs/studio/testing-modes) The proposed SMASH matrix chooses among them according to the question. A local layout check can establish whether text fits a screen; it cannot establish that two clients agree about a hit. A purchase or persistence change needs its own failure and retry investigation rather than a longer visual playthrough.

For each change, list a normal path, a boundary case and an interruption that directly challenge the intended behavior. Preserve existing approved locomotion and UI as regression references. Give high-impact invariants such as G-only stun/knockdown explicit coverage even if the implementation is spread across several systems. Record why omitted scenarios are lower risk instead of claiming exhaustive testing. Review the matrix after unexpected failures, because a new dependency may change priorities. The deliverable is a reasoned confidence statement tied to observed evidence, not a large number of shallow checks that all repeat the happy path.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*

<!-- development:bridge -->
## Cross-discipline consequence

[Roster slices for useful playtests](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Game%20design/Roster%20slices%20for%20useful%20playtests.md) — A representative roster slice should expose the variation relevant to the changed behavior.
<!-- /development:bridge -->
