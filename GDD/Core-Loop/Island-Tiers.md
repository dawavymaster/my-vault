---
title: "Core Loop — 4.4 T4 — Island Tiers (shared crew base)"
created: 2026-11-02
type: design
status: draft
implemented_by:
  - src/server/Services/ProgressionService.luau
tags:
  - gdd
  - game-design
  - progression
---

# 4.4 T4 — Island Tiers (shared crew base)

## TL;DR
- Shared crew base, T1 Outpost → T5 Stormspire; each tier costs Scrap + a material + a level/Rep gate.
- Tiers unlock crafting stations and visibly change the island.
- Passive production capped at 8 h of storage.

The island is the **visible** progression (Pillar 3). Each crew can share one **Crew Island**; solo players have a personal island that can merge into a crew island.

| Island Tier | Requirements | Unlocks | Visual change |
|---|---|---|---|
| T1 Outpost | Tutorial | Workbench, 1 storage crate, dock | Tents, a single dock |
| T2 Homestead | 5k [[Currencies-and-Resources\|Scrap]] + 200 Stormglass + Player Lv 8 | Forge, Refinery (passive), 2nd dock | Wooden structures, windmill |
| T3 Village | 25k Scrap + 300 Aethersteel + Rep 3 | Aether Lathe, Market Stall, crew trophy hall | Stone buildings, lanterns |
| T4 Citadel | 90k Scrap + 150 Warden Alloy + Rep 5 | Relic Foundry, Skyport (fast-travel), garden | Towers, banners |
| T5 Stormspire | 250k Scrap + 50 Eye Shards + Rep 7 | Storm Crucible, Squall Lightning Rod (weekly bonus) | Floating spire, storm aura |

**Passive production** (Refinery, Garden) converts raw materials over real time. Output is capped by storage (8 hours worth) so players are pulled back without being punished for missing a day.

---

## Related
- Parent: [[Multi-Tier-Progression]]
- Pacing: [[Progression-Pacing-Targets]]
- Hub: [[GDD/Core-Loop]]

## LihFolk References
- [[Pricing Curves and Upgrade Costs]]
- [[Grid Placement and Player Building Systems]]
