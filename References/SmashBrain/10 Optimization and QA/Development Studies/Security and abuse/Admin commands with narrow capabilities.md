---
title: "Admin commands with narrow capabilities"
tags: [development, engineering, security-and-abuse ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Admin commands with narrow capabilities

## SMASH production guidance

An admin panel should expose a small allowlist of operations with explicit arguments and permissions. Hiding the panel or using an obscure remote name does not protect the server endpoint. Authenticate the caller using current server-owned policy, validate the specific operation, and scope its target and impact before execution.

Separate read-only inspection, temporary session changes and persistent economy changes. A staff member allowed to inspect an actor need not automatically receive arbitrary script execution or unrestricted data writes. Give consequential operations an audit identity and a clear result, and route them through the same validated services used by ordinary gameplay where possible.

A failure occurs when a generic command accepts a function name or instance path supplied by the client and resolves it dynamically. Another is trusting an OwnerAdmin attribute that the client uses only for display. The latest owner-approved staff list must drive authorization; historical names removed from access should not survive in a second hardcoded table.

Validate each command as an ordinary user, an authorized staff identity and a stale session. Exercise malformed arguments, invalid targets and repeated execution. Confirm a rejected command produces no partial mutation. This research does not authorize changing staff access, executing admin actions or installing new tools; it defines the review criteria for a future explicitly requested admin audit.

Basis: Permissions must be checked before shared-state mutations. [Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Security and abuse](INDEX.md), [Release and entitlement gates on the server](Release%20and%20entitlement%20gates%20on%20the%20server.md), [Security telemetry that supports investigation](Security%20telemetry%20that%20supports%20investigation.md), [Incident containment without destroying evidence](Incident%20containment%20without%20destroying%20evidence.md), [Admin tools](../../../08%20Scripting%20and%20APIs/SMASH%20Production/Admin%20tools.md)
