---
title: "Test seams that exercise policy without cloning the game"
tags: [development, engineering, luau-architecture ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Test seams that exercise policy without cloning the game

## SMASH production guidance

A useful test seam isolates a real decision while preserving the contract used by production. Inject a clock, random source, actor lookup or persistence adapter only where the system already needs that dependency. Avoid building a second combat implementation inside tests; it can agree with itself while the live game behaves differently.

For SMASH, begin with high-risk invariants: only G produces stun or knockdown, bot replacement does not inherit inventory, stale actions cannot hit a respawn, and one confirmed outcome produces at most one reward. Pure policy tests cover combinations quickly. Integration tests then verify the actual adapters use those policies and respect the engine lifecycle.

A misleading failure is a test that asserts a private helper was called, even though the player's behavior is wrong. Prefer observable results such as health change, cooldown acceptance, reward receipt and resource cleanup. A fake clock must preserve the same ordering assumptions as the production clock; advancing it should not magically complete asynchronous engine work.

Plan a layered investigation: static checks, deterministic policy cases, isolated engine scenarios and multi-client play. Keep evidence labels precise at each layer. A source inspection is not a runtime pass, and one local client does not verify remote presentation. Future implementation should add only tests that cover meaningful risks, not a large mirror of every line of code.

Basis: Studio provides distinct client/server and multiplayer test modes. [Studio testing modes](https://create.roblox.com/docs/studio/testing-modes). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Luau architecture](INDEX.md), [Pure policy functions for roster and reward rules](Pure%20policy%20functions%20for%20roster%20and%20reward%20rules.md), [Deterministic randomness for reproducible investigations](Deterministic%20randomness%20for%20reproducible%20investigations.md), [Versioned schemas for shared payloads](Versioned%20schemas%20for%20shared%20payloads.md), [Evidence levels for reference studies](../../../14%20Studio%20Production/Knowledge/Concepts/Evidence%20levels%20for%20reference%20studies.md)
