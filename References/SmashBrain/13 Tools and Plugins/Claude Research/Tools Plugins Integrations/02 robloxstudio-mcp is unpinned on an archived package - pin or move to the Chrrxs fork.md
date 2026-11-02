---
title: "robloxstudio-mcp is unpinned on an archived package - pin or move to the Chrrxs fork"
tags: [tools, research, campaign-2026-10-25, mcp, roblox, security, supply-chain]
date: 2026-10-25
---

# robloxstudio-mcp is unpinned on an archived package - pin or move to the Chrrxs fork

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md) · [Studio MCP primary route](01%20Roblox%20built-in%20Studio%20MCP%20as%20the%20single%20primary%20Studio%20route.md)

## What it does
The community `robloxstudio` server behind the `mcp__robloxstudio__*` tools is configured locally in `~/.claude.json` as `npx -y robloxstudio-mcp@latest`; this was read on 2026-10-25 and only the command was recorded. That npm package belongs to boshyxd's project.

The repository was **archived on 2026-06-06**. Its README says a hardware failure locked the owner out of the npm account, and it recommends switching to the fork maintained by Chrrxs. The npm `latest` tag still resolves to **2.6.0**, which repository metadata dates to around 2026-04-09. The fork publishes `@chrrxs/robloxstudio-mcp` (v3.4.0 reported 2026-10-24) and a read-only `@chrrxs/robloxstudio-mcp-inspector`. It also adds optional Open Cloud tools: `manage_monetization` and `manage_experience`.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [boshyxd/robloxstudio-mcp (archived)](https://github.com/boshyxd/robloxstudio-mcp) | archived 2026-06-06; README mentions v2.7.0-next.6 | 2026-10-25 |
| [npm latest manifest](https://registry.npmjs.org/robloxstudio-mcp/latest) | 2.6.0 (~2026-04-09, inferred) | 2026-10-25 |
| [Chrrxs/robloxstudio-mcp fork](https://github.com/Chrrxs/robloxstudio-mcp) | npm @chrrxs/robloxstudio-mcp 3.4.0 (reported 2026-10-24; release page empty in capture) | 2026-10-25 |

## Maintenance, license and cost
- **License:** MIT for both projects. Free.
- **Maintenance:** the original is frozen. The fork is active and has a SECURITY.md.
- **Requirements:** both need their companion Studio plugin. The original also needs "Allow HTTP Requests" enabled.

## How it plugs into SMASH
1. **Minimum fix, no behaviour change:** replace `@latest` with the exact version that is working today, `robloxstudio-mcp@2.6.0`. Then a future publish to the orphaned package name cannot silently change the code that runs on this machine.
2. **Optional upgrade:** pilot `@chrrxs/robloxstudio-mcp-inspector@<exact version>` first, since it is read-only. Its Studio plugin must be the matching version, which means swapping plugins in Studio. That is an owner-approved step and needs a full Studio restart.
3. **Do not enable Open Cloud tools** unless the owner creates a narrowly scoped key. The fork's README says the agent can use every permission the key grants, and its `confirm` flag is set by the agent, not by a human.
4. Record the chosen pin in the [connection audit](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/Current%20connection%20audit.md).

## Risks
- **Supply chain:** `npx -y …@latest` runs whatever is currently published, with full Studio write access, every time Claude starts. A package whose owner cannot rotate credentials is exactly the case where pinning matters.
- **Plugin trust:** the fork's Studio plugin is new code with edit rights.
- **Monetization tools:** these can create developer products, and the README notes Roblox cannot delete them.

## Verdict
**adopt-candidate (pin now). Pilot the fork's inspector edition.** This is the most concrete security improvement found by this track. It costs one config edit, which the owner must approve.

## Destination witness (prove before adopting)
1. Change the config to the pinned version, restart Claude, and run `get_place_info` and `get_file_tree` against a disposable place.
2. Record the reported tool list.
3. Pass when the tool list matches the pre-change list and `npm view robloxstudio-mcp@2.6.0 dist.integrity` matches the npm cache entry. For the fork pilot, pass when the inspector edition exposes only read tools.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
