---
title: "Combat intent as the network contract"
tags: [development, engineering, networking ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Combat intent as the network contract

## SMASH production guidance

A client knows what the player tried to do, while the server owns whether that action is legal. Design a combat request around intent: command identifier, input phase, actor generation and the minimal aim information the move needs. Resolve the hero, move definition, cooldown, target eligibility and damage from authoritative state. Do not accept a client-created damage result and attempt to sanitize it afterward.

In SMASH, a held ability needs a distinction between press and release, while Q needs the approved dash or grapple path for the selected hero. These are separate command variants, not a generic table that can name any server function. Keep source-slot identity attached to the accepted command so the G-only control rule survives every adapter.

The failure case is a legitimate-looking command arriving after the player changed hero or respawned. If the server checks only the current hero, an old release can trigger a different ability. Bind the request to its actor and action generation, reject stale context, and return a compact outcome identifier for presentation reconciliation.

Validate the boundary with ordinary input, unknown commands, stale generations, repeated releases, missing aim and attempts to supply unauthorized result fields. Record why each request was accepted or rejected. Inspect the existing Request remote before a future change; the historical remote map is a starting point, not proof of the current payload shape.

Basis: Server validation must cover client-triggered actions. [Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Networking](INDEX.md), [Sequence numbers and action identity](Sequence%20numbers%20and%20action%20identity.md), [Prediction that can be corrected without duplicate effects](Prediction%20that%20can%20be%20corrected%20without%20duplicate%20effects.md), [Versioned schemas for shared payloads](../../../08%20Scripting%20and%20APIs/Development%20Studies/Luau%20architecture/Versioned%20schemas%20for%20shared%20payloads.md), [Remotes and events](../../SMASH%20Production/Remotes%20and%20events.md)
