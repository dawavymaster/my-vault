---
title: "Client and server bottleneck separation"
tags: [development, performance]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Client and server bottleneck separation

Related: [Discipline index](INDEX.md) · [CPU attribution before code rewrites](CPU%20attribution%20before%20code%20rewrites.md) · [Network payload and audience cost](Network%20payload%20and%20audience%20cost.md) · [Remotes and events](../../../09%20Physics%20and%20Networking/SMASH%20Production/Remotes%20and%20events.md)

A player may report “lag” when the camera stutters, attacks resolve late, other players jump between positions or the UI freezes. These symptoms need different investigations. Write down what continued to update during the failure and whether all participants experienced it together. This first distinction prevents treating a server workload problem as a graphics setting issue.

Roblox exposes separate client and server diagnostics through its performance tools. [Identify performance issues](https://create.roblox.com/docs/performance-optimization/identify) Use that separation to align observations: capture client frame behavior, server work and event timing for the same scenario. A smooth local camera does not establish that authoritative outcomes are timely, and a healthy server does not establish that a low-end phone renders a crowded fight well.

In a controlled test, vary visual load while holding server actions stable, then vary server participants or requests while keeping one client's view similar. Record the scope of the slowdown. Network conditions form another variable and should be changed deliberately rather than mixed into every experiment. Use this evidence to assign the next fix to the responsible subsystem. Do not weaken server validation or change combat outcomes to hide delayed feedback. The review should explain both which side is constrained and which user-facing symptom improves when the suspected work is reduced.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
