---
title: "Bot participation as a player contract"
tags: [development, product, game-design ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Bot participation as a player contract

Bots can maintain an active arena, but their presence changes what a match result means. Product design must specify whether bots are practice partners, ordinary score participants, or temporary population fillers. Historical SMASH notes describe filler bots and owner-approved active pursuit; future research should preserve those intentions while verifying current replacement and reward behavior.

Do not equate human-looking names with human skill or social presence. A proposed clarity review should examine whether players can understand the match composition and whether replacing a bot changes their immediate tactical situation. The bot's account identity, combatant identity and any human progression record must remain conceptually separate.

Failure cases include a bot carrying an impossible hero selection, a human inheriting a bot's score, or repeated bot defeats becoming the easiest reward route. An aggressively pursuing bot can also spoil a new player's first lesson if it attacks before the player understands the arena state.

Validate substitutions during pursuit, damage attribution, G targeting and results. Observe whether a human joining causes a visible disappearance that players mistake for a combat mechanic. Run the design walkthrough with an empty server and a nearly full one. The desired outcome is a stable explanation of participation and replacement, plus a list of code paths requiring later verification; it is not a recommendation to conceal bots more convincingly.

Research basis: [Roblox — Prototyping](https://create.roblox.com/docs/production/game-design/prototyping) — narrow prototypes investigate rules and edge cases; [Roblox — Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary) — server validation is required for consequential client requests. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Game design index](INDEX.md), [Mode populations and queue fragmentation](Mode%20populations%20and%20queue%20fragmentation.md), [Participation and contribution rewards](Participation%20and%20contribution%20rewards.md), [Late join expectations and fair starts](Late%20join%20expectations%20and%20fair%20starts.md)
