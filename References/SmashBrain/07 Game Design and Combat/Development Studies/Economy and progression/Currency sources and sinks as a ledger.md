---
title: "Currency sources and sinks as a ledger"
tags: [development, product, economy-and-progression ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Currency sources and sinks as a ledger

An economy cannot be understood from shop prices alone. Build a ledger of every way Credits enter and leave a player's balance, including round rewards, quests, purchases, duplicate compensation and administrative grants. Label which entries are ordinary play, paid acquisition, corrections or exceptional access.

For SMASH research, use historical notes to locate the relevant systems, then verify current rules before assigning amounts. The ledger should describe the reason for each entry and whether it can repeat. A cosmetic purchase is a sink, while a duplicate refund returns currency; treating both as spending obscures the actual net effect.

Failure cases include a quest awarding both through its claim button and a round-completion handler, a bot reward bypassing an intended restriction, or an old compensation path remaining active after a migration. A healthy-looking average balance can hide players who earn nothing and players accumulating currency through an unintended loop.

Validate with a set of fictional account histories and reconcile opening balance plus inflows minus outflows to closing balance. Include a canceled purchase, duplicate reward, delayed grant and reconnect. The output should be a transparent economic model and a list of uncertain rules. Do not tune prices to absorb an unexplained surplus until the source of that surplus is understood.

Research basis: [Roblox — Balance virtual economies](https://create.roblox.com/docs/production/game-design/balance-virtual-economies) — resource sources, sinks and expected value support economy planning; [Roblox — Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary) — server validation is required for consequential client requests. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Economy and progression index](INDEX.md), [Reward grants independent of reveal animation](Reward%20grants%20independent%20of%20reveal%20animation.md), [Session earning pace and reachable goals](Session%20earning%20pace%20and%20reachable%20goals.md), [Economic scenarios before price changes](Economic%20scenarios%20before%20price%20changes.md)
