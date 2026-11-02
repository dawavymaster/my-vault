---
title: "Hints that respond to demonstrated difficulty"
tags: [development, product, player-onboarding ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Hints that respond to demonstrated difficulty

A hint should answer a likely confusion at the moment it becomes relevant. Elapsed time alone cannot distinguish a stuck player from someone exploring the lobby or talking with friends. Combine the current task, attempted actions and visible state when deciding whether a hint would help.

For SMASH, propose one hint per identifiable problem: readiness uncertainty, invalid Q target, missed attack or unclaimed confirmed reward. Keep hints dismissible and suppress them during high-attention combat moments. A returning player who has already demonstrated the action should not receive the same basic instruction every session.

Failure cases include a bouncing arrow pointing to a control hidden by another panel, an outdated hint surviving a hero change, or several systems each deciding their message is urgent. A hint can even cause the error it tries to solve if it obscures the target or steals an input.

Validate hint timing through observed attempts and player explanations, not an arbitrary universal delay. Test an experienced player who explores slowly, a novice who presses quickly and someone who changes devices. Record the hint's trigger, cancellation and completion conditions. The result should be a small assistance rule with an understandable purpose, plus evidence needed for future tuning; it should not become a permanent layer of visual noise.

Research basis: [Roblox — Onboarding techniques](https://create.roblox.com/docs/production/game-design/onboarding-techniques) — contextual instruction and timed hints are onboarding techniques; [Roblox — UI and UX design](https://create.roblox.com/docs/production/game-design/ui-ux-design) — information hierarchy should support the current player decision. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Player onboarding index](INDEX.md), [Cooldown hints and failed attempts](Cooldown%20hints%20and%20failed%20attempts.md), [Skipping and resuming instruction safely](Skipping%20and%20resuming%20instruction%20safely.md), [The first actionable moment](The%20first%20actionable%20moment.md)
