---
title: "Core Loop — 5.2 Faucets & Sinks"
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

# 5.2 Faucets & Sinks

## TL;DR
- Faucets: salvage, contracts, vaults/Wardens, passive production, NPC sell-back.
- Sinks: crafting fees, upgrades, island tiers, repairs, 8% market tax, consumables, loss on wipe.

```mermaid
flowchart LR
  subgraph Faucets
    F1[Salvage nodes]
    F2[Contracts]
    F3[Vaults & Wardens]
    F4[Passive production]
    F5[NPC sell-back]
  end
  subgraph Wallet["Player wallet / storage"]
    S[Scrap]
    M[Materials]
  end
  subgraph Sinks
    K1[Crafting fees]
    K2[Upgrades +1..+5]
    K3[Island tiers & decor]
    K4[Repairs / durability]
    K5[Market tax 8%]
    K6[Consumables]
    K7[Loss on wipe]
  end
  F1 & F2 & F3 & F4 & F5 --> S & M
  S & M --> K1 & K2 & K3 & K4 & K5 & K6 & K7
```

| Sink | Type | Share of total Scrap sunk (target) | Purpose |
|---|---|---|---|
| Island construction & decor | Progression / vanity | 35% | Main long-term sink; decor is endless |
| Gear upgrades | Progression | 25% | Rising costs per upgrade level |
| Crafting fees | Progression | 15% | Ties [[Currencies-and-Resources\|Scrap]] to material use |
| Repairs | Maintenance | 10% | Scales with depth (risk = cost) |
| Consumables | Tactical | 10% | Bombs, flares, med-kits |
| Market tax | Transaction | 5% | Curbs flipping, removes currency |

**Health rule:** across the whole player base, **Scrap sunk ÷ Scrap created should stay between 0.85 and 0.95** over a rolling 2 weeks. Below 0.8 means inflation is building; above 1.0 means players feel poor.

---

## Related
- Parent: [[Economy]]
- Hub: [[GDD/Core-Loop]]

## LihFolk References
- [[Economy Inflation Sinks and Faucets Math]]
- [[Simulating an Economy Before Launch]]
