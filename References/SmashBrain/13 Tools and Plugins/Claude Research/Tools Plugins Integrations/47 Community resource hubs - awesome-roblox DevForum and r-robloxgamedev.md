---
title: "Community resource hubs - awesome-roblox DevForum and r-robloxgamedev"
tags: [tools, research, campaign-2026-10-25, community, research]
date: 2026-10-25
---

# Community resource hubs - awesome-roblox DevForum and r-robloxgamedev

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
Where to find new tools, with notes on how much to trust each source:
- **awesome-roblox/awesome-roblox:** org-owned list, about 84 stars, 96 commits. It covers Rojo-era tooling (compilers, linters, Open Cloud, package managers, libraries) and is the most useful list found.
- **Older lists:** JodeRBX/awesome-roblox (13 stars) and elevenpassin/awesome-roblox (about 185 stars, older content).
- **osyrisrblx/awesome-roblox-ts:** returned 404.
- **DevForum** *Resources > Community Resources* category: release threads for most libraries.
- **r/robloxgamedev:** practitioner reports, but low signal.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [awesome-roblox/awesome-roblox](https://github.com/awesome-roblox/awesome-roblox) | repo (last update unverified) | 2026-10-25 |
| [DevForum Community Resources](https://devforum.roblox.com/c/resources/community-resources/) | category | 2026-10-25 |
| [r/robloxgamedev](https://www.reddit.com/r/robloxgamedev/) | subreddit | 2026-10-25 |

## Maintenance, license and cost
All free. Content quality varies.

## How it plugs into SMASH
1. **Quarterly sweep:** a scheduled research task, which only the owner can create, diffs awesome-roblox against Track C's allowlist and flags new or archived entries.
2. **DevForum threads** count as **leads** until verified at the repo or store listing, following the campaign's evidence rules.
3. **Retrieval:** use `Tools/StudioKnowledge/knowledge.py` to index any accepted note.

## Risks
- Community lists go stale.
- Forum claims often go unverified.
- Links to pirated plugins.

## Verdict
**adopt-candidate** (as a sweep source).

## Destination witness (prove before adopting)
Diff the current awesome-roblox README against Track C notes. Pass when every entry is marked covered, new, or archived, with a dated row.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
