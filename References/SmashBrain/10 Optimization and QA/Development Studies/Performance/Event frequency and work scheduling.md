---
title: "Event frequency and work scheduling"
tags: [development, performance]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Event frequency and work scheduling

Related: [Discipline index](INDEX.md) · [CPU attribution before code rewrites](CPU%20attribution%20before%20code%20rewrites.md) · [Queue bursts and bounded work](Queue%20bursts%20and%20bounded%20work.md) · [Temporary objects and interruption cleanup](../../../14%20Studio%20Production/Knowledge/Concepts/Temporary%20objects%20and%20interruption%20cleanup.md)

Before reducing the cost of a repeated task, ask whether it needs to run that often. A cosmetic counter, distant ambient effect and authoritative combat check have different timing requirements. List the event that makes each result stale and the maximum delay that remains acceptable. Use this to choose event-driven updates, bounded periodic work or frame-dependent processing.

Roblox identifies expensive high-frequency callbacks as a common performance issue. [Improve performance](https://create.roblox.com/docs/performance-optimization/improve) The SMASH proposal is to review update frequency as a behavior contract. For example, a roster panel need not rebuild unchanged descriptions every rendered frame, but a critical moving hit region cannot be sampled arbitrarily slowly without evaluating the consequences.

Compare candidate schedules against the same action sequence and record both computation cost and visible or logical delay. Test bursty changes, not only a stable state: many players entering at once can overwhelm a queue that appears cheap during ordinary play. Give deferred work a cancellation rule so a stale update does not apply after a panel closes or a character changes. Avoid shifting every task onto the same periodic boundary, which can replace continuous small work with a recurring spike. The result should preserve meaning while removing unnecessary repetition, with the chosen cadence justified by observations rather than a copied universal interval.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
