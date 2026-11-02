---
title: "Pure policy functions for roster and reward rules"
tags: [development, engineering, luau-architecture ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Pure policy functions for roster and reward rules

## SMASH production guidance

Rules are easier to verify when a function receives all relevant facts and returns a decision without reaching into the world. A roster eligibility function can consume released heroes, staff permissions and bot exceptions, then return allowed identifiers and reasons. A reward policy can consume a confirmed round outcome and participation facts without modifying a profile itself.

This separation is particularly useful in SMASH because public player eligibility and rare bot appearances are different policies. The historical Darkseid bot exception must not accidentally open that hero to public player selection. Keep identity and audience explicit in the policy input, and retain version-specific reference data rather than scattering special names through generic code.

The failure case is a policy function reading mutable workspace attributes halfway through a decision. A round change can produce a result made from two different phases. Capture a coherent input snapshot and have the mutation layer verify that its generation is still current before applying the decision. Pure calculation alone does not solve stale application.

Validate with table-driven cases covering empty rosters, retired heroes, unknown identifiers, staff access, bots, ordinary users and late round arrivals. Use deterministic random inputs where selection is involved, and inspect the distribution separately from eligibility. A sample of plausible outcomes cannot prove an excluded hero is impossible; the policy must reject it structurally.

Basis: Modules can encapsulate reusable policy functions. [ModuleScript reference](https://create.roblox.com/docs/reference/engine/classes/ModuleScript). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Luau architecture](INDEX.md), [Immutable move configuration and runtime state](Immutable%20move%20configuration%20and%20runtime%20state.md), [Deterministic randomness for reproducible investigations](Deterministic%20randomness%20for%20reproducible%20investigations.md), [Test seams that exercise policy without cloning the game](Test%20seams%20that%20exercise%20policy%20without%20cloning%20the%20game.md), [Public release](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Public%20release.md)
