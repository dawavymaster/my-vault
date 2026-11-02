---
title: "Spectator information and combat boundaries"
tags: [development, product, game-design ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Spectator information and combat boundaries

Spectating can help players learn, but a spectator interface can expose information unavailable to active fighters. Decide what a non-participant may see: public health, hero identity, score, or private cooldowns and targeting intent. In a casual arena the appropriate answer may differ from a future competitive mode, so do not assume one universal policy.

A SMASH design proposal should separate watching from controlling. A spectator selecting the next camera subject must not also trigger a gameplay action, ready toggle or purchase. Preserve a clear return route to the lobby and explain when the spectator can join a round. The existing camera rules remain the baseline until a scoped change is approved.

Failure cases include spectating through obstructing walls in a way that helps a teammate, revealing hidden opponents, or retaining a cinematic camera after its subject despawns. Even without deliberate abuse, a spectator can misinterpret a camera transition as a teleport or move mechanic.

Validate with a knowledge table comparing active player, teammate and spectator views. Walk through death, subject departure, map transition and G playback. Ask an observer to identify who they are watching and whether they can act. Document any information advantage as a deliberate mode decision, then verify implementation later; camera polish alone cannot resolve an undefined information boundary.

Research basis: [Roblox — Input Action System](https://create.roblox.com/docs/input/input-action-system) — input contexts can be prioritized, enabled and disabled; [Riot — Clarity in League](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/) — recognition, effect hierarchy and hitbox readability are clarity concerns. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Game design index](INDEX.md), [Round phases as player promises](Round%20phases%20as%20player%20promises.md), [Party skill gaps and shared fun](Party%20skill%20gaps%20and%20shared%20fun.md), [Novelty versus learned combat language](Novelty%20versus%20learned%20combat%20language.md)
