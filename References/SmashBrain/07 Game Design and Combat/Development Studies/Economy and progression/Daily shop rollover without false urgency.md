---
title: "Daily shop rollover without false urgency"
tags: [development, product, economy-and-progression ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Daily shop rollover without false urgency

A rotating shop timer should describe an actual availability boundary. Roblox's monetization guidance rejects inaccurate countdowns and false scarcity. For SMASH, the historical daily rotation is a useful case to investigate because a client may remain in the shop while the server advances to a new inventory. [Monetization guidance](https://create.roblox.com/docs/production/monetization).

Define the offer identity, displayed end time and what happens to an attempted purchase at the boundary. A proposed design should refresh the available items coherently and explain when an offer is no longer valid. Keep already-owned items available through collection even if they leave today's sale list.

Failure cases include the timer reaching zero and restarting for the same supposedly expiring offer, a stale card charging for a different item, or a player losing access to an owned skin because its sale window ended. A countdown can also dominate the page and pressure a decision the player has not had time to understand.

Validate just before, at and after rollover, including a delayed request and a reconnect. Check both the visible card and the accepted item identifier. Ask a reviewer whether the timer means sale availability, ownership expiry or reward claim expiry. If those meanings can be confused, change the explanation before adding a stronger animation or urgency label.

Research basis: [Roblox — Monetization guidelines](https://create.roblox.com/docs/production/monetization) — purchase presentation must be honest and avoid misleading pressure; [Roblox — Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary) — server validation is required for consequential client requests. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Economy and progression index](INDEX.md), [Displayed prices and managed pricing](Displayed%20prices%20and%20managed%20pricing.md), [Owned content and catalog migrations](Owned%20content%20and%20catalog%20migrations.md), [Bundle value and truthful comparisons](Bundle%20value%20and%20truthful%20comparisons.md)
