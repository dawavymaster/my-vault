---
title: "Movement anomaly checks with authored-motion context"
tags: [development, engineering, security-and-abuse ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Movement anomaly checks with authored-motion context

## SMASH production guidance

A speed check that ignores legitimate hero motion will punish the very abilities the game advertises. Build movement plausibility around current action context: ordinary locomotion, approved dash or grapple, authored ability travel, cinematic placement, respawn and server correction. Record the server-authorized transition before interpreting a large displacement as suspicious.

Use several observations rather than one noisy frame. Compare displacement over an appropriate interval, known movement permissions, map bounds and collision context. A missing update or server stall can create a large apparent jump. Mitigation can restore a safe state while evidence is gathered; it need not immediately become a permanent account consequence.

A failure occurs when a diagnostic assumes all heroes share one speed tier, flagging speedsters or a valid Q movement. Another is granting a long blanket exemption after any ability request, letting an attacker request a move and then travel freely. Exemptions should be tied to accepted actions, expected duration and bounded behavior.

Validate each approved movement family, map transitions, falls, lag bursts and a deliberately impossible displacement in an isolated environment. Inspect false positives before enabling enforcement. Preserve current locomotion and hero-specific Q behavior. The research supplies an investigation framework, not a claim that existing players are cheating or that a new movement restriction is authorized.

Basis: Server heuristics are signals rather than conclusive proof. [Server-side detection and consequencing](https://create.roblox.com/docs/scripting/security/server-side-detection). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Security and abuse](INDEX.md), [Physics ownership and gameplay authority](../../../09%20Physics%20and%20Networking/Development%20Studies/Networking/Physics%20ownership%20and%20gameplay%20authority.md), [Security telemetry that supports investigation](Security%20telemetry%20that%20supports%20investigation.md), [Proportional enforcement and false-positive recovery](Proportional%20enforcement%20and%20false-positive%20recovery.md), [Movement and speed tiers](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Movement%20and%20speed%20tiers.md)
