---
title: "Roblox Assistant Skills shared with Claude Code"
tags: [tools, research, campaign-2026-10-25, roblox, assistant, skills, ai]
date: 2026-10-25
---

# Roblox Assistant Skills shared with Claude Code

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
Roblox's 2026 Assistant releases are relevant to how Claude works with Studio:
- **2026-07-09: creator-written Skills.** These are reusable instruction packages, and Roblox's post says they also work in external MCP clients such as Claude Code. The built-in Studio MCP exposes them through its `skill` tool.
- **2026-04-16 and 2026-06-18:** Planning Mode, then editable Markdown plans.
- **2026-06-26:** automated MicroProfiler analysis through Assistant.
- **2026-02-21:** external LLM and bring-your-own-model support.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [DevForum: creator Skills](https://devforum.roblox.com/t/4728447) | announcement 2026-07-09 | 2026-10-25 |
| [DevForum: Planning Mode](https://devforum.roblox.com/t/4580715) | 2026-04-16 | 2026-10-25 |
| [DevForum: editable plans](https://devforum.roblox.com/t/4690993) | 2026-06-18 | 2026-10-25 |
| [DevForum: automated profiling with Assistant](https://devforum.roblox.com/t/4704417) | 2026-06-26 | 2026-10-25 |

## Maintenance, license and cost
- Maintained by Roblox and built into Studio.
- The post mentions a default/free quota model and bring-your-own models. Exact pricing is unverified.

## How it plugs into SMASH
1. **Do not duplicate methods.** SMASH already has Claude skills: `smash-animation-evidence`, `studio-performance-evidence`, `luau-lint` and others. A Roblox Skill is worth writing only for something that must run *inside Studio* with its own context. An example is a "SMASH place safety check" that refuses to edit unless `game.PlaceId` matches the disposable test place.
2. **Expose it to Claude** through the `skill` tool of the built-in MCP, so the same guard runs whether Claude or Assistant does the work.
3. **Use automated MicroProfiler analysis** as a second opinion only. Follow the [profiler capture contract](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/Profiler%20capture%20integration%20contract.md): matched captures first, interpretation second.

## Risks
- Two instruction sources can drift and contradict each other. Keep the vault as the source of truth and have the Roblox Skill link back to it.
- Assistant plans can edit the place; the no-automatic-publishing rule still applies.

## Verdict
**pilot.** It is cheap and native. Its value is a shared guard, not a second copy of the vault.

## Destination witness (prove before adopting)
1. Write one tiny Skill (a place-id guard) in a disposable place.
2. Invoke it through `mcp__Roblox_Studio__skill` from Claude, and through Assistant.
3. Pass when both refuse to act on a non-test place id and allow the disposable id.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
