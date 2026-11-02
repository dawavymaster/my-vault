---
title: "Security and abuse development research"
tags: [index, development, engineering]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Security and abuse

These notes answer distinct production questions for SMASH Universe. They are researched guidance, not installed changes. Follow current owner rules, inspect current scripts before any future implementation, and preserve only-G stun/knockdown, approved locomotion and the Theme089/Inked Steel UI. Proposed validation scenarios have not been run.

## Review the trust boundary

Trace every reachable request and reject malformed or excessive work before consequence.

- [A trust map for every consequential action](A%20trust%20map%20for%20every%20consequential%20action.md)
- [Structural validation before expensive work](Structural%20validation%20before%20expensive%20work.md)
- [Finite numbers units and range validation](Finite%20numbers%20units%20and%20range%20validation.md)
- [Rate limits that reflect operation cost](Rate%20limits%20that%20reflect%20operation%20cost.md)
- [World interactions need the same trust boundary](World%20interactions%20need%20the%20same%20trust%20boundary.md)

## Protect game rules and value

Preserve approved hero behavior while validating eligibility, physical plausibility and settlement.

- [Release and entitlement gates on the server](Release%20and%20entitlement%20gates%20on%20the%20server.md)
- [Hit plausibility beyond a claimed target](Hit%20plausibility%20beyond%20a%20claimed%20target.md)
- [Movement anomaly checks with authored-motion context](Movement%20anomaly%20checks%20with%20authored-motion%20context.md)
- [Economy validation from catalogue to committed grant](Economy%20validation%20from%20catalogue%20to%20committed%20grant.md)
- [Replay resistance for claims and completions](Replay%20resistance%20for%20claims%20and%20completions.md)

## Constrain privileged surfaces

Use narrow permissions and reviewed data flow for administration, external services and user content.

- [Admin commands with narrow capabilities](Admin%20commands%20with%20narrow%20capabilities.md)
- [Secrets and external-service boundaries](Secrets%20and%20external-service%20boundaries.md)
- [Third-party scripts and asset dependency review](Third-party%20scripts%20and%20asset%20dependency%20review.md)
- [User text filtering and authored-content review](User%20text%20filtering%20and%20authored-content%20review.md)

## Investigate and recover

Build explainable evidence and reversible responses; these notes authorize no actions against players.

- [Security telemetry that supports investigation](Security%20telemetry%20that%20supports%20investigation.md)
- [Proportional enforcement and false-positive recovery](Proportional%20enforcement%20and%20false-positive%20recovery.md)
- [Defensive fuzzing of request handlers](Defensive%20fuzzing%20of%20request%20handlers.md)
- [Incident containment without destroying evidence](Incident%20containment%20without%20destroying%20evidence.md)

## Evidence boundary

Official source links in each note establish narrowly stated platform capabilities. The proposed architecture, failure analysis and validation scenarios are original SMASH applications. Existing game notes supply dated context and must be compared with current scripts before implementation. No new runtime passes, service transactions, downloads or game changes are claimed.

Primary references used in this discipline: [Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary), [Script capabilities](https://create.roblox.com/docs/scripting/capabilities), [Server-side detection and consequencing](https://create.roblox.com/docs/scripting/security/server-side-detection), [Text filtering](https://create.roblox.com/docs/ui/text-filtering), [Network ownership](https://create.roblox.com/docs/physics/network-ownership), [Secrets stores](https://create.roblox.com/docs/cloud-services/secrets), [Security and cheat mitigation tactics](https://create.roblox.com/docs/scripting/security/security-tactics), [GlobalDataStore reference](https://create.roblox.com/docs/reference/engine/classes/GlobalDataStore), [Data store versioning listing and caching](https://create.roblox.com/docs/cloud-services/data-stores/versioning-listing-and-caching).

Related: [Development research](../../../14%20Studio%20Production/Knowledge/Development/INDEX.md), [Production pipeline and constraints](../../../14%20Studio%20Production/Knowledge/Topics/Production%20pipeline%20and%20constraints.md)

<!-- development:specialist -->
## Specialist and cross-discipline work

[Security and Abuse Specialist](../../../14%20Studio%20Production/Agents/Security%20and%20Abuse%20Specialist.md) applies this research with focused retrieval, deliverables and a competency challenge. Use [Production routes](../../../14%20Studio%20Production/Knowledge/Development/Production%20routes.md) when a problem spans multiple disciplines.
<!-- /development:specialist -->
