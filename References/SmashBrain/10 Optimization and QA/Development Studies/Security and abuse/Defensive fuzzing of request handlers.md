---
title: "Defensive fuzzing of request handlers"
tags: [development, engineering, security-and-abuse ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Defensive fuzzing of request handlers

## SMASH production guidance

A request handler should fail predictably for inputs that ordinary UI never generates. Build a local defensive harness that calls the validation layer with bounded malformed cases and observes rejection, execution cost and side effects. Keep it confined to owned test code and isolated data; do not probe public servers or other games.

Generate cases from the schema: missing fields, wrong types, unexpected keys, boundary numbers, stale generations and duplicate identities. Include structured combinations such as a valid command with an invalid target or a valid offer with an unavailable profile. The goal is to discover inconsistent assumptions between validation stages, not merely accumulate a large random test count.

A failure of the harness is using the same helper to generate expected results and validate the implementation, allowing the same mistake on both sides. Define independent invariants: rejected inputs leave health, balance, ownership and cooldown state unchanged; processing remains bounded; accepted inputs match approved policy. Capture the smallest failing case for diagnosis.

Run targeted regression cases after a fix and broaden only when new risk appears. Combine pure validator tests with selected engine integration scenarios because fake Instances and real destroyed Instances exercise different paths. No fuzzing was executed against live SMASH scripts during this research pass; the deliverable is a concrete future test method.

Basis: Untrusted request data requires layered validation. [Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Security and abuse](INDEX.md), [Structural validation before expensive work](Structural%20validation%20before%20expensive%20work.md), [Finite numbers units and range validation](Finite%20numbers%20units%20and%20range%20validation.md), [Test seams that exercise policy without cloning the game](../../../08%20Scripting%20and%20APIs/Development%20Studies/Luau%20architecture/Test%20seams%20that%20exercise%20policy%20without%20cloning%20the%20game.md), [Controlled comparisons and useful conclusions](../../../14%20Studio%20Production/Knowledge/Concepts/Controlled%20comparisons%20and%20useful%20conclusions.md)
