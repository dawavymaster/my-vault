---
title: "Core Loop — 5.5 Player Market (Trading)"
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

# 5.5 Player Market (Trading)

## TL;DR
- Only materials and tradeable cosmetics trade; gear is bound on craft.
- 1% listing fee, 8% sale tax, ±60% price bands on a 7-day average, 20 listings/day.
- Needs account age 3 days + Level 10; direct trades limited to friends/crew 7+ days, 10/day.

| Rule | Value | Reason |
|---|---|---|
| What can be traded | Raw/refined **materials** and **cosmetic items marked tradeable** | Gear is bound on craft, which keeps power earned |
| Venue | Market Stall (Island T3+) and hub Bazaar | Market access is a progression reward |
| Listing fee | 1% (non-refundable) | Stops listing spam |
| Sale tax | 8% | Main transaction sink |
| Price bands | ±60% around a 7-day rolling average | Limits manipulation and real-money-trading laundering |
| Daily listing limit | 20 listings | Anti-bot |
| Account age requirement | 3 days + Player Level 10 | Anti-alt / anti-bot |
| Direct trade (player-to-player) | Same crew or friends for 7+ days; both confirm; limited to 10 trades/day | Social trading with abuse protection |

---

## Related
- Parent: [[Economy]]
- Hub: [[GDD/Core-Loop]]

## LihFolk References
- [[Player-Driven Trading Economies]]
- [[Trading Systems Without Duplication]]
- [[Economy Exploits - Dupes Races and Purchase Abuse]]
