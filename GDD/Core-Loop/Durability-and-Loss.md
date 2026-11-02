---
title: "Core Loop — 5.4 Durability & Loss"
created: 2026-11-02
type: design
status: draft
tags:
  - gdd
  - game-design
  - economy
---

# 5.4 Durability & Loss

## TL;DR
- Durability loss: 3/6/10% per expedition by depth, 5% when downed, 25% on crew wipe.
- At 0% an item works at 50% until repaired; it never breaks.
- Repair = `ItemPower × 2 × missing_durability%` Scrap.

| Event | Durability loss |
|---|---|
| Per expedition ([[Expedition-Session-Loop\|Shallows]] / Midstorm / Eye Wall) | 3% / 6% / 10% |
| Downed | 5% |
| Crew wipe | 25% |
| 0% durability | Item works at 50% effectiveness until repaired (it never breaks permanently) |

Repair cost = `ItemPower × 2 × missing_durability%` [[Currencies-and-Resources|Scrap]]. This is a steady, predictable sink tied to how risky the player chooses to be.

---

## Related
- Parent: [[Economy]]
- Hub: [[GDD/Core-Loop]]

## LihFolk References
- [[Economy Inflation Sinks and Faucets Math]]
- [[Saved Inventory End to End]]
