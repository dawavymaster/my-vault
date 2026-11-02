---
title: "Core Loop — 4.2 T2 — Player Level (1–50)"
created: 2026-11-02
type: design
status: draft
tags:
  - gdd
  - game-design
  - progression
---

# 4.2 T2 — Player Level (1–50)

## TL;DR
- Levels 1–50 with `XP_to_next(L) = round(250 × L^1.45)`; cap ≈ 470 expeditions.
- Levels unlock options (slots, depth access, mastery, prestige), never raw stats.

**XP curve:**
`XP_to_next(L) = round(250 × L^1.45)`

| Level | XP to next | Cumulative XP | ≈ Expeditions* | Unlock |
|---|---|---|---|---|
| 1 | 250 | 0 | — | Basic loadout |
| 5 | 2,579 | 4,029 | ~3 | 2nd consumable slot |
| 10 | 7,046 | 25,314 | ~15 | Midstorm access (with Rep 2) |
| 20 | 19,250 | 147,628 | ~65 | 3rd consumable slot, crew leader tools |
| 30 | 34,655 | 407,151 | ~150 | Eye Wall access (with Rep 4) |
| 40 | 52,593 | 832,513 | ~280 | Mastery system unlocks |
| 50 | — (cap) | 1,447,198 | ~470 | Prestige available |

\*Cumulative XP = total needed to reach that level. Expedition counts assume ~1,500 XP per expedition early on, rising to ~3,500 at higher depths.

> [!note] Design rule
> Player level **never increases raw stats**. It unlocks *options* (slots, contracts, cosmetics) so high-level players can join low-level friends without breaking balance.

---

## Related
- Bridges: [[DataStore-Protocol]]
- Parent: [[Multi-Tier-Progression]]
- Pacing: [[Progression-Pacing-Targets]]
- Hub: [[GDD/Core-Loop]]

## LihFolk References
- [[Progression Levels and Unlocks]]
- [[Pricing Curves and Upgrade Costs]]
