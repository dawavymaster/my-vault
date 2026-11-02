---
title: "Networking - Zap and Blink code generators over ByteNet and Packet"
tags: [tools, research, campaign-2026-10-25, luau, networking, library]
date: 2026-10-25
---

# Networking - Zap and Blink code generators over ByteNet and Packet

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
- **Zap** (red-blox, v0.6.29, 2026-06-23) and **Blink** (1Axen, v0.18.9, 2026-09-19) are **schema compilers**. You write a network schema and they generate typed, buffer-packed remote code. Zap has a rewrite in progress on a separate branch.
- **ByteNet:** buffer remotes. Prerelease only, the newest being v0.4.3 from 2024.
- **Packet (Suphi):** v1.7, distributed as a store asset. Users reported vulnerabilities in 2025, and the changelog says only "Fixed vulnerability".
- **Red:** archived 2025-12-23.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [Zap](https://github.com/red-blox/zap) | v0.6.29 (2026-06-23) | 2026-10-25 |
| [Zap docs](https://zap.redblox.dev/) | docs | 2026-10-25 |
| [Blink](https://github.com/1Axen/blink) | v0.18.9 (2026-09-19) | 2026-10-25 |
| [ByteNet](https://github.com/ffrostfall/ByteNet) | v0.4.3 prerelease (2024-03-10) | 2026-10-25 |
| [Packet thread](https://devforum.roblox.com/t/packet-networking-library/3573907) | v1.7 | 2026-10-25 |

## Maintenance, license and cost
All MIT and free. Zap and Blink are CLI tools (Rust and Luau respectively) that can be pinned with Rokit.

## How it plugs into SMASH
SMASH today is a Studio-authored place of versioned scripts (for example `CombatAssist088`, `ClockSync150`; see [Code map](../../../08%20Scripting%20and%20APIs/SMASH%20Production/Code%20map.md)), with no Wally/Rojo package tree in production. Any library enters as a **vendored ModuleScript in a disposable place first**, never as a live rewrite.

1. **Measure before choosing.** Use the `smash-networking` agent with the prior [Network Simulator note](../../../10%20Optimization%20and%20QA/Tool%20Research/Roblox%20Engineering%20and%20Optimization/Candidates/05%20Network%20Simulator%20-%20asymmetric%20latency%20and%20recovery.md). Only if remote bandwidth is a measured bottleneck (for example, many-player hit events) does buffer packing matter.
2. **If it is:** pilot **Blink** on one high-frequency event (such as hit confirmations). It generates plain Luau, so there is no runtime dependency, and output can be committed as a ModuleScript.
3. **Avoid** Packet (unresolved vulnerability history), Red (archived) and ByteNet (stale prerelease).

## Risks
- Generated code becomes a build step.
- Schema and code drift.
- Premature optimisation.
- A network library with an exploit history.

## Verdict
**pilot** Blink only after a measured bandwidth problem. Otherwise **skip**.

## Destination witness (prove before adopting)
In a 4-client Studio test, record Network Stats kB/s for 30 seconds of combat with the current remote and then with the Blink-generated one, under identical conditions. Pass when there is a measurable reduction and no behaviour difference in the hit log.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
