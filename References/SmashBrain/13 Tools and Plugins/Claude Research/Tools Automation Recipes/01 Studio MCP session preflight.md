---
title: "Studio MCP session preflight"
tags: [tools, studio, mcp, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Studio MCP session preflight

## Purpose
This is the first five calls of any Studio session, before reading or changing anything. It answers four questions: which Studio window you are talking to, whether that window is in Edit or Play mode, which MCP route will carry the work, and whether somebody else is already editing.

## Mechanism
The built-in Roblox Studio MCP server now addresses each Studio window explicitly. Every tool call carries a `studio_id`, and `list_roblox_studios` returns the ids together with the place name and place id. This matters on the owner's machine:
- More than one Studio can be open.
- `open_application("Roblox Studio")` has launched a second instance in the past.
- Other AI sessions sometimes drive Studio at the same time (see the project memory).

`get_studio_state` reports the play state and which datamodel types (Edit, Client, Server) are available right now. Tools that take `datamodel_type` only work on a datamodel that exists at that moment.

## Recipe (official `Roblox_Studio` route)
1. `list_roblox_studios`: choose the entry whose name shows place 123183928199368 (Smash Universe). If two entries match, stop and ask the owner. Never guess.
2. `get_studio_state(studio_id)`: record the play state and the available datamodels. If Play is running and the owner did not ask for a test, treat the session as **read-only**. The owner may be playing.
3. Concurrency probe (read-only, `execute_luau` on Edit):
   ```lua
   local CHS = game:GetService("ChangeHistoryService")
   return {
       recording = CHS:IsRecordingInProgress(),
       place = game.PlaceId,
       zz = (function() local n = 0 for _, c in game:GetService("ServerStorage"):GetChildren() do if c.Name:sub(1,2) == "ZZ" then n += 1 end end return n end)(),
   }
   ```
   If `recording` is true, see [06 script edits](06%20Script%20edits%20-%20multi_edit%20versus%20exact%20Source%20replacement.md): `edit_script_lines`-style edits have landed stale overwrites in that state. ZZ-prefixed items in ServerStorage are another session's temporary artifacts. Don't delete them.
4. `get_console_output(studio_id)`: read the last errors before you change anything. Write them into the evidence receipt ([67](67%20Evidence%20receipt%20format%20for%20tool%20work.md)) so a pre-existing error isn't later blamed on your change.
5. Decide the route using [02 route comparison](02%20Three%20Studio%20MCP%20routes%20compared%20tool%20by%20tool.md). Default to the official route for reads, `execute_luau` and Play-mode work.

## Applying it to SMASH
- The place id is 123183928199368 and the universe id is 10766419677 (project memory).
- Vault rules that still apply after preflight:
  - edit mode only;
  - back up scripts to `ServerStorage.UltimateBackups/<Name>_preNNN`;
  - never save or publish for the owner;
  - remind the owner to press Ctrl+S and Publish.
- If preflight shows no connected Studio, the memory has a launch line that reopens the place in edit mode. Use it only when the owner has asked for Studio work. Read-only research never needs it.

## Failure checklist
- Calling a tool without `studio_id` because "there is only one Studio". The schema requires the id.
- Using a `studio_id` from an earlier session. Ids change when Studio restarts, so list them again.
- Treating "Play is running" as an invitation to test. The owner may be playing.
- Skipping the console read, then attributing old errors to the new change.
- Mixing routes mid-task: writing with the community MCP while reading with the official one can show stale state.

## Sources
- [Connect to the Roblox Studio MCP server](https://create.roblox.com/docs/studio/mcp): read the raw markdown from the creator-docs GitHub repo on 2026-10-25. It covers the tool list, the `studio_id` alert, multi-instance use and the Assistant settings toggle.
- Tool schemas for `list_roblox_studios`, `get_studio_state`, `execute_luau` and `get_console_output`, loaded in this session (schema text only, no calls).
- [Testing workflow note](../../../10%20Optimization%20and%20QA/Production%20Guides/Testing.md) and the project memory: the earlier failures this preflight guards against.

## Evidence limits
The recipe was built from documentation and schemas. No call reached a Studio during this research. The ChangeHistory probe uses documented members (`IsRecordingInProgress` is listed in the ChangeHistoryService reference) but has not been run.

## Next exercise
In the next owner-approved session, run steps 1 to 4 and record the outputs in a receipt. Note whether the community route answers the same place, and how fast each route responds.

Related: [Track P index](INDEX.md) · [02 routes](02%20Three%20Studio%20MCP%20routes%20compared%20tool%20by%20tool.md) · [Testing workflow](../../../10%20Optimization%20and%20QA/Production%20Guides/Testing.md) · [C01 built-in MCP](../Tools%20Plugins%20Integrations/01%20Roblox%20built-in%20Studio%20MCP%20as%20the%20single%20primary%20Studio%20route.md)
