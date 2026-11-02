---
title: "Payload design before compression"
tags: [development, engineering, networking ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Payload design before compression

## SMASH production guidance

The cheapest network field is one the receiver does not need. Start payload optimization by documenting the consumer: what decision or visual does each field enable? Replace repeated descriptive strings with stable approved identifiers where that improves clarity, but retain a schema that can be diagnosed. Do not transmit entire actor tables, asset catalogues or nested configuration with every cast.

Prefer explicit units and bounded shapes over clever packing at the outset. A direction, start time and effect identifier may be sufficient for a deterministic cosmetic presentation; target health and inventory are not needed for that purpose. If quantization is proposed, measure its visible error at combat distances and near boundary conditions such as grazing a wall.

A failure is compressing two subtly different concepts into the same field, such as using zero both for no target and a valid identifier. Another is assuming a locally created Instance will be meaningful to the server. Stable identifiers need a resolver that handles missing or retired objects without binding them to the wrong generation.

Validate encoding and decoding with minimum, maximum, absent and invalid values, then compare semantic outcomes with the uncompressed representation. Measure actual traffic in representative fights before adopting a more complex format. A compact payload that hides important validation information can cost more engineering time and fairness than the bandwidth it saves.

Basis: Nonreplicated instance references may not cross the boundary usefully. [Remote events and callbacks](https://create.roblox.com/docs/scripting/events/remote). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Networking](INDEX.md), [Versioned schemas for shared payloads](../../../08%20Scripting%20and%20APIs/Development%20Studies/Luau%20architecture/Versioned%20schemas%20for%20shared%20payloads.md), [Bandwidth budgets based on scene consequences](Bandwidth%20budgets%20based%20on%20scene%20consequences.md), [Actor generations prevent stale network actions](Actor%20generations%20prevent%20stale%20network%20actions.md), [Remotes and events](../../SMASH%20Production/Remotes%20and%20events.md)

<!-- development:bridge -->
## Cross-discipline consequence

[Structural validation before expensive work](../../../10%20Optimization%20and%20QA/Development%20Studies/Security%20and%20abuse/Structural%20validation%20before%20expensive%20work.md) — Payload contracts determine what can be bounded and validated before costly processing.
<!-- /development:bridge -->
