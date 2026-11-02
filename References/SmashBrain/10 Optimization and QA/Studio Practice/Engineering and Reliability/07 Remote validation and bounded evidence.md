---
title: "Remote validation and bounded evidence"
tags: [studio-practice, engineering, reliability, original-synthesis]
date: 2026-10-24
status: researched-production-guidance
implementation: false
---

# Remote validation and bounded evidence

## Evidence and scope

Roblox's **Securing the client-server boundary** requires contextual, structural, value, and rate validation. It treats nonfinite numbers and client-triggered instance events as relevant risks, and warns against arbitrary client-directed server mutations. [Official documentation](https://create.roblox.com/docs/scripting/security/client-server-boundary).

Review mode: remote validation, targeting, rate limiting, client-triggered instances, and client-relay sections read. No exploitation of a public game, live attack traffic, or security test was performed. The following is an original review protocol for authorized isolated development.

## Original SMASH adaptation: validate a small request, derive the consequence

The client should request a known action in a known context. The server resolves the permitted definition, actor, timing, resource state, and consequence. Prefer a compact move identifier and bounded intent fields over a caller-supplied damage amount, target list, animation path, or arbitrary instance to delete. A strict type annotation helps developers but does not validate untrusted runtime data.

Make the validator reject cheaply before expensive work. Begin with payload shape and size, permitted identifiers, finite numeric components, current actor identity, and a coarse request budget. Then evaluate contextual eligibility and any necessary geometric checks. Do not run a costly world query merely to discover that the move identifier was invalid. Avoid logging an entire malicious payload, which can turn rejection into another resource problem.

Check every component of spatial values, not only one coordinate. A Vector3 can have a valid X component and an invalid Y or Z. Reject impossible magnitudes before normalizing direction vectors; define what happens for a zero vector. Bound nested data rather than recursively traversing arbitrarily deep caller structures. The most secure accepted payload is often smaller than the broad generic interface an assistant initially proposes.

## Concrete scenario: a valid move identifier in the wrong life

An attacker sends an ability request while alive, then respawns before a delayed continuation runs. The move identifier is legitimate, the player is legitimate, and the payload types are correct. The request is still stale for the new actor. Carry the actor generation through admission, asynchronous work, and commitment. Revalidate the relevant state immediately before consequences rather than treating the first check as permanent authorization.

Now repeat the same request identity. The system needs a defined duplicate policy. A single-hit action should not gain an extra commitment because delivery was duplicated. A legitimately repeated move needs a fresh admitted action and must satisfy its normal conditions. Preserve the project's current scoped M1, parry, and X/C/V control permissions; neither a generic anti-cheat template nor an old blanket G-only note determines today's legal behavior.

Cosmetic relays need validation too. A server that simply rebroadcasts arbitrary effect requests can let one client impose camera shake, sound, or expensive particles on everyone. Resolve effects from approved definitions, select relevant recipients, and enforce a bounded frequency. This protects visual readability and client performance even when no health value is involved.

## Evidence that helps without becoming noise

Use reason codes such as unknown move, stale actor, invalid value, unavailable resource, duplicate request, or rate budget exceeded. Aggregate counts over a bounded interval. Preserve a small sample sufficient to diagnose a defect, with sensitive fields omitted. A spike in rejections can indicate a broken client version rather than malicious behavior, so do not automatically equate a validation failure with a cheating verdict.

Failure signatures include rejected traffic consuming more CPU than accepted traffic, errors only on one coordinate axis, old-character requests affecting a new spawn, repeated visual impacts without extra damage, and a feature becoming unavailable after normal rapid input. Each points toward a different boundary problem and should not be addressed with an indiscriminate global cooldown.

## Acceptance checks and Claude handoff

Build an isolated request matrix covering malformed shape, oversize values, nonfinite components, stale generations, duplicate identities, valid boundary values, and legitimate bursts. Verify both rejection and acceptance. The server should remain responsive and the correct legitimate move should still work after the rejected request.

Ask Claude to show the accepted schema, the order of checks, and a table of rejection reasons before adding code. Require a concise explanation of what the server derives independently. Security should be reviewable from the interface and evidence, rather than inferred from a function named `ValidateEverything`.

Related: [Save fencing](06%20Save%20fencing%20and%20durable%20awards.md) · [Causal journals](02%20First%20divergence%20and%20causal%20journals.md) · [Physics ownership](08%20Assembly%20physics%20and%20ownership%20transitions.md) · [Index](INDEX.md).
