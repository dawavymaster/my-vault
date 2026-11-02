---
title: "Contextual Q movement instruction"
tags: [development, product, player-onboarding ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Contextual Q movement instruction

The same action slot can represent different approved movement behaviors. SMASH's Q guidance includes ordinary dashes and grapple exceptions, so a universal “dash forward” tutorial risks teaching the wrong action. Instruction should derive from the selected hero's verified behavior and the actual input device.

A proposed lesson should explain the action's purpose through a movement problem, such as closing or creating distance, without implying that Q deals damage. Grapple heroes need a valid-target explanation consistent with the owner's white-circle requirement. Preserve hero-specific effects and do not introduce generic avatar copies or RMB abilities.

Failure cases include a grapple user repeatedly pressing Q at an invalid surface, a tutorial rewarding movement only in one direction, or a prompt claiming readiness while the action is cooling down. Another is using a damage target to teach a movement-only action, which creates a false expectation about its combat effect.

Validate with ordinary movement and each verified exception. Ask the player to predict the destination before activation and explain why an unavailable attempt failed. Include obstruction, range boundary and a device switch. The lesson succeeds when the player can use the action intentionally in a new position, not merely when the tutorial counter sees a Q press. Any requested mechanical adjustment belongs in a separate combat review.

Research basis: [Roblox — Onboarding techniques](https://create.roblox.com/docs/production/game-design/onboarding-techniques) — contextual instruction and timed hints are onboarding techniques; [Roblox — Input Action System](https://create.roblox.com/docs/input/input-action-system) — input contexts can be prioritized, enabled and disabled. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Player onboarding index](INDEX.md), [Teaching movement while preserving locomotion](Teaching%20movement%20while%20preserving%20locomotion.md), [Cooldown hints and failed attempts](Cooldown%20hints%20and%20failed%20attempts.md), [Choosing a first hero without overload](Choosing%20a%20first%20hero%20without%20overload.md)

<!-- development:bridge -->
## Cross-discipline consequence

[Grapple anchors as authored route opportunities](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Grapple%20anchors%20as%20authored%20route%20opportunities.md) — Instruction depends on the actual eligible geometry and hero movement context.
<!-- /development:bridge -->
