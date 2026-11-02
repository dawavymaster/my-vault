---
title: "Structural validation before expensive work"
tags: [development, engineering, security-and-abuse ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Structural validation before expensive work

## SMASH production guidance

Reject malformed requests before they trigger searches, asset loads, raycasts or persistence calls. Define an allowlist of commands and a bounded shape for each payload. Check actual value types, permitted keys, collection lengths and nesting before interpreting meaning. Do not let a table with fields named ClassName and Parent masquerade as an engine Instance.

For SMASH's command dispatch, use separate validators for a simple button press, held release, aim update and shop operation. Unknown fields should be either deliberately ignored or rejected according to the versioned schema, never accidentally forwarded to a privileged helper. Resolve approved identifiers against server-owned definitions after structural checks pass.

A failure is an otherwise valid string containing enough data to make logging or pattern matching expensive. Another is a deeply nested table that passes a superficial type check but overwhelms a recursive validator. Put cheap bounds first and avoid unbounded traversal of hostile structures. Error reporting should summarize the rejection rather than echoing the whole payload.

Validate with minimal valid inputs and deliberately malformed cases: wrong primitives, fake instances, excessive strings, oversized collections, missing fields and nested surprises. Measure rejection cost under a burst of requests. A rejection path that performs more work than an accepted command can itself become an abuse target.

Basis: Type and structure validation should precede consequential use. [Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Security and abuse](INDEX.md), [Finite numbers units and range validation](Finite%20numbers%20units%20and%20range%20validation.md), [Rate limits that reflect operation cost](Rate%20limits%20that%20reflect%20operation%20cost.md), [Versioned schemas for shared payloads](../../../08%20Scripting%20and%20APIs/Development%20Studies/Luau%20architecture/Versioned%20schemas%20for%20shared%20payloads.md), [Remotes and events](../../../09%20Physics%20and%20Networking/SMASH%20Production/Remotes%20and%20events.md)

<!-- development:bridge -->
## Cross-discipline consequence

[Payload design before compression](../../../09%20Physics%20and%20Networking/Development%20Studies/Networking/Payload%20design%20before%20compression.md) — Payload contracts determine what can be bounded and validated before costly processing.
<!-- /development:bridge -->
