---
title: "MCP hygiene - registry lag and reference servers we already have"
tags: [tools, research, campaign-2026-10-25, mcp, security, tooling]
date: 2026-10-25
---

# MCP hygiene - registry lag and reference servers we already have

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
**Registry lag.** The official MCP registry **lags behind real releases**: it lists github-mcp-server at 0.16.0 while GitHub is at v2.0.3, and it has no Roblox, Meshy, Tripo, fal or Stability entries. Treat it as a pointer to the source, not proof that a server is official or current.

**Reference servers.** The modelcontextprotocol reference servers are at v2.1.0 (2026-10-25): Filesystem 2.0.1, Git 2026.10.19, Memory 2.0.0, Sequential Thinking 2.0.0. They are explicitly "educational examples", not production-ready.

**Playwright MCP** (Microsoft, v0.0.83) says it is "not a security boundary".

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) | v2.1.0 (2026-10-25) | 2026-10-25 |
| [MCP registry](https://registry.modelcontextprotocol.io/) | live | 2026-10-25 |
| [Playwright MCP](https://github.com/microsoft/playwright-mcp) | v0.0.83 (2026-09-28) | 2026-10-25 |

## Maintenance, license and cost
Reference servers: MIT and Apache-2.0, free.

## How it plugs into SMASH
1. **Don't add** Filesystem, Git or Memory. Claude Code has native file and git tools, and the Obsidian vault is the memory. The project rule already excludes the old Obsidian MCP.
2. **Pin every stdio MCP** to an exact version (`pkg@x.y.z`, `uvx pkg==x.y.z`), as in [notes 02](02%20robloxstudio-mcp%20is%20unpinned%20on%20an%20archived%20package%20-%20pin%20or%20move%20to%20the%20Chrrxs%20fork.md) and [03](03%20Blender%20MCP%20pinning,%20telemetry%20and%20the%20official%20Blender%20Lab%20server.md).
3. **Before adding a server:** confirm the publisher at the repo, check whether it is archived, check the licence, check the token scopes, and record it in the [connection audit](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/Current%20connection%20audit.md).

## Risks
- Unpinned packages.
- Abandoned servers.
- Servers that duplicate native tools and waste context.

## Verdict
**adopt-candidate** (hygiene policy).

## Destination witness (prove before adopting)
List all configured MCP servers and their version specifiers. Pass when none uses `@latest` or an unpinned `uvx` name.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
