---
title: "Core Loop — 5.6 NPC Vendors (price floor & ceiling)"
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

# 5.6 NPC Vendors (price floor & ceiling)

## TL;DR
- NPCs buy any material at 40% of baseline (price floor).
- NPCs sell only Tier I–II materials at 250% of baseline (price ceiling).

- **Sell-back:** NPCs buy any material at **40%** of its baseline value. This sets a floor that protects new players from crashed prices.
- **Buy:** NPCs sell *Tier I–II* materials only, at **250%** of baseline. This caps prices for basic goods and is never efficient enough to replace playing.

---

## Related
- Parent: [[Economy]]
- Hub: [[GDD/Core-Loop]]

## LihFolk References
- [[Pricing Curves and Upgrade Costs]]
- [[Pricing and Store Design]]
