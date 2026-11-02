---
title: "Discord MCP servers - skip until a community workflow exists"
tags: [tools, research, campaign-2026-10-25, mcp, community, security]
date: 2026-10-25
---

# Discord MCP servers - skip until a community workflow exists

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
There is no official Discord MCP. Community options include IQAIcom/mcp-discord, v-3/discordmcp, PaSympa/discord-mcp 1.7.2 and cappyeo/discord-mcp 0.13.2. Typical uses are reading bug-report channels, posting patch notes and summarising feedback.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [IQAIcom/mcp-discord](https://github.com/IQAIcom/mcp-discord) | community (stars unverified) | 2026-10-25 |
| [Official MCP registry](https://registry.modelcontextprotocol.io/) | community entries only | 2026-10-25 |

## Maintenance, license and cost
- All are community projects; maintenance was unverified.
- Each needs a bot token, which gives full control of that bot in every server it joins.

## How it plugs into SMASH
If SMASH opens a Discord server:
1. Create a dedicated bot with read-only intents on a single `#bug-reports` channel.
2. Claude turns reports into `99 Vault Administration/History/Open issues.md` entries, each with reproduction steps.
3. Posting stays manual. Sending messages on the owner's behalf requires explicit permission each time.

## Risks
- Token leak.
- Prompt injection from player messages.
- Accidental public posts.

## Verdict
**skip** now; **pilot** read-only when a community exists.

## Destination witness (prove before adopting)
Point the bot at a private test channel containing one fake bug report. Pass when Claude produces an Open-issues entry and has no ability to post.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
