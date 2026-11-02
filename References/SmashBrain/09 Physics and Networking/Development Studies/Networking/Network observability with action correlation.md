---
title: "Network observability with action correlation"
tags: [development, engineering, networking ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Network observability with action correlation

## SMASH production guidance

A report that a punch felt delayed is difficult to investigate without connecting input, acceptance, resolution and presentation. Use an action identifier across those stages and log compact milestones in a diagnostic build. Distinguish client send time, server receipt, server decision and client confirmation; these timestamps belong to different clock domains until aligned deliberately.

Measure distributions and worst relevant cases, not only average ping. A mostly stable connection with occasional large bursts can damage fighting-game readability more than a modest consistent delay. Separate rejected commands from lost or unobserved confirmations. Track stale-generation rejection, duplicate suppression, snapshot recovery and correction magnitude as different outcomes.

A failure is logging every aim sample indefinitely, creating more load and sensitive data than the investigation needs. Sample high-rate events, keep bounded recent traces and redact payload contents that do not explain the issue. Diagnostic records should include schema and policy versions so an older trace is not compared blindly with new behavior.

Validate the telemetry itself using a known delayed request and a deliberately duplicated message. Check that the trace reconstructs the actual order and that missing milestones are represented as unknown rather than zero duration. Compare profiler captures with network traces to separate server computation from transit and client rendering. Instrumentation should answer a production question, not become a permanent unbounded archive.

Basis: Profiling helps distinguish computation from other elapsed time. [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Networking](INDEX.md), [Clock domains for cooldowns deadlines and presentation](Clock%20domains%20for%20cooldowns%20deadlines%20and%20presentation.md), [A latency laboratory for combat disagreements](A%20latency%20laboratory%20for%20combat%20disagreements.md), [Bandwidth budgets based on scene consequences](Bandwidth%20budgets%20based%20on%20scene%20consequences.md), [Evidence levels for reference studies](../../../14%20Studio%20Production/Knowledge/Concepts/Evidence%20levels%20for%20reference%20studies.md)
