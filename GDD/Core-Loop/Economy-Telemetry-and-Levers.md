---
title: "Core Loop — 5.8 Economy Telemetry & Levers"
created: 2026-11-02
type: design
status: draft
tags:
  - gdd
  - game-design
  - economy
---

# 5.8 Economy Telemetry & Levers

## TL;DR
- Signals with thresholds and the lever to pull for each: sink/faucet < 0.8, material price −40% or +80%, rising median Scrap, top 1% holding > 30%.

| Signal | Threshold | Lever |
|---|---|---|
| Sink/faucet ratio < 0.8 | 2 weeks | Add a decor drop, temporary upgrade discount event (which encourages spending), raise repair costs at depth |
| Market price of a material ↓ 40% in 7 days | — | Add a contract that consumes it; raise its use in crafting recipes |
| Market price ↑ 80% | — | Raise drop rate in its biome; weekend "rich vein" event |
| Median [[Currencies-and-Resources\|Scrap]] held per player rising every week | 4 weeks | New sink content (island decor set) |
| Top 1% hold > 30% of all Scrap | — | Investigate bots or exploits; add luxury sinks |

---

## Related
- Parent: [[Economy]]
- Hub: [[GDD/Core-Loop]]

## LihFolk References
- [[Economy Telemetry and Balancing Live]]
- [[Feature Flags and Staged Rollouts]]
- [[Global State and Live Config]]
