---
title: Studio MCP Runbook
created: 2026-11-03
tags:
  - mcp
  - tooling
  - roblox-studio
type: reference
status: active
up: "[[System/Tech-Stack]]"
---

# Studio MCP Runbook

## TL;DR
- Server `Roblox_Studio` is registered globally in `~/.claude.json` and runs `%LOCALAPPDATA%\Roblox\mcp.bat` over stdio.
- Studio must be open with a place loaded; check with `list_roblox_studios` / `get_studio_state` first.
- When it breaks, restart in this order: Studio plugin → Studio → `/mcp` reconnect → restart Claude Code.

## 1. Config
Global (user scope) entry in `~/.claude.json` → `mcpServers`:
```json
"Roblox_Studio": {
  "type": "stdio",
  "command": "cmd.exe",
  "args": ["/c", "cd /d %LOCALAPPDATA%\\Roblox && .\\mcp.bat"]
}
```
- Pre-approved read-only tools live in `.claude/settings.json` → `permissions.allow` (`screen_capture`, `get_console_output`, `list_roblox_studios`).
- Related servers: `obsidian` (project scope, `uvx mcp-obsidian`; API key stays in `~/.claude.json`, never in the vault) and ForgeGUI (claude.ai connector, see [[Naming-Conventions]]).

## 2. Tools
| Group | Tools |
|---|---|
| Status | `list_roblox_studios`, `get_studio_state`, `get_console_output`, `screen_capture` |
| Read | `script_read`, `script_search`, `script_grep`, `search_game_tree`, `inspect_instance` |
| Write | `execute_luau`, `multi_edit`, `insert_asset`, `upload_image`, `store_image` |
| Playtest | `start_stop_play`, `character_navigation`, `user_keyboard_input`, `user_mouse_input`, `wait_job_finished` |
| Generate | `generate_mesh`, `generate_material`, `generate_texture`, `generate_scene`, `generate_avatar`, `generate_procedural_model`, `auto_setup_avatar`, `segment_mesh`, `search_asset` |
| Skills | `list_skills`, `skill`, `create_skill`, `edit_skill`, `subagent`, `http_get` |

- Source of truth is `src/` (Rojo). Use `execute_luau` / `multi_edit` for inspection and experiments, not as the way to change shipped code ([[Workflow-Rules#14. Strict Code Output]]).

## 3. When it breaks
| Symptom | Fix |
|---|---|
| Tools missing in Claude Code | Run `/mcp`, reconnect `Roblox_Studio`; if still missing, restart Claude Code |
| `list_roblox_studios` returns nothing | Open Studio, load the place, check the MCP plugin is enabled (Plugins tab) |
| Calls hang or time out | Stop any running playtest (`start_stop_play`), then retry; else restart Studio |
| `mcp.bat` not found | Studio update moved/removed it; reinstall the Studio MCP from Studio and re-check the path |
| Wrong Studio instance targeted | Close extra Studio windows; check `list_roblox_studios` |

- Log new failure patterns in [[Error-Resolution-Log]].

## Related
- [[System/Tech-Stack]] · [[Validation-Loop]] · [[Naming-Conventions]]
