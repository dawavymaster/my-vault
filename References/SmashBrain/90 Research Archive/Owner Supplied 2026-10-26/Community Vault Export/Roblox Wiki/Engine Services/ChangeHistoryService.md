> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# ChangeHistoryService

ChangeHistoryService records undo/redo steps in Studio. Every [[Studio Plugins]] that edits the place should use it so Ctrl+Z works.

- `TryBeginRecording(name)` returns an id, or nil if this plugin already has a recording open or the user is in a solo playtest. Call it before the edits. Checked 2026-10-22 on [ChangeHistoryService](https://create.roblox.com/docs/reference/engine/classes/ChangeHistoryService).
- `FinishRecording(id, Commit)` adds a waypoint. `Cancel` reverts the recording and ignores the id. `Append` merges into the previous waypoint. A mismatched id errors, except for Cancel. Finish does nothing while an undo or redo is in progress.
- `SetWaypoint` still exists and is marked to be deprecated. Prefer the recording calls.
- The service is not enabled at runtime. Calls in a running experience do nothing. The methods are PluginSecurity.

```lua
local CHS = game:GetService("ChangeHistoryService")
local id = CHS:TryBeginRecording("Align parts")
if id then alignSelection(); CHS:FinishRecording(id, Enum.FinishRecordingOperation.Commit) end
```

## Links
[[Engine Services]] - [[Studio Plugins]] - [[Roblox Studio]] - RunService - [[Version History]] - [[Roblox Wiki]]
