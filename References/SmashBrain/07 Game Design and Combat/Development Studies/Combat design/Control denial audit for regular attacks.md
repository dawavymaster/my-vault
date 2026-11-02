---
title: "Control denial audit for regular attacks"
tags: [development, product, combat-design ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Control denial audit for regular attacks

The G-only stun and knockdown rule must be evaluated by effect, not by variable name. A regular move can violate the intended experience without setting a field named Stunned: overlapping slows, forced facing, blocked inputs or repeated animation ownership can collectively remove meaningful control. Begin the audit with what the defender can actually do.

For each X, C, V and basic attack path, list movement changes, action restrictions, camera changes and expiry conditions. The owner's short-tail punch slowdown remains a specific constraint to inspect, not permission to redesign its strength. Separate visible recoil from mechanics that prevent movement or actions.

Failure cases include a slow being refreshed indefinitely by several attackers, a character death skipping the restoration path, or a regular hit inheriting a knockdown flag from a shared G helper. A cosmetic reaction can also appear like a knockdown even when the controls technically remain active, creating misleading expectations.

Validate with a defender attempting movement, defense and an otherwise available action throughout repeated contacts. Include multiple attackers and transitions through death, respawn and round end. Record both accepted inputs and visible responses. The pass criterion is the owner’s actual control boundary, supported by current-code inspection; renaming a debuff or shortening an undocumented lock is not sufficient evidence of compliance.

Research basis: [Roblox — Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary) — server validation is required for consequential client requests; [Riot — Quick Gameplay Thoughts, September 1, 2022](https://www.leagueoflegends.com/en-us/news/dev/quick-gameplay-thoughts-9-1/) — exciting player moments can conflict with opponent counterplay. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Combat design index](INDEX.md), [Outnumbered fights and stacked pressure](Outnumbered%20fights%20and%20stacked%20pressure.md), [Hit stop without hidden gameplay locks](Hit%20stop%20without%20hidden%20gameplay%20locks.md), [Recovery windows that remain actionable](Recovery%20windows%20that%20remain%20actionable.md)

<!-- development:bridge -->
## Cross-discipline consequence

[Bots use the same combat policy through an adapter](../NPC%20AI/Bots%20use%20the%20same%20combat%20policy%20through%20an%20adapter.md) — Bots must obey the same control-effect policy as human actors.
<!-- /development:bridge -->
