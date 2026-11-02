---
title: "Script edits - multi_edit versus exact Source replacement"
tags: [tools, studio, scripts, edits, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Script edits: multi_edit versus exact Source replacement

## Purpose
Choose the right way to change a live script, and know how to prove the change stuck. There are three mechanisms: the official `multi_edit`, community line-based edits, and an exact `Source` replacement run through `execute_luau`. They fail in different ways.

## Mechanisms
- **Official `multi_edit`:** takes a dot path and a list of `{old_string, new_string, replace_all?}` pairs. They are applied in order and atomically: every edit must match or nothing changes. It works in Edit only. If the path doesn't exist it can create a script, given `className` and an empty first `old_string`. Matching is exact, including whitespace.
- **Community line edits** (`edit_script_lines`, `insert_script_lines`, `delete_script_lines`): address line numbers. A line number shifts as soon as anyone else edits the file. These are the calls that hung and landed stale overwrites during a stuck ChangeHistory recording.
- **Exact Source replacement through `execute_luau`:** read the source, check that each old fragment occurs exactly the expected number of times, replace with plain-string splicing, check that the new source compiles (`loadstring`), assign it, then read it back.

## Decision
| Situation | Use |
| --- | --- |
| One script, a few unique fragments, the owner present | `multi_edit` |
| Several scripts that must all change or none ([17](17%20Installer%20pattern%20anatomy%20-%20DRY_RUN%20anchors%20backups.md)) | an installer with a counted-anchor replacement |
| A ChangeHistory recording is stuck | exact Source replacement only, then swap the at-risk script for a fresh clone (memory) |
| You want "insert at line 120" | never; anchor on text instead |

## Exact replacement recipe (one script)
```lua
local s = game:GetService("ServerScriptService"):FindFirstChild("Combat207", true)
local OLD, NEW, EXPECT = "local KNOCK = 40", "local KNOCK = 36", 1
local src = s.Source
local n, i = 0, 1
while true do
    local a, b = string.find(src, OLD, i, true)
    if not a then break end
    n += 1; i = b + 1
end
if n ~= EXPECT then return { ok = false, found = n, crlf = string.find(src, "\r", 1, true) ~= nil } end
local a, b = string.find(src, OLD, 1, true)
local new = string.sub(src, 1, a - 1) .. NEW .. string.sub(src, b + 1)
local fn, err = loadstring(new)
if not fn then return { ok = false, compile = err } end
s.Source = new
return { ok = s.Source == new, len = #new }
```
The CRLF flag exists because the patch-set applier found sources containing `\r`, which makes anchors copied from LF files fail to match.

## Verify the write stuck
- Read back `s.Source == new` in the same call.
- Read again in a **separate** call a few seconds later. A stale overwrite would show up here.
- If another tool session is active, re-read just before reporting (memory: other AI sessions edit concurrently).

## Applying it to SMASH
- The UltimateClient101 V132 priority table overrides per-hero director variables. Edits there need the marker found with plain `string.find`, never gsub with a pattern.
- Back up before writing: clone the script into `ServerStorage.UltimateBackups/<Name>_preNNN` with its `Enabled` set to false.

## Failure checklist
- An old string that matches zero times (wrong whitespace or CRLF) or twice (not unique).
- Not checking that the result compiles.
- Using line numbers.
- Reporting success from the first read-back only.
- Editing while the owner has the script open, which can cause a conflict prompt in Studio.

## Sources
- `mcp__Roblox_Studio__multi_edit` schema (2026-10-25): atomic, exact match, Edit only, creates with className.
- `Blender/_audit/gameplay/apply_patchset.luau` (local file, read in full): count, compile, CRLF hint, backup once, read-back.
- Project memory: the stale-overwrite incident and the advice to swap in fresh clones.

## Evidence limits
The recipe is adapted from a local installer that has run in this project. The standalone snippet has not been executed. `loadstring` availability in the MCP context is assumed from the installer's guard, which checks for it.

## Next exercise
On a scratch ModuleScript, compare `multi_edit` with the exact-replacement snippet. Edit the same fragment, then try a deliberately non-unique fragment. Record which route reports the failure more clearly.

Related: [Track P index](INDEX.md) · [05 ChangeHistory](05%20Undoable%20edits%20with%20ChangeHistoryService%20recordings.md) · [19 anchors](19%20Anchor%20design%20for%20source%20patches.md) · [F38 Luau review](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/38%20Luau%20code%20review%20checklist.md)
