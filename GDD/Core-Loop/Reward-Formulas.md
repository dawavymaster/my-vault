---
title: "Core Loop — 5.3 Reward Formulas"
created: 2026-11-02
type: design
status: draft
tags:
  - gdd
  - game-design
  - economy
---

# 5.3 Reward Formulas

## TL;DR
- `Scrap = Σ node_value × DepthMult (1.0/1.8/3.0) × CrewBonus (+8%/extra member) × ExtractBonus (1.10 clean)`.
- Loot is instanced per player; materials split 70% personal / 30% crew pool.
- Upgrade cost `400 × tier^1.6 × 1.5^n`, n = 1..5.

**Expedition [[Currencies-and-Resources|Scrap]] reward:**
```
Scrap = Σ(node_value) × DepthMult × CrewBonus × ExtractBonus
DepthMult    = {Shallows 1.0, Midstorm 1.8, Eye Wall 3.0}
CrewBonus    = 1 + 0.08 × (crew_size − 1)        # 4-player = 1.24
ExtractBonus = 1.10 if clean extraction else 1.0
```

**Per-player loot is instanced:** each player sees their own drops from shared nodes (no loot stealing). [[Currencies-and-Resources|Materials]] have a **personal + crew pool** split:
- 70% personal (goes to whoever harvested it)
- 30% crew pool (split evenly at debrief), so support roles still earn

**Upgrade cost curve (Scrap):**
`UpgradeCost(tier, n) = 400 × tier^1.6 × 1.5^n` for n = 1..5

| Tier | +1 | +3 | +5 | Total +0→+5 |
|---|---|---|---|---|
| I | 600 | 1,350 | 3,038 | ~7,900 |
| III | 3,480 | 7,829 | 17,616 | ~45,900 |
| V | 7,880 | 17,729 | 39,890 | ~103,900 |

---

## Related
- Parent: [[Economy]]
- Hub: [[GDD/Core-Loop]]

## LihFolk References
- [[Drop Tables Rarity and Pity Systems]]
- [[Rarity Ladders and Drop Pacing Math]]
- [[RNG Drops and Luck Systems]]
