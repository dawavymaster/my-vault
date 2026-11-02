> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Claude-code-roblox-mcp"
tags: [tool, source/repo]
url: https://github.com/Point58/Claude-code-roblox-mcp
category: "Studio MCP (Claude Code only)"
stars: 5
pushed_at: 2026-05-16
status: active
license: MIT
checked: 2026-10-24
---

# Claude-code-roblox-mcp

Claude Code bridge to Studio: reads the DataModel, edits scripts, runs Luau live.

## Facts (checked 2026-10-24)

- Repo or page: https://github.com/Point58/Claude-code-roblox-mcp
- Stars: 5 · Last push: 2026-05-16 · Status: active · License: MIT

## Claude can use it?

- Verdict: MCP-usable
- `claude mcp add roblox --env CLAUDE_ROBLOX_TOKEN=... -- node dist/index.js`. Click Connect in the Studio Plugins tab. README tool count conflicts (4 vs about 15), so check the tool list yourself. Shared token: keep it secret.
- Checked from the README or docs on 2026-10-24. Not run here.

## Safety

Shared token stored in config and embedded in the plugin. roblox_run_code runs arbitrary Luau with plugin privileges. Few stars: review the code before install.

## See also

- [[Hub - AI and MCP]]

## Related

- [[Tools Hub]]
