---
title: "Ending a session without punishment"
tags: [development, product, game-design ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Ending a session without punishment

A satisfying session needs a clean stopping point. After a round, players should understand what they earned, what remains optional and whether they are ready for another match. Treat the return to the lobby as part of the game loop rather than an opportunity to pile unrelated prompts onto an exhausted player.

For SMASH, a proposed exit review should distinguish unclaimed presentation from ungranted ownership. A player who leaves during a reward animation should not lose an already earned result merely because the celebration did not finish. The exact persistence behavior must be verified in current code before promising it in UI.

Failure cases include an automatic next-round admission hidden behind results, a daily streak message that frames an ordinary break as failure, or a purchase offer that appears where the player expected a continue button. These patterns can make apparent engagement come from confusion rather than voluntary enjoyment.

Validate the end-of-round flow with a player who wants another match, one who wants to inspect progress and one who wants to stop immediately. Include disconnects during rewards and a full collection with no new unlock. Ask each person what is safely retained and what action happens next. Design for an honest answer even when the player chooses to leave; future goals should invite a return without threatening earned progress.

Research basis: [Roblox — Core loops](https://create.roblox.com/docs/production/game-design/core-loops) — interaction, repeated actions and progression are related design layers; [Roblox — Monetization guidelines](https://create.roblox.com/docs/production/monetization) — purchase presentation must be honest and avoid misleading pressure. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Game design index](INDEX.md), [Ties and results that explain themselves](Ties%20and%20results%20that%20explain%20themselves.md), [Player choice and avoidable friction](Player%20choice%20and%20avoidable%20friction.md), [Mastery goals beyond ownership](Mastery%20goals%20beyond%20ownership.md)
