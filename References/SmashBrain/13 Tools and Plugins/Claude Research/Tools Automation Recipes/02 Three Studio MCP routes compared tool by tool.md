---
title: "Three Studio MCP routes compared tool by tool"
tags: [tools, studio, mcp, comparison, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Three Studio MCP routes compared tool by tool

## Purpose
This session exposes three different bridges into Roblox Studio. Each has different reach, so choosing the wrong one wastes calls or produces false confidence. This note compares them at the level of the tool schemas actually loaded on 2026-10-25.

## The three routes
1. **Official `Roblox_Studio`**: built into Studio and launched with `%LOCALAPPDATA%\Roblox\mcp.bat`. Every call takes a `studio_id`.
2. **Community `robloxstudio`**: `npx -y robloxstudio-mcp@latest`, unpinned. The upstream repo was archived on 2026-06-06 (track C note 02).
3. **Plugin `roblox-studio`**: a Claude plugin with names like `studio_execute_luau`, `studio_capture_viewport`, `studio_visual_probe`, `studio_run_test` and `map_*`.

## Capability matrix (from the schemas)
| Need | Official | Community | Plugin |
| --- | --- | --- | --- |
| Pick the Studio window | `list_roblox_studios` + `studio_id` on every call | none; uses whichever plugin connected | none visible |
| Run Luau in Edit | `execute_luau` with `datamodel_type: Edit` | `execute_luau` with `target: "edit"` | `studio_execute_luau` |
| Run Luau in a running Play session | `datamodel_type: Client` or `Server` | `target: "server"`, `"client-1"`, ... | `studio_run_test` with mode run or play |
| Start or stop Play | `start_stop_play(is_start)` | `start_playtest(mode, numPlayers 1-8)` / `stop_playtest` | `studio_start_playtest` / `studio_stop_playtest` |
| Read output | `get_console_output` | `get_playtest_output(target)` with an `isRunning` flag | `studio_read_output` |
| Screenshot | `screen_capture(capture_id, camera_position?, look_at_position?)`: "edit-time screen" | `capture_screenshot()`: Edit mode only; needs "Allow Mesh / Image APIs" | `studio_capture_viewport(width, height)`: a private local PNG of only the 3D viewport |
| Geometry visibility without pixels | none | none | `studio_visual_probe`: raycasts a grid from a camera and reports hit parts |
| Simulated player input | `character_navigation`, `user_keyboard_input`, `user_mouse_input` (Client) | `simulate_keyboard_input`, `simulate_mouse_input` | none seen |
| Script edits | `multi_edit` (exact old/new strings, atomic, Edit only) | `edit_script_lines`, `set_script_source`, `find_and_replace_in_scripts` | `studio_patch_instances` |
| Docs and skills | `http_get` (Roblox docs only), `skill` (rbx-debug, rbx-unit-test, rbx-scene-analysis, ...) | none | none |
| Delegation | `subagent` (explore; the schema also mentions screen_capture and unit_test types) | none | none |

## Decision rules for SMASH
1. **Reads and Luau probes:** use the official route, because it addresses the window explicitly.
2. **Runtime tests:** use the official Client/Server `datamodel_type` first. The 2026-10 project memory says MCP could not reach the play DataModels and that start/stop was unreliable. That finding came from the **community** route, so test the official one before concluding anything (see [07](07%20Play-mode%20testing%20with%20Client%20and%20Server%20datamodels.md)).
3. **Multi-client tests:** use the community `start_playtest(numPlayers)` or the documented `StudioTestService` ([08](08%20Multi-client%20tests%20with%20StudioTestService.md)). Official `start_stop_play` starts a single Play client.
4. **Pictures for the owner:** the plugin `studio_capture_viewport` gives a viewport-only PNG, which suits comparison sheets. The official `screen_capture` gives a repeatable camera. Never use computer-use screenshots of a tiny ultra-wide Studio UI as visual proof when a viewport capture exists.
5. **Visibility questions** ("is the shield hidden behind the cape?"): `studio_visual_probe` answers with part names. Pair it with a picture. Raycasts don't see transparency or particles.
6. **Script writes:** the official `multi_edit` is atomic and needs exact strings. For multi-script changes, prefer the installer pattern ([17](17%20Installer%20pattern%20anatomy%20-%20DRY_RUN%20anchors%20backups.md)).

## Failure checklist
- Reaching for the community route by habit. It is unpinned and archived upstream.
- Treating a raycast probe as proof of what the player sees (particles, beams and transparency are invisible to it).
- Using two routes in one change and getting stale reads.
- Assuming the plugin `studio_run_test` is a sandbox. Its own schema says it is not, and it needs a typed confirmation token.

## Sources
- Tool schemas loaded in this session on 2026-10-25 for all three servers (descriptions and parameters quoted in my own words).
- [Studio MCP docs](https://create.roblox.com/docs/studio/mcp): read in full.
- [StudioTestService reference](https://create.roblox.com/docs/reference/engine/classes/StudioTestService): says the MCP `start_stop_play` starts a single Play Client session.
- [Track C note 02](../Tools%20Plugins%20Integrations/02%20robloxstudio-mcp%20is%20unpinned%20on%20an%20archived%20package%20-%20pin%20or%20move%20to%20the%20Chrrxs%20fork.md): supply-chain status.

## Evidence limits
This is a schema comparison only. Speed, reliability and failure behaviour have not been measured. One discrepancy remains open: an older docs snapshot quoted by search says `screen_capture` works "in Play mode", while the loaded schema says "edit-time screen". Test both modes before relying on either.

## Next exercise
Run one matched trio: the same camera, the same frame, one capture from each route. Compare which shows UI, how the image is sized, and how long each call takes. Record the result here.

Related: [Track P index](INDEX.md) · [01 preflight](01%20Studio%20MCP%20session%20preflight.md) · [10 capture loop](10%20screen_capture%20verification%20loop.md) · [C01](../Tools%20Plugins%20Integrations/01%20Roblox%20built-in%20Studio%20MCP%20as%20the%20single%20primary%20Studio%20route.md)
