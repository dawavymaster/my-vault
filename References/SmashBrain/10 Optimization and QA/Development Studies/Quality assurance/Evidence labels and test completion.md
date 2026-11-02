---
title: "Evidence labels and test completion"
tags: [development, quality-assurance]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Evidence labels and test completion

Related: [Discipline index](INDEX.md) · [Test doubles and service failure boundaries](Test%20doubles%20and%20service%20failure%20boundaries.md) · [Risk based test selection](Risk%20based%20test%20selection.md) · [Evidence levels for reference studies](../../../14%20Studio%20Production/Knowledge/Concepts/Evidence%20levels%20for%20reference%20studies.md)

Use evidence labels that describe the actual work. A source was discovered, documentation was read, frames were sampled, continuous footage was viewed, a static check ran, or a runtime scenario passed. These are different claims. A long written analysis does not increase the level of observation behind it.

Roblox provides different tools for static diagnostics, runtime inspection and real-device testing. [Script Editor](https://create.roblox.com/docs/studio/script-editor) [Test on hardware](https://create.roblox.com/docs/performance-optimization/test-on-hardware) Match the report to the tool and environment used. “Verified” should identify the behavior and conditions, not stand alone as a universal quality stamp. A failed test followed by a code edit remains unresolved until the relevant scenario is run again.

For SmashBrain, attach evidence to the production question and preserve gaps. If a character study uses only sampled images, do not claim it establishes animation timing. If a networking design has been reviewed against documentation but not implemented, mark it as guidance. Record known limitations without obscuring the useful work completed. When several helpers contribute, aggregate only compatible counts: downloaded videos, reviewed scenes and authored notes require separate totals. The purpose is to make retrieval trustworthy for future assistants and developers, so they know whether to apply a proven result, inspect current code or conduct the missing experiment before acting.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*

<!-- development:bridge -->
## Cross-discipline consequence

[Evidence ledgers for assistant work](../../../14%20Studio%20Production/Development%20Studies/Production%20and%20release/Evidence%20ledgers%20for%20assistant%20work.md) — Handoffs must preserve the difference between preparation, observation and executed checks.
<!-- /development:bridge -->
