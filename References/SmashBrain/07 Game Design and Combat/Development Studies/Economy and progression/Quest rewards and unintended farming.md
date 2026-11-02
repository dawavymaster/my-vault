---
title: "Quest rewards and unintended farming"
tags: [development, product, economy-and-progression ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Quest rewards and unintended farming

A quest is also an incentive applied to the arena. The easiest way to complete it may differ from the behavior its designer intended. Before choosing a reward, examine whether the objective encourages ordinary combat, deliberate learning or repetitive exploitation of a safe situation.

For SMASH, distinguish participation, verified contribution and mastery objectives. A task to use an ability can reward empty casts; a task to damage opponents can encourage farming one cooperative target. Current anti-repeat rules and bot handling need verification before any new objective is proposed. Keep quests compatible with G-only stun and knockdown.

Failure cases include players ignoring the round objective to farm a counter, needing an unavailable hero, or repeatedly rejoining to reset an easy task. A high-value weekly reward can magnify a small counting bug into a major currency source. Penalizing all unusual play is not a good substitute for an objective that measures the intended action.

Validate each quest with an honest route, a shortcut route and a cooperative farming route. Estimate effort for each, then ask whether the fastest route teaches useful behavior. Include players with small collections and limited session time. Record what event proves completion and how duplicate delivery is prevented. Tune reward value only after the objective's meaning and reachable audience are clear.

Research basis: [Roblox — Introduction to quest design](https://create.roblox.com/docs/production/game-design/introduction-to-quest-design) — quests combine objectives, quantities and rewards; [Roblox — Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary) — server validation is required for consequential client requests. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Economy and progression index](INDEX.md), [Currency sources and sinks as a ledger](Currency%20sources%20and%20sinks%20as%20a%20ledger.md), [Mastery progression without combat inflation](Mastery%20progression%20without%20combat%20inflation.md), [Season progression and realistic commitment](Season%20progression%20and%20realistic%20commitment.md)
