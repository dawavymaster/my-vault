---
title: "Core Loop — 6.3 Difficulty Scaling by Crew Size"
created: 2026-11-02
type: design
status: draft
tags:
  - gdd
  - game-design
  - multiplayer
---

# 6.3 Difficulty Scaling by Crew Size

## TL;DR
- Enemy HP, count, storm rate and loot scale with crew size 1–4 (e.g. solo 0.6× HP, 4-crew 1.2× HP).
- Solo players get a companion drone that auto-banks and revives once per run.

| Crew size | Enemy HP | Enemy count | Storm pressure rate | Loot per player |
|---|---|---|---|---|
| 1 | 0.6× | 0.5× | 0.85× | 1.0× |
| 2 | 0.8× | 0.75× | 0.95× | 1.08× |
| 3 | 1.0× | 1.0× | 1.0× | 1.16× |
| 4 | 1.2× | 1.25× | 1.05× | 1.24× |

Solo players get a **companion drone** (auto-banks small amounts of haul and can revive them once per run) so solo stays viable (Pillar 2).

---

## Related
- Parent: [[Multiplayer-Mechanics]]
- Hub: [[GDD/Core-Loop]]

## LihFolk References
- [[Spawn Director - Credit Budgets and Player-Count Scaling]]
- [[AI Difficulty Tuning - Reaction Time, Aim Error and Fair Misses]]
