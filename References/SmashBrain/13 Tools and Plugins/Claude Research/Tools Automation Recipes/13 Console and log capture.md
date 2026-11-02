---
title: "Console and log capture"
tags: [tools, studio, logs, testing, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Console and log capture

## Purpose
Get errors and test output out of Studio reliably, from Edit, Server and Client, and tie each line to the action that caused it. The Testing note records that MCP couldn't read client output in the past. This note lists every route available now.

## Routes
| Route | Reach | Notes |
| --- | --- | --- |
| Official `get_console_output(studio_id)` | the Studio Output log | in solo Play, Output labels client lines blue and server lines green (testing-modes doc) |
| Community `get_playtest_output(target)` | edit, server, client-N buffers, plus `isRunning` | captured through LogService during its own playtests |
| `LogService:GetLogHistory()` in `execute_luau` | the history of the datamodel the code runs in | returns entries with message, type and timestamp |
| `LogService.MessageOut` listener | a live stream inside a test script | the right choice for long tests |
| Local receiver POST ([21](21%20Local%20file%20server%20bridge%20recipe.md)) | any side, out to disk | the previous fallback for client errors |
| Open Cloud Luau Execution logs | headless tasks | up to 450 KB of logs are retained per task ([33](33%20Open%20Cloud%20Luau%20Execution%20recipe.md)) |

## Recipe: marker-bracketed capture
Every test step prints a unique marker before and after it, and the logs are sliced between the markers:
```lua
-- inside the test (Server or Client)
local tag = "ZZP-" .. os.time()
print("[" .. tag .. "] BEGIN m1_trade")
-- ... act ...
print("[" .. tag .. "] END m1_trade")
return tag
```
Then fetch the history and keep only the window:
```lua
local LS = game:GetService("LogService")
local tag, inside, out = "ZZP-1761400000", false, {}
for _, e in LS:GetLogHistory() do
    if string.find(e.message, "[" .. tag .. "] BEGIN", 1, true) then inside = true end
    if inside then table.insert(out, string.format("%s %s", tostring(e.messageType), e.message)) end
    if string.find(e.message, "[" .. tag .. "] END", 1, true) then break end
end
return out
```
Filter errors with `e.messageType == Enum.MessageType.MessageError`.

## Applying it to SMASH
- SMASH prints from many modules. Without markers, an old error from the lobby gets blamed on a fresh ability change. Preflight ([01](01%20Studio%20MCP%20session%20preflight.md)) records the pre-existing errors, and markers isolate the new ones.
- For ultimate cutscenes, the QAUlt188 harness already reports crashes and cleanup. Bracket each run with markers, so its report and any engine warnings line up.
- Keep log lines short and free of player names when they leave Studio (privacy).

## Failure checklist
- Reading the whole Output and attributing everything to the last change.
- Reading Edit history when the error happened in the Client datamodel. Each datamodel has its own history.
- A plain `string.find` was intended but a pattern was used (brackets are pattern characters, hence the `, 1, true`).
- Spamming print inside a Heartbeat loop. The log rolls over and the window is lost.
- Assuming 450 KB of task logs is unlimited in Open Cloud.

## Sources
- [LogService reference](https://create.roblox.com/docs/reference/engine/classes/LogService): the member list (GetLogHistory, MessageOut, ClearOutput and others), read as YAML 2026-10-25.
- [Studio testing modes](https://create.roblox.com/docs/studio/testing-modes): the Output colour labels.
- Schemas for `get_console_output` and `get_playtest_output`.
- [LuauExecutionSessionTask schema](https://create.roblox.com/docs/cloud/reference/features/luau-execution): the 450 KB log retention.

## Evidence limits
The entry fields were confirmed from the LogService YAML on 2026-10-25: `message`, `messageType`, `timestamp` and an optional `context`. The history is **capped at 512 entries** by default, so a long or noisy test can push the BEGIN marker out. Use a `MessageOut` listener for long runs. `ClearOutput()` empties the history. Never call it on the owner's session without asking. The newer structured `LogService:Info/Warn/Error/GetLogger` API exists, but SMASH doesn't use it yet. None of these recipes has been run.

## Next exercise
Run the marker pattern through the official route in Edit mode and confirm that slicing returns exactly the two marker lines plus anything in between.

Related: [Track P index](INDEX.md) · [07 Play-mode](07%20Play-mode%20testing%20with%20Client%20and%20Server%20datamodels.md) · [21 local server](21%20Local%20file%20server%20bridge%20recipe.md) · [Testing workflow](../../../10%20Optimization%20and%20QA/Production%20Guides/Testing.md)
