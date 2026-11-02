---
title: "execute_luau read-only probe library"
tags: [tools, studio, luau, probes, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# execute_luau read-only probe library

## Purpose
These are ready-made read-only Luau probes for Edit mode. Each returns a compact table that can go straight into an evidence receipt. Probes answer "what is there" before anyone changes anything, and they are safe to repeat.

## Mechanism
Edit-mode `execute_luau` runs with plugin-level permission, so it can read `Script.Source`, which game code cannot do at runtime. Every probe:
- returns a table;
- caps its output so a big place doesn't flood the context;
- creates nothing.

## Probes
**P1. Script inventory by text** (find every script containing a marker):
```lua
local needle, hits, cap = "V132", {}, 40
for _, s in game:GetDescendants() do
    if s:IsA("LuaSourceContainer") then
        local ok, src = pcall(function() return s.Source end)
        if ok and string.find(src, needle, 1, true) then
            table.insert(hits, { path = s:GetFullName(), len = #src })
            if #hits >= cap then break end
        end
    end
end
return hits
```
Use plain find (`, 1, true`). The project has been hurt before by pattern characters such as `(` breaking a match without any error.

**P2. Script size and limits risk:**
```lua
local out = {}
for _, s in game:GetDescendants() do
    if s:IsA("LuaSourceContainer") then
        local n = #s.Source
        if n > 150000 then table.insert(out, { s:GetFullName(), n }) end
    end
end
table.sort(out, function(a, b) return a[2] > b[2] end)
return out
```
Vault rule: keep each script under about 195k characters.

**P3. Instance census:**
```lua
local counts = {}
for _, d in workspace:GetDescendants() do counts[d.ClassName] = (counts[d.ClassName] or 0) + 1 end
local top = {}
for k, v in counts do table.insert(top, { k, v }) end
table.sort(top, function(a, b) return a[2] > b[2] end)
return { total = #workspace:GetDescendants(), top = { table.unpack(top, 1, 15) } }
```

**P4. Attribute dump for one hero or skin template:**
```lua
local t = game:GetService("ServerStorage"):FindFirstChild("SkinTemplates327")
if not t then return "missing" end
local out = {}
for _, m in t:GetChildren() do out[m.Name] = m:GetAttributes() end
return out
```

**P5. Backups present:**
```lua
local f = game:GetService("ServerStorage"):FindFirstChild("UltimateBackups")
if not f then return {} end
local names = {}
for _, b in f:GetChildren() do table.insert(names, b.Name) end
table.sort(names)
return names
```

**P6. Workspace streaming settings** (needed before any capture claim; see [12](12%20StreamingEnabled%20capture%20gotchas.md)):
```lua
return { streaming = workspace.StreamingEnabled, min = workspace.StreamingMinRadius,
    target = workspace.StreamingTargetRadius, behavior = tostring(workspace.ModelStreamingBehavior) }
```

**P7. Remote surface** (security audits):
```lua
local r = {}
for _, d in game:GetDescendants() do
    if d:IsA("RemoteEvent") or d:IsA("RemoteFunction") or d:IsA("UnreliableRemoteEvent") then
        table.insert(r, d:GetFullName())
    end
end
return { n = #r, sample = { table.unpack(r, 1, 30) } }
```

**P8. Line context around a marker** (before writing an anchor):
```lua
local s = game:GetService("ServerScriptService"):FindFirstChild("X", true)
local src = s.Source
local a = string.find(src, "MARKER", 1, true)
return a and string.sub(src, math.max(1, a - 300), a + 300) or "not found"
```

## Applying it to SMASH
- Run P5 and P1 before any installer, so the DRY_RUN's expected counts can be checked against what is really there.
- Run P2 after any installer, to catch a script that has grown past the size limit.
- Before a performance claim, run P3 and P6 together with the [SceneAnalysisService probes](14%20SceneAnalysisService%20performance%20probes.md).

## Failure checklist
- Iterating `game:GetDescendants()` on a huge place in one call can freeze Studio. Cap the output, or iterate one service at a time.
- `pcall` around `.Source`: some containers (CoreGui and locked items) throw an error when read.
- Returning whole sources and flooding the context.
- Using `string.find` with a pattern when you meant a plain string.

## Sources
- [Testing workflow](../../../10%20Optimization%20and%20QA/Production%20Guides/Testing.md): Source is readable only by plugins and MCP, not by game code.
- Project memory: the plain `string.find` lesson (gsub with a marker containing "(" failed silently).
- [Streaming docs](https://create.roblox.com/docs/workspace/streaming): property names, read on 2026-10-25.

## Evidence limits
These probes were written for this note and have not been run. Property names were checked against the engine docs. Probe runtime on the full place is unmeasured.

## Next exercise
Run P2 and P3 on the live place in a read-only session. Save the results as the first baseline in History, so later growth can be measured.

Related: [Track P index](INDEX.md) · [03 safe patterns](03%20execute_luau%20safe%20patterns.md) · [19 anchors](19%20Anchor%20design%20for%20source%20patches.md) · [30 limits audit](30%20Offline%20script%20limits%20audit.md)
