---
title: "GitHub official MCP server in read-only mode"
tags: [tools, research, campaign-2026-10-25, mcp, git, github]
date: 2026-10-25
---

# GitHub official MCP server in read-only mode

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
`github/github-mcp-server` is GitHub's official MCP server. It covers repos, issues, pull requests, Actions and code search. It is available hosted (`https://api.githubcopilot.com/mcp/`) or locally (Docker image or binary). Toolsets can be narrowed, and a `--read-only` flag exists.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [github/github-mcp-server](https://github.com/github/github-mcp-server) | v2.0.3 (2026-10-21) | 2026-10-25 |
| [MCP registry entry](https://registry.modelcontextprotocol.io/) | lists 0.16.0 (registry lags) | 2026-10-25 |

## Maintenance, license and cost
- MIT, free, actively maintained by GitHub.
- **Auth:** OAuth or a personal access token. Prefer a fine-grained token limited to specific repositories.
- **Status here:** a GitHub plugin is already present in this session but needs authorization through `/mcp`.

## How it plugs into SMASH
1. **Only if SMASH source moves to a GitHub repo** (for example a Rojo project). Today the game lives in a Studio place and the vault is not a git repo.
2. **Start safe:** `--read-only --toolsets repos,issues,actions`, so Claude can read CI results from the [Luau Execution runner](05%20Open%20Cloud%20Luau%20Execution%20as%20the%20CI%20test%20runner.md).
3. **Day-to-day:** Claude Code's native `gh` and `git` already cover most needs. The MCP mainly helps when Claude runs without a shell.

## Risks
- Repository content can carry prompt injection.
- A broad classic token gives write access to everything the owner can reach.

## Verdict
**skip** until a SMASH repository exists; then **pilot** read-only.

## Destination witness (prove before adopting)
On a test repo, list the open issues and the latest workflow run. Pass when a write call (create issue) is refused in read-only mode.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
