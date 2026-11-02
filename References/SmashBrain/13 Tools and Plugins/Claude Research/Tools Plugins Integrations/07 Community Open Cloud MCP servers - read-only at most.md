---
title: "Community Open Cloud MCP servers - read-only at most"
tags: [tools, research, campaign-2026-10-25, mcp, open-cloud, security]
date: 2026-10-25
---

# Community Open Cloud MCP servers - read-only at most

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
Several community MCP servers wrap Open Cloud so an agent can act on a live universe. Their tools include DataStore list/read/write/delete, asset upload and place publishing. Candidates found through directory listings:
- majidmanzarpour/vibe-blocks-mcp;
- princeofscale robloxstudio-mcp;
- pipeworx-io/mcp-roblox v0.2.1;
- Justice219/roblox-studio-mcp v1.0.1;
- mrfentmen/roblox-mcp.

The Chrrxs robloxstudio-mcp fork also has optional Open Cloud monetization and experience-settings tools.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [Official MCP registry](https://registry.modelcontextprotocol.io/) | no official Roblox Open Cloud server listed | 2026-10-25 |
| [Chrrxs fork (Open Cloud tools)](https://github.com/Chrrxs/robloxstudio-mcp) | README | 2026-10-25 |

## Maintenance, license and cost
- All are community-maintained. The individual repos were **not opened** (search budget ran out), so their versions, licenses and activity are **unverified**.
- None is published by Roblox.

## How it plugs into SMASH
Nothing to install. If a real need appears, such as inspecting a player's saved data while debugging a support ticket, the ladder is:
1. Use the Studio command bar or `execute_luau` in a test place.
2. Use a [Luau Execution](05%20Open%20Cloud%20Luau%20Execution%20as%20the%20CI%20test%20runner.md) read script.
3. Only then consider an MCP, with a **read-only** DataStore key.

## Risks
- Write-scoped keys can wipe live player data or publish a place.
- An agent-set `confirm` flag is not human approval.
- Community code holding production keys is a high-value target.

## Verdict
**skip** for now. Existing routes cover the need with less standing privilege.

## Destination witness (prove before adopting)
If reconsidered: give a read-only key scoped to the test universe, and run one `list` call. Pass when a write tool, if invoked, is refused with a permission error.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
