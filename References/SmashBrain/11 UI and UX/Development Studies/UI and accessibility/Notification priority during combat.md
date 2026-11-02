---
title: "Notification priority during combat"
tags: [development, product, ui-and-accessibility ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Notification priority during combat

Every notification competes with the opponent for attention. Define a priority order before adding more celebratory UI. Survival information, a state-changing interruption and a reward announcement have different urgency. A message that can wait until results should not obscure the moment a fighter regains control after G.

For SMASH, propose a small notification policy using the existing comic callout language and owner limit on starburst clutter. Each event needs a display condition, maximum concurrency, replacement rule and safe dismissal behavior. Queueing everything indefinitely is not a solution; stale messages can become misleading after a round changes.

Failure cases include an ultimate-ready callout covering a target, several quest completions taking turns during a duel, or an outdated purchase success message appearing after the player has switched heroes. A low-priority animation can also capture focus and consume an intended combat input.

Validate a deliberately busy event sequence: damage, assist, quest progress, ultimate readiness and round end close together. Review which message survives and whether its meaning remains current. Test normal and reduced-motion presentation. Ask players to recount the important state changes after viewing the sequence. A successful proposal preserves the critical information while allowing less urgent progress to be reviewed later, without changing the actual reward or combat rules.

Research basis: [Roblox — UI and UX design](https://create.roblox.com/docs/production/game-design/ui-ux-design) — information hierarchy should support the current player decision; [Riot — Clarity in League](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/) — recognition, effect hierarchy and hitbox readability are clarity concerns. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [UI and accessibility index](INDEX.md), [Safe areas and combat control reservations](Safe%20areas%20and%20combat%20control%20reservations.md), [Reduced motion with equivalent information](Reduced%20motion%20with%20equivalent%20information.md), [Health trails and truthful damage reading](Health%20trails%20and%20truthful%20damage%20reading.md)
