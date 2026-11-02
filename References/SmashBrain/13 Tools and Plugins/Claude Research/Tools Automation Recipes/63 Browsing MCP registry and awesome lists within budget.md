---
title: "Browsing MCP registry and awesome lists within budget"
tags: [tools, research-method, mcp, budget, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Browsing the MCP registry and awesome lists within budget

## Purpose
Ten parallel tracks share a small web-search allowance. This is how to discover tools and docs **without** spending searches, and without abusing search endpoints. It is a method note, so future tool scouting stays cheap and honest.

## Mechanisms that cost no searches
1. **Official doc trees as data.**
   - Roblox creator-docs is a public GitHub repo. A single tree listing (`git/trees/main?recursive=1`, 10,207 paths) shows every doc page and class YAML. Raw files then come from `raw.githubusercontent.com`.
   - The docs site serves **every page as markdown** when `.md` is added, and publishes `llms.txt` indexes (`/docs/llms.txt`, `/docs/cloud/llms.txt`, `/docs/reference/engine/llms.txt`). The index says it lists 2,310 pages and that paths not in an index don't exist.
2. **Machine-readable API specs.** The Open Cloud OpenAPI file (835 paths) carries scopes, stability and rate limits per endpoint ([32](32%20Open%20Cloud%20endpoint%20and%20scope%20table.md)).
3. **Release redirects.** `github.com/<owner>/<repo>/releases/latest` redirects to the latest tag. A HEAD request gives the version without the rate-limited GitHub API. This session's GitHub API quota was exhausted by the shared IP, and the redirects still worked.
4. **Raw READMEs** of known repos (`raw.githubusercontent.com/<repo>/<branch>/README.md`).
5. **Platform indexes:**
   - Blender's extension index (`extensions.blender.org/api/v1/extensions/`, 1,560 entries);
   - the MCP registry listing (`registry.modelcontextprotocol.io/v0/servers?limit=100&cursor=...`). Paging is a listing, not a keyword search, but it stopped at 60 pages (6,000 entries), so coverage was partial.
6. **Big curated lists, grepped locally:** download the awesome-mcp-servers README once (1.6 MB) and grep it.
7. **Locally bundled docs:**
   - the Blender MCP extension ships the Blender API and manual as RST files under `Claude Extensions/ant.dir.gh.blender.blender-mcp/blmcp/data/`;
   - Claude plugin skills ship their own references (for example figma-use `references/`).

## What not to do
- Don't call search endpoints (Reddit or DevForum `search.json`, GitHub search API, catalog keyword search, the Roblox docs `/docs/api/search?q=`) to get around the search limit. The track rules say so explicitly. Even though the Roblox llms.txt recommends its search endpoint, this campaign avoided it.
- Don't guess doc URLs. The Roblox index warns that guessed paths return 404 HTML pages that waste context.

## Recipe: Roblox doc discovery in three calls
```bash
curl -s "https://api.github.com/repos/Roblox/creator-docs/git/trees/main?recursive=1" -o tree.json   # once
python -c "import json,re;t=json.load(open('tree.json'));print('\n'.join(x['path'] for x in t['tree'] if re.search(r'studio/|cloud/guides', x['path'])))"
curl -s https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/studio/cli.md
```
If the GitHub API is rate-limited, use `https://create.roblox.com/docs/llms.txt` as the index and fetch the `.md` URLs it lists.

## Applying it to SMASH
This method is how this track found StudioTestService, VirtualInput, StudioCaptureService, the Studio CLI `RunScript` task, SceneAnalysisService, Rojo syncback and the exact Open Cloud scopes, on a total of 5 web searches.

## Failure checklist
- Spending searches on things a doc tree answers.
- Scraping search endpoints.
- Trusting a curated list's description without reading the repo.
- Forgetting that registry and list coverage is partial.

## Sources
- The methods used in this session (2026-10-25), with the counts as observed.
- [Roblox docs llms.txt](https://create.roblox.com/docs/llms.txt): its guidance on `.md` pages, indexes and not guessing URLs.

## Evidence limits
These counts are a snapshot. The GitHub API quota is shared across tracks.

## Next exercise
Make a small cached copy of the creator-docs tree and the OpenAPI file part of each tool session's preflight. Refresh them monthly.

Related: [Track P index](INDEX.md) · [32 endpoints](32%20Open%20Cloud%20endpoint%20and%20scope%20table.md) · [60 MCP decisions](60%20MCP%20servers%20beyond%20track%20C%20-%20decisions.md) · [C47 community hubs](../Tools%20Plugins%20Integrations/47%20Community%20resource%20hubs%20-%20awesome-roblox%20DevForum%20and%20r-robloxgamedev.md)
