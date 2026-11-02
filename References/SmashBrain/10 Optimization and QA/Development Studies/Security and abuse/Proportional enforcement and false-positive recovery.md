---
title: "Proportional enforcement and false-positive recovery"
tags: [development, engineering, security-and-abuse ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Proportional enforcement and false-positive recovery

## SMASH production guidance

A rejected action and a banned account are very different consequences. First prevent the invalid effect: refuse the grant, discard the command or restore a safe authoritative state. Escalate only when evidence and impact justify it. Define how a mistaken decision can be reviewed and reversed before enabling an automated consequence.

Separate high-confidence protocol violations from uncertain heuristics. A malformed purchase cannot be accepted, but a movement anomaly may reflect an approved hero ability, lag or a server bug. Repeated signals can strengthen a case, yet several correlated symptoms of one bug are not independent proof. Keep rule versions and context available for review.

A failure occurs when a single timing threshold permanently penalizes skilled players or users with unstable connections. Another is changing thresholds without monitoring the resulting consequence rate, making a deployment bug look like a sudden cheating wave. Temporary restrictions and focused mitigation can reduce harm while preserving a path to correction.

Validate the policy against recorded synthetic scenarios representing legitimate edge cases and clear invalid actions. Review what each consequence protects and how long it lasts. Confirm that an appeal or correction can locate the relevant evidence without exposing private data. This note proposes an enforcement design process; it does not authorize kicks, bans, access changes or any action against real players.

Basis: Roblox recommends proportional responses and multiple evidence signals. [Server-side detection and consequencing](https://create.roblox.com/docs/scripting/security/server-side-detection). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Security and abuse](INDEX.md), [Movement anomaly checks with authored-motion context](Movement%20anomaly%20checks%20with%20authored-motion%20context.md), [Security telemetry that supports investigation](Security%20telemetry%20that%20supports%20investigation.md), [Incident containment without destroying evidence](Incident%20containment%20without%20destroying%20evidence.md), [Admin tools](../../../08%20Scripting%20and%20APIs/SMASH%20Production/Admin%20tools.md)
