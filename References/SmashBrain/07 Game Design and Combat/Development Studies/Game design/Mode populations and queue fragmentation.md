---
title: "Mode populations and queue fragmentation"
tags: [development, product, game-design ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Mode populations and queue fragmentation

Additional modes can reduce the number of suitable opponents available in each existing mode. For SMASH, assess a proposed mode as a population commitment as well as a ruleset. List the minimum useful social situation: an enjoyable duel, a team fight with complementary roles, or a free-for-all with enough independent threats. Do not invent a universal concurrency threshold.

Before building a new queue, consider whether the desired variation can be demonstrated within an existing authorized test setup. A temporary rule card or paper scenario can expose whether the distinction changes decisions or merely changes the score label. Keep public availability separate from internal experiments and the owner's release list.

A failure case is a team mode that routinely begins with uneven participation, while the lobby advertises a fair competitive match. Filling spaces with bots may preserve activity but does not automatically preserve the social promise. Another failure is splitting friends across queues without explaining the transition.

Investigate arrivals, departures and ready-state behavior through a small state table. Include one player, uneven teams, friends joining late, and everyone leaving during a vote. Review whether each state has an honest explanation and a reversible choice. The outcome should be a launch condition or a reason to defer, not a claim that extra mode count inherently increases retention.

Research basis: [Roblox — Prototyping](https://create.roblox.com/docs/production/game-design/prototyping) — narrow prototypes investigate rules and edge cases. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Game design index](INDEX.md), [Bot participation as a player contract](Bot%20participation%20as%20a%20player%20contract.md), [Party skill gaps and shared fun](Party%20skill%20gaps%20and%20shared%20fun.md), [Round phases as player promises](Round%20phases%20as%20player%20promises.md)
