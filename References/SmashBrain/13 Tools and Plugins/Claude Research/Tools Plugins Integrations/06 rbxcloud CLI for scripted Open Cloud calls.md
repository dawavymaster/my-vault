---
title: "rbxcloud CLI for scripted Open Cloud calls"
tags: [tools, research, campaign-2026-10-25, open-cloud, ci, cli]
date: 2026-10-25
---

# rbxcloud CLI for scripted Open Cloud calls

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
`rbxcloud` (by Sleitnick) is a Rust CLI and library that wraps Open Cloud. It covers:
- Luau Execution, added in v0.17.0;
- assets, places, universes, DataStores, MessagingService;
- notifications, subscriptions, inventory and user restrictions;
- JSON output.

It is the simplest way to call Open Cloud from a GitHub Actions step, or from a Bash command Claude runs.

It replaces **Mantle**, whose README now says "no longer maintained" (last tag v0.11.18, 2025-03-14).

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [Sleitnick/rbxcloud](https://github.com/Sleitnick/rbxcloud) | v0.17.0 (2025-03-23) | 2026-10-25 |
| [blake-mealey/mantle (unmaintained)](https://github.com/blake-mealey/mantle) | v0.11.18 (2025-03-14), 'no longer maintained' | 2026-10-25 |

## Maintenance, license and cost
MIT and free. There has been no release in about 19 months, so check its endpoints against the current Open Cloud reference before relying on it.

## How it plugs into SMASH
1. **Install:** pin it through Rokit (`rokit add Sleitnick/rbxcloud@0.17.0`) only with owner approval. Rokit is already present.
2. **Use:** call only `luau-execution` and read-only DataStore list/get, against the test universe.
3. **Claude:** add a short section to the `rojo-sync` or `studio-debug` skill notes saying when to use it. Lune plus raw HTTP is the fallback if the API has drifted.

## Risks
- The CLI holds an API key, so use per-scope keys.
- Its publishing commands exist. Never wire them into CI without an explicit owner release step.

## Verdict
**pilot.** Useful glue, but stale. Raw HTTP from a Lune script is an equally small alternative.

## Destination witness (prove before adopting)
Against the test universe:
1. Run `rbxcloud luau execute` with a one-line script.
2. Run `rbxcloud datastore list-stores` (read-only).

Pass when both return JSON matching what the Open Cloud web reference documents.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
