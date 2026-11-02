---
title: "Core Loop — 4.3 T3 — Gear Tiers (the main power axis)"
created: 2026-11-02
type: design
status: draft
tags:
  - gdd
  - game-design
  - progression
---

# 4.3 T3 — Gear Tiers (the main power axis)

## TL;DR
- Five tiers (Scrapforged 100 → Squall-born 280 Item Power), each needing a material and an island station.
- `ItemPower = TierBase × (1 + 0.04 × UpgradeLevel)`, +0..+5; a +5 stays just below the next tier.
- Gear Score = average Item Power; recommended per depth (100–280).

| Gear Tier | Name | Item Power | Material required | Station required | Zone source |
|---|---|---|---|---|---|
| I | Scrapforged | 100 | Rustplate | Workbench (Island T1) | [[Expedition-Session-Loop\|Shallows]] |
| II | Tempered | 130 | Stormglass | Forge (Island T2) | Shallows / Midstorm |
| III | Aether-bound | 170 | Aethersteel | Aether Lathe (Island T3) | Midstorm |
| IV | Relic-touched | 220 | Warden Alloy | Relic Foundry (Island T4) | Eye Wall |
| V | Squall-born | 280 | Eye Shards | Storm Crucible (Island T5) | Eye Wall (Wardens) |

**Each item also has upgrade levels +0 to +5 within its tier:**
`ItemPower = TierBase × (1 + 0.04 × UpgradeLevel)` → a +5 item is worth ~20% more, slightly below the next tier's base, so moving up a tier is always a meaningful jump.

**Gear slots:** Cutter (harvest tool) · Sidearm · Grapple · Frame (armor) · Pack (haul capacity) · Skiff Engine · Skiff Hull

**Gear Score** = average Item Power across slots, used for matchmaking recommendations and zone difficulty hints.

| Zone depth | Recommended Gear Score |
|---|---|
| Shallows | 100–130 |
| Midstorm | 140–190 |
| Eye Wall | 200–280 |

---

## Related
- Bridges: [[DataStore-Protocol]]
- Parent: [[Multi-Tier-Progression]]
- Pacing: [[Progression-Pacing-Targets]]
- Hub: [[GDD/Core-Loop]]

## LihFolk References
- [[Rarity Ladders and Drop Pacing Math]]
- [[Tools and Inventory Systems]]
