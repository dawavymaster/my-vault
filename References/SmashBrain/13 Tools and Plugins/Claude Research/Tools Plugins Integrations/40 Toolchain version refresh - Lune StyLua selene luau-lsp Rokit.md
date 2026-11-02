---
title: "Toolchain version refresh - Lune StyLua selene luau-lsp Rokit"
tags: [tools, research, campaign-2026-10-25, tooling, ci, luau]
date: 2026-10-25
---

# Toolchain version refresh - Lune StyLua selene luau-lsp Rokit

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
Current upstream versions of the command-line tools the prior research already covers. This note only refreshes versions and does not repeat the tool descriptions.

| Tool | Upstream latest | Local (prior audit 2026-10-24) |
| --- | --- | --- |
| Lune | v0.11.1 (2026-10-21) | n/a |
| StyLua | v2.6.0 (2026-10-10) | 2.5.2 |
| selene | 0.32.0 (2026-10-01) | 0.32.0 |
| luau-lsp | 1.70.1 (2026-09-27) | 1.70.1 package archived |
| Rokit | v1.2.0 (2025-09-30) | manifest present |
| Rojo | (not rechecked) | 7.7.1 |

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [Lune releases](https://github.com/lune-org/lune/releases) | v0.11.1 | 2026-10-25 |
| [StyLua releases](https://github.com/JohnnyMorganz/StyLua/releases) | v2.6.0 | 2026-10-25 |
| [selene releases](https://github.com/Kampfkarren/selene/releases) | 0.32.0 | 2026-10-25 |
| [luau-lsp releases](https://github.com/JohnnyMorganz/luau-lsp/releases) | 1.70.1 | 2026-10-25 |
| [Rokit releases](https://github.com/rojo-rbx/rokit/releases) | v1.2.0 | 2026-10-25 |

## Maintenance, license and cost
All are free and permissively licensed (MIT or MPL), and maintained.

## How it plugs into SMASH
1. **StyLua:** it is one minor version behind. Upgrade only with owner approval, through Rokit (`rokit add JohnnyMorganz/StyLua@2.6.0`). Then run the `luau-lint` skill on a fixture to check the formatting diff before applying it to real code.
2. **Lune 0.11:** the scripting runtime for the [Luau Execution runner](05%20Open%20Cloud%20Luau%20Execution%20as%20the%20CI%20test%20runner.md), which handles uploading, polling and parsing.
3. **Pin everything** in `rokit.toml`, so CI and local runs match.

## Risks
Formatter version bumps produce noisy diffs. Lune 0.x APIs change between versions.

## Verdict
**adopt-candidate** (pin and upgrade StyLua, add Lune) after owner approval.

## Destination witness (prove before adopting)
Run `stylua --check` with 2.5.2 and with 2.6.0 on the same fixture folder. Pass when the diff is reviewed and either empty or accepted. For Lune, `lune run` a script that prints the version and makes one HTTPS GET.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
