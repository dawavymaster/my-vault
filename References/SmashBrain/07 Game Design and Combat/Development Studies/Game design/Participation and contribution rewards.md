---
title: "Participation and contribution rewards"
tags: [development, product, game-design ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Participation and contribution rewards

An arena can reward useful participation without making the last damaging hit the only meaningful act. Begin by defining which contributions the current mode intends to recognize: verified damage, an assist, survival through active engagement, or completion of the round. These are separate from ownership progression and should not be collapsed into one unexplained number.

For SMASH research, compare a last-hit-only result with a breakdown that acknowledges legitimate contribution. Do not declare a new assist window or payout amount. First inspect the actual attribution rules, especially after a G cinematic, environmental damage or a bot replacement. The interface must describe what the rule actually counts.

The failure case is a reward that teaches the wrong behavior. A player may stop fighting early to preserve a participation condition, farm repeated low-risk contacts, or pursue the same weaker opponent because the system values that more than normal play. Overly generous assist rules can make unrelated bystanders appear responsible for every defeat.

Validate with scripted event histories on paper: two attackers, healing between hits, a disconnect, a late entrant and a round ending during damage resolution. For each, predict the credited player and the visible explanation. Then compare intended incentives with observed choices in a later authorized playtest. Fairness includes both correct arithmetic and a reason players can understand.

Research basis: [Roblox — Introduction to quest design](https://create.roblox.com/docs/production/game-design/introduction-to-quest-design) — quests combine objectives, quantities and rewards; [Roblox — Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary) — server validation is required for consequential client requests. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Game design index](INDEX.md), [Ties and results that explain themselves](Ties%20and%20results%20that%20explain%20themselves.md), [Bot participation as a player contract](Bot%20participation%20as%20a%20player%20contract.md), [Mastery goals beyond ownership](Mastery%20goals%20beyond%20ownership.md)
