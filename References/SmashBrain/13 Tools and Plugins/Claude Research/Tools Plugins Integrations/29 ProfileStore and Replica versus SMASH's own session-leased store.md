---
title: "ProfileStore and Replica versus SMASH's own session-leased store"
tags: [tools, research, campaign-2026-10-25, luau, data, library]
date: 2026-10-25
---

# ProfileStore and Replica versus SMASH's own session-leased store

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
**ProfileStore** (loleris / MadStudio) is the maintained successor to ProfileService. It saves DataStore profiles with session locking. **Replica** is the successor to ReplicaService and replicates server state to clients. Both predecessors now say "no longer supported". Alternatives in the same space:
- **Lapis** (nezuo, 0.3.4): session locking plus migrations.
- **DataStore2:** legacy, with custom licence terms.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [ProfileStore](https://github.com/MadStudioRoblox/ProfileStore) | lm-loleris/profilestore@1.0.3 (date unverified); last push 2025-07-31 | 2026-10-25 |
| [ProfileStore docs](https://madstudioroblox.github.io/ProfileStore/) | docs | 2026-10-25 |
| [Replica](https://github.com/MadStudioRoblox/Replica) | no wally.toml; push 2025-08-07 | 2026-10-25 |
| [Lapis](https://github.com/nezuo/lapis) | nezuo/lapis@0.3.4 | 2026-10-25 |

## Maintenance, license and cost
ProfileStore and Replica are Apache-2.0; Lapis is MIT. All free. ProfileStore and Replica are actively maintained.

## How it plugs into SMASH
SMASH already has a custom profile system ([Data and persistence](../../../09%20Physics%20and%20Networking/SMASH%20Production/Data%20and%20persistence.md)): a 180 s session lease, `UpdateAsync` with write tokens, lease-loss stop and invalid-record refusal. That is the same design ProfileStore implements.

1. **Do not migrate.** Migration risks live player data for no new capability.
2. **Use ProfileStore as an audit reference.** Have the `smash-data` agent compare SMASH's lease, autosave and shutdown handling against ProfileStore's documented edge cases: `BindToClose`, Studio save behaviour, lease-steal timing and DataStore budget throttling. Fix gaps in the existing code under normal review.
3. **Future separate experience:** a new place such as Zombies survival would start on ProfileStore.

## Risks
- Data loss during any migration.
- Two persistence systems in one game.

## Verdict
**skip** as a dependency. **adopt-candidate** as an audit reference.

## Destination witness (prove before adopting)
In a Studio test (Studio stores already use the `_Studio` suffix), write a table of the edge cases from ProfileStore's docs, and mark each one as handled or not by SMASH's code, with line references. Pass when every unhandled case has an Open-issues entry.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
