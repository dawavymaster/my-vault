---
title: "Queue bursts and bounded work"
tags: [development, performance]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Queue bursts and bounded work

Related: [Discipline index](INDEX.md) · [Event frequency and work scheduling](Event%20frequency%20and%20work%20scheduling.md) · [Graceful visual quality tiers](Graceful%20visual%20quality%20tiers.md) · [Performance budgets from repeatable scenes](../../../14%20Studio%20Production/Knowledge/Concepts/Performance%20budgets%20from%20repeatable%20scenes.md)

A queue is not automatically an optimization. It can smooth computation while allowing work to accumulate faster than it is completed. Define what happens when the queue is full, when an entry becomes obsolete and when its owner disappears. Separate essential state from optional presentation so the system does not spend its next frame rendering effects for a fight that already ended.

The MicroProfiler's task timing views provide a way to inspect recurring work and bursts. [MicroProfiler modes](https://create.roblox.com/docs/performance-optimization/microprofiler/modes) Use them to investigate a proposed bounded queue rather than assuming the budget is safe. Record queue depth, oldest-entry age and discarded work alongside frame time. A small per-frame cost can hide an ever-growing delay if only CPU duration is measured.

Construct a burst scenario with simultaneous character spawns, effect requests or menu updates, depending on the subsystem. Then remove half the owners before their requests finish. The queue should reject obsolete entries and converge toward empty after the burst ends. Authoritative outcomes require a separate correctness strategy; never silently discard damage or persistent rewards to meet a cosmetic budget. For optional work, choose a fallback that preserves the main signal, such as fewer decorative layers. Compare the player's observed result with the intended priority order and document whether throughput or latency is the actual limiting factor.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
