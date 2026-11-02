---
title: "Performance regression evidence packets"
tags: [development, performance]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Performance regression evidence packets

Related: [Discipline index](INDEX.md) · [Frame pacing and tail latency](Frame%20pacing%20and%20tail%20latency.md) · [Client and server bottleneck separation](Client%20and%20server%20bottleneck%20separation.md) · [Controlled comparisons and useful conclusions](../../../14%20Studio%20Production/Knowledge/Concepts/Controlled%20comparisons%20and%20useful%20conclusions.md)

A performance change needs a small evidence packet that another developer can interpret. Include the symptom, build identifiers, test scene, device, graphics level, action sequence, capture windows and the proposed explanation. Pair before and after measurements with a behavior check so a cheaper but incomplete scene cannot be mistaken for success.

Roblox's live Performance dashboard supports monitoring client and server metrics around updates. [Performance dashboard](https://create.roblox.com/docs/production/analytics/performance) Use live trends as a second layer after controlled testing, accounting for changes in device mix and player load. Do not assume that an aggregate improvement proves the code change caused it, or that a missing dashboard chart means the game has no problem.

For SMASH, connect each packet to the affected hero, map or system note and retain unresolved questions. A VFX reduction should include readable threat comparison; a server optimization should include accepted outcome parity; a loading change should include failure recovery. State whether the evidence came from Studio, an actual client or production monitoring. Avoid turning target budgets into claimed measurements. The reviewer should be able to repeat the workload and identify the exact condition that would invalidate the conclusion. This makes performance work cumulative rather than a series of vague assurances that the game feels smoother.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
