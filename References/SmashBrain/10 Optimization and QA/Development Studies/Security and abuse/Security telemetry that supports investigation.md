---
title: "Security telemetry that supports investigation"
tags: [development, engineering, security-and-abuse ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Security telemetry that supports investigation

## SMASH production guidance

Security logs should explain why a consequential request was refused without becoming a second attack surface. Record a compact reason code, actor session, operation category, policy version and relevant server-observed facts. Avoid dumping arbitrary payloads, credentials or full profiles. Separate malformed requests from plausible-but-suspicious behavior so routine bugs do not look like confirmed cheating.

Use bounded counters and sampled traces for high-volume events. An attacker should not be able to fill storage simply by triggering rejection logs. Correlate signals over a meaningful session window, and retain enough context to distinguish authored movement, server stalls and actual impossible actions. The absence of a log is not proof that an action was legitimate if sampling or service failure could omit it.

A failure occurs when one new validation rule causes a spike in rejections after a normal client update. Without schema and rule versions, investigators may blame users rather than a compatibility bug. Another is a noisy low-confidence signal overwhelming stronger evidence from economy inconsistencies.

Validate the logging path with known valid, invalid and ambiguous scenarios. Check that records can reconstruct a decision and that redaction works. Compare rejection rates before and after a rule change in an isolated rollout plan. No players were investigated or classified by this research; the proposed telemetry exists to make future decisions explainable and reversible.

Basis: Detection rules should be versioned and evaluated as evidence. [Server-side detection and consequencing](https://create.roblox.com/docs/scripting/security/server-side-detection). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Security and abuse](INDEX.md), [Rate limits that reflect operation cost](Rate%20limits%20that%20reflect%20operation%20cost.md), [Proportional enforcement and false-positive recovery](Proportional%20enforcement%20and%20false-positive%20recovery.md), [Network observability with action correlation](../../../09%20Physics%20and%20Networking/Development%20Studies/Networking/Network%20observability%20with%20action%20correlation.md), [Evidence levels for reference studies](../../../14%20Studio%20Production/Knowledge/Concepts/Evidence%20levels%20for%20reference%20studies.md)
