---
title: "Rate limits that reflect operation cost"
tags: [development, engineering, security-and-abuse ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Rate limits that reflect operation cost

## SMASH production guidance

Cooldowns and rate limits answer different questions. A cooldown controls approved gameplay frequency; a rate limiter protects the server from too much request work, including rejected requests. Apply inexpensive per-player and per-operation limits before costly validation, then enforce the actual move cooldown through authoritative combat state.

Weight operations by consequence and cost. An aim sample, a purchase request and an asset lookup should not share one undifferentiated counter. Allow reasonable bursts for legitimate input patterns without allowing sustained expensive spam. Keep server-wide backpressure as a separate protection when many clients act at once, and clean up limiter state when a session ends.

A failure occurs when rejected requests bypass accounting, so an attacker floods invalid hero identifiers and forces repeated catalogue work. Another is a global limiter that lets one noisy user starve everyone else's guard or menu action. Scope limits carefully and make rejection reasons visible to diagnostics without teaching clients private enforcement thresholds.

Validate normal rapid input, held-button behavior, duplicate packets, reconnects and synthetic bursts in an isolated harness. Measure both accepted gameplay cadence and CPU spent rejecting excess requests. Avoid treating a platform remote throttle as sufficient application protection. Internal thresholds need measured justification and should not silently alter the owner's approved cooldowns or input feel.

Basis: Server-side rate limiting mitigates abusive request volume. [Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Security and abuse](INDEX.md), [Structural validation before expensive work](Structural%20validation%20before%20expensive%20work.md), [Request budgets and service backpressure](../../../09%20Physics%20and%20Networking/Development%20Studies/Data%20and%20services/Request%20budgets%20and%20service%20backpressure.md), [Security telemetry that supports investigation](Security%20telemetry%20that%20supports%20investigation.md), [Remotes and events](../../../09%20Physics%20and%20Networking/SMASH%20Production/Remotes%20and%20events.md)
