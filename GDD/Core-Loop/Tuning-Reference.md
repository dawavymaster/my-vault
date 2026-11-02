---
title: "Core Loop — 10. Tuning Reference"
created: 2026-11-02
type: design
status: draft
tags:
  - gdd
  - game-design
  - tuning
---

# 10. Tuning Reference

## TL;DR
- One table of every tunable number (XP curve, upgrade costs, depth multipliers, splits, taxes, timers) linking to its source section.

| Parameter | Value | Section |
|---|---|---|
| XP curve | `250 × L^1.45` | [[Player-Level]] |
| Item Power per upgrade | +4% per level, max +5 | [[Gear-Tiers]] |
| Upgrade cost | `400 × tier^1.6 × 1.5^n` | [[Reward-Formulas]] |
| Depth multipliers | 1.0 / 1.8 / 3.0 | [[Reward-Formulas]] |
| Crew bonus | +8% per extra member | [[Reward-Formulas]] |
| Loot split | 70% personal / 30% crew | [[Reward-Formulas]] |
| Wipe insurance | 20% unbanked commons | [[Expedition-Session-Loop]] |
| Market tax / listing fee | 8% / 1% | [[Player-Market]] |
| NPC sell-back / buy | 40% / 250% of baseline | [[NPC-Vendors]] |
| Sink/faucet target | 0.85–0.95 | [[Faucets-and-Sinks]] |
| Downed timer / revive | 45 s / 4 s (2.5 s Medic) | [[Cooperative-Mechanics]] |
| Reconnect window | 120 s | [[Network-and-Technical-Requirements]] |

---

## Related
- Hub: [[GDD/Core-Loop]]

## LihFolk References
- [[Balancing with Spreadsheets and Data]]
- [[Data and Config Pipeline - Spreadsheets to Game]]
