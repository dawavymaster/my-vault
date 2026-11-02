---
title: "Roblox built-in Studio MCP as the single primary Studio route"
tags: [tools, research, campaign-2026-10-25, mcp, roblox, studio]
date: 2026-10-25
---

# Roblox built-in Studio MCP as the single primary Studio route

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
Roblox now ships an MCP server inside Studio itself, enabled from Assistant: open the `…` menu, choose Manage MCP Servers, then Enable Studio as MCP server. Its 26 tools cover:
- scripts: `script_read`, `multi_edit`, `script_search`, `script_grep`;
- Luau: `execute_luau`, in Edit, Client or Server context;
- scene: `search_game_tree`, `inspect_instance`, `screen_capture`;
- playtests: `start_stop_play`, `get_console_output`, `get_studio_state`, `character_navigation`, `user_keyboard_input`, `user_mouse_input`;
- generation: `generate_mesh`, `generate_material`, `generate_procedural_model`, `wait_job_finished`;
- assets: `search_asset`, `insert_asset`, `upload_image`, `store_image`;
- other: `subagent`, `http_get` (Roblox docs only), `skill` and `list_roblox_studios`.

This is the server behind the `mcp__Roblox_Studio__*` tools already exposed in this Claude session. The older standalone `Roblox/studio-rust-mcp-server` is archived. Its final release is tagged `END` (2026-04-03), and its README points to the built-in server.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [Studio MCP docs](https://create.roblox.com/docs/studio/mcp) | built into Studio; no separate version | 2026-10-25 |
| [studio-rust-mcp-server (archived)](https://github.com/Roblox/studio-rust-mcp-server) | release tag END, archived | 2026-10-25 |
| [DevForum: built-in MCP + playtest automation](https://devforum.roblox.com/t/4474643) | announcement 2026-03-05 | 2026-10-25 |
| [DevForum: Studio MCP multi-agent improvements](https://devforum.roblox.com/t/4820583) | announcement 2026-08-19 | 2026-10-25 |

## Maintenance, license and cost
- **Maintainer:** Roblox, proprietary, and updated along with Studio itself.
- **Cost:** no client charge is documented. The docs give no pricing or quota for the generation tools, so their cost is unverified.
- **Claude Code setup:** Claude Code is a listed quick-connect client. The Windows command is `cmd.exe /c %LOCALAPPDATA%\Roblox\mcp.bat`.

## How it plugs into SMASH
1. Treat this as the **primary** route for reading scripts, running Luau, capturing screens and driving playtests. Use the community `robloxstudio` server only for tools the built-in one lacks: tags, attributes, mass property edits, `create_ui_tree` and build export. Record that split in [Claude handoff](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/Claude%20handoff%20for%20tool%20use.md).
2. **Multiple Studio windows:** use `list_roblox_studios` first and pass `studio_id`, so a test place and the live SMASH place are never confused.
3. **Skills:** use the `skill` tool together with Roblox Assistant Skills; see [note 04](04%20Roblox%20Assistant%20Skills%20shared%20with%20Claude%20Code.md).
4. **Evidence:** `screen_capture` and `get_console_output` become the destination-evidence layer for visual acceptance. Stills are still not proof of motion.

## Risks
- Roblox's own warning: connected clients "can read and modify content in your open Roblox places".
- `execute_luau` runs arbitrary code, and no client authentication is documented, so any local MCP client gets full access.
- The generation tools may spend quota and produce content that goes through moderation. The project memory records a ToS warning caused by text inside a texture.

## Verdict
**adopt-candidate (consolidate).** It is already connected and maintained by Roblox. The decision to make is to route most Studio work through it and keep the community server as a gap-filler, not to install anything.

## Destination witness (prove before adopting)
In a **disposable** baseplate opened alongside SMASH:
1. Run `list_roblox_studios` and record both ids.
2. Against the disposable id only, run `search_game_tree` and `execute_luau` returning `game.PlaceId`.
3. Take a `screen_capture`.
4. Run `start_stop_play` start, then stop, then `get_console_output`.

Pass when every call hits the disposable place, SMASH's place id never appears, and the editor returns to Edit mode.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
