---
title: "Cooldown hints and failed attempts"
tags: [development, product, player-onboarding ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Cooldown hints and failed attempts

Repeatedly pressing an unavailable action can mean the player does not understand cooldowns, cannot see the state, or expected a different target condition. Treat these as separate possibilities. An onboarding hint should explain the actual reason for failure instead of assuming every repeated input is ignorance.

For SMASH, a proposed hint can point to the existing ability card and name the current state: recovering, no valid target or unavailable in this phase. Keep the approved card style and exact baseline text values. Current cooldown values need live verification before any duration is taught.

Failure cases include displaying “wait” for an invalid grapple target, showing a ready animation before the server accepts activation, or repeating a hint so often that it masks the fight. A player who understands the cooldown may still press early to buffer an action; the tutorial must not misclassify that intention automatically.

Validate with observation and a short follow-up question about what the player expected. Compare repeated presses in several contexts rather than using a single counter. Test whether the proposed explanation changes the next attempt appropriately. Include the moment a cooldown completes while another state still blocks activation. The goal is an honest reason and a useful next action, not a lecture about every internal restriction or a global timing change.

Research basis: [Roblox — Onboarding techniques](https://create.roblox.com/docs/production/game-design/onboarding-techniques) — contextual instruction and timed hints are onboarding techniques; [Roblox — UI and UX design](https://create.roblox.com/docs/production/game-design/ui-ux-design) — information hierarchy should support the current player decision. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Player onboarding index](INDEX.md), [Contextual Q movement instruction](Contextual%20Q%20movement%20instruction.md), [Teaching regular attacks and confirmed outcomes](Teaching%20regular%20attacks%20and%20confirmed%20outcomes.md), [Hints that respond to demonstrated difficulty](Hints%20that%20respond%20to%20demonstrated%20difficulty.md)
