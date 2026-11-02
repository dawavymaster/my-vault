---
title: "Core Loop — 5.1 Currencies & Resources"
created: 2026-11-02
type: design
status: draft
implemented_by:
  - src/shared/EconomyManager.luau
tags:
  - gdd
  - game-design
  - economy
---

# 5.1 Currencies & Resources

## TL;DR
- Scrap (soft, account-bound), Materials (tradeable), Blueprint Fragments, per-faction Reputation, Crew Tokens (2,000/week cap), Aether (premium).
- Only Materials trade on the player market.

| Resource | Type | Earned from | Spent on | Tradeable? | Cap |
|---|---|---|---|---|---|
| **Scrap** | Soft currency | Every salvage, contract, selling to NPC | Crafting fees, island construction, repairs, NPC shop | No (account-bound) | None |
| **Materials** (Rustplate, Stormglass, etc.) | Crafting resources | Expeditions, refining | Crafting, upgrades, island tiers | **Yes** (player market) | Storage-limited |
| **Blueprint Fragments** | Unlock resource | Vaults, contracts, Wardens | Combine 5 → blueprint | No | — |
| **[[Reputation-and-Zones\|Reputation]]** | Progress currency (per faction) | Contracts | Not spent — threshold based | No | — |
| **Crew Tokens** | Social currency | Group expeditions, reviving, teaching new players | Crew cosmetics, crew island decor | No | 2,000/week earn cap |
| **Aether (premium)** | Hard currency | Purchase; small amounts from season track | Cosmetics, season premium track, convenience | No | — |

---

## Related
- Bridges: [[DataStore-Protocol]]
- Parent: [[Economy]]
- Hub: [[GDD/Core-Loop]]

## LihFolk References
- [[Currency Architecture - Soft Hard and Event Currencies]]
- [[Economies and Currencies]]
