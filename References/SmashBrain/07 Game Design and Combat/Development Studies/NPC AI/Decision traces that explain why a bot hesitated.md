---
title: "Decision traces that explain why a bot hesitated"
tags: [development, engineering, npc-ai ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Decision traces that explain why a bot hesitated

## SMASH production guidance

An AI that pauses can be waiting legally, lacking a route, respecting a movement owner or simply stuck. Record a compact decision trace with current goal, perceived target, action eligibility, movement owner, route revision and the reason for the last choice. A reason such as target hidden is much more useful than a generic idle state.

Keep traces bounded and inspectable per actor. High-rate raw position logs can bury the decision that matters and create unnecessary overhead. Record transitions and sampled measurements, with a short recent history available for a reproduced incident. Include personality and policy versions so different runs can be compared meaningfully.

A failure occurs when debug visualization uses the target's real hidden position, giving the reviewer the impression that the bot knew more than its perception system did. Display the bot's belief separately from ground truth. Another is measuring total stationary time without excluding recovery, guard and cinematic states, misclassifying intentional behavior as navigation failure.

Validate the trace with deliberately constructed cases: blocked route, expired memory, pending parry, unsupported grapple and lost movement ownership. Check that the reason code matches the actual policy branch and that tracing can be disabled without changing decisions. This is a proposed observability design; no live AI traces or new performance samples were collected in this written expansion.

Basis: Instrumentation supports diagnosis of runtime work and timing. [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [NPC AI](INDEX.md), [Bot perception with honest last-known information](Bot%20perception%20with%20honest%20last-known%20information.md), [Stuck recovery with escalating safe choices](Stuck%20recovery%20with%20escalating%20safe%20choices.md), [An arena AI regression matrix across maps and lifecycles](An%20arena%20AI%20regression%20matrix%20across%20maps%20and%20lifecycles.md), [Evidence levels for reference studies](../../../14%20Studio%20Production/Knowledge/Concepts/Evidence%20levels%20for%20reference%20studies.md)
