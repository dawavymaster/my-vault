---
title: "Undoable edits with ChangeHistoryService recordings"
tags: [tools, studio, luau, undo, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Undoable edits with ChangeHistoryService recordings

## Purpose
Make every Claude write in Edit mode a single, named step that the owner can undo with Ctrl+Z. Also avoid the stuck-recording state that has corrupted script edits in this project.

## Mechanism
`ChangeHistoryService` groups changes into undo waypoints:
- A plugin-level caller starts a recording with `TryBeginRecording(name, displayName?)`, which returns an identifier, or nil when it can't start.
- The caller makes its changes.
- It then calls `FinishRecording(identifier, operation)` with one of three operations:
  - **Commit** adds the changes as a new waypoint;
  - **Cancel** discards the recording and reverts what it captured;
  - **Append** merges the changes into the previous waypoint.
- `IsRecordingInProgress()` reports whether a recording is open.

The service does nothing at runtime, so this applies to Edit mode only.

The project's past failure: when a recording was left open, `edit_script_lines` calls hung, and their timed-out writes landed **later** as stale full-source overwrites. That reverted Cues135M, N and O once. An open recording is a red flag. Don't start more edits on top of it.

## Recipe
```lua
local CHS = game:GetService("ChangeHistoryService")
if CHS:IsRecordingInProgress() then
    return { ok = false, reason = "a recording is already open; stop and ask the owner" }
end
local id = CHS:TryBeginRecording("ClaudeP_ArenaLights", "Claude: arena light pass")
if not id then return { ok = false, reason = "could not begin recording" } end
local ok, err = pcall(function()
    -- changes here, idempotent (see note 03)
    local f = workspace:FindFirstChild("ZZ_LightPass") or Instance.new("Folder")
    f.Name = "ZZ_LightPass"; f.Parent = workspace
end)
CHS:FinishRecording(id, ok and Enum.FinishRecordingOperation.Commit or Enum.FinishRecordingOperation.Cancel)
return { ok = ok, err = err and tostring(err) }
```
Key points:
- Finish **always**, including on error. A pcall wraps the changes, and Cancel reverts a half-done edit.
- Use a clear display name, so the owner sees "Claude: arena light pass" in the undo history.
- Make one recording per logical change, not per instance.

## Applying it to SMASH
- **Installers** ([17](17%20Installer%20pattern%20anatomy%20-%20DRY_RUN%20anchors%20backups.md)): wrap the apply phase in a recording. Then Ctrl+Z is a second undo path alongside the backup-and-rollback script. Keep the `UltimateBackups` copies too. Undo history does not survive closing Studio.
- **Script edits** done with exact `Source =` replacement also belong inside a recording.
- **When preflight finds an open recording** ([01](01%20Studio%20MCP%20session%20preflight.md)): don't call Cancel on someone else's recording. The doc says Cancel ignores the identifier, so it could revert another session's work. Tell the owner. The vault's earlier fix was a Studio restart after saving.

## Failure checklist
- A recording begun but never finished, because the code errored before `FinishRecording`.
- Cancelling a recording you didn't open.
- Expecting undo after Studio restarts.
- Recording changes made during Play. The service doesn't apply at runtime.
- Calling `SetWaypoint` alone: that older style still works but doesn't group cleanly with other tools' recordings.

## Sources
- [ChangeHistoryService reference](https://create.roblox.com/docs/reference/engine/classes/ChangeHistoryService): read as the raw YAML from creator-docs on 2026-10-25. It covers the member list, the Commit/Cancel/Append semantics, the note that Cancel ignores the identifier, and that the service is not enabled at runtime.
- Project memory: the stale-overwrite incident with `edit_script_lines` while a recording was in progress.

## Evidence limits
The API semantics come from the reference. Whether MCP-executed code counts as a "plugin" caller for recordings, and how the undo entry appears, is untested.

## Next exercise
In a scratch place (not SMASH), run the recipe. Confirm that one undo entry appears with the display name and that Ctrl+Z removes the folder. Then force an error inside the pcall and confirm Cancel leaves nothing behind.

Related: [Track P index](INDEX.md) · [06 script edits](06%20Script%20edits%20-%20multi_edit%20versus%20exact%20Source%20replacement.md) · [17 installer](17%20Installer%20pattern%20anatomy%20-%20DRY_RUN%20anchors%20backups.md) · [Backups and naming](../../../14%20Studio%20Production/Workflows/Backups%20and%20naming.md)
