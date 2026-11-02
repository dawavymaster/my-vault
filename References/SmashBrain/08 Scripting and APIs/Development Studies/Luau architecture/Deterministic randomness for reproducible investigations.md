---
title: "Deterministic randomness for reproducible investigations"
tags: [development, engineering, luau-architecture ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Deterministic randomness for reproducible investigations

## SMASH production guidance

Random behavior is useful for bot personalities, patrol variation and pack outcomes, but uncontrolled random consumption makes failures hard to reproduce. For investigations, inject a random source into the policy being tested and record a seed with the relevant configuration version. This lets a developer replay a selection sequence without replacing production randomness or exposing economic outcomes to clients.

Separate random streams by responsibility. A new cosmetic spark should not alter the next bot hero roll simply because both consume one shared generator. A deterministic policy harness can use a fixed stream, while production economy outcomes remain server-owned and are recorded as durable results. Never reroll a purchase merely because the reveal animation restarted.

The failure case is treating a seed as enough to reproduce the entire simulation. Different scheduling, candidate order or configuration can change which draws are consumed. Record stable candidate ordering, input state and policy version with the seed. Full physics replay is a different and much harder claim.

Validate eligibility separately from probability. Confirm impossible choices are rejected, then run repeatable samples to investigate the distribution and duplicate-avoidance behavior. A small sample cannot establish exact odds, and a large sample does not repair an incorrect policy. For pack research, retain the owner's approved tier weights and distinguish those local requirements from any proposed test machinery.

Basis: Explicit interfaces can represent an injected random source. [Luau type system](https://luau.org/types/). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Luau architecture](INDEX.md), [Pure policy functions for roster and reward rules](Pure%20policy%20functions%20for%20roster%20and%20reward%20rules.md), [Immutable move configuration and runtime state](Immutable%20move%20configuration%20and%20runtime%20state.md), [Test seams that exercise policy without cloning the game](Test%20seams%20that%20exercise%20policy%20without%20cloning%20the%20game.md), [Daily shop and character packs](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Daily%20shop%20and%20character%20packs.md)
