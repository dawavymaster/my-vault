---
title: "execute_luau safe patterns"
tags: [tools, studio, mcp, luau, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# execute_luau safe patterns

## Purpose
`execute_luau` is the most powerful tool Claude has in Studio and the one that has done the most damage in this project. One test left 60 duplicate `FX135` clones after a timeout made the call retry. This note is the set of rules and code shapes that make a call safe to repeat.

## Mechanism
The official tool description says three things that matter:
- the code runs on Studio's main thread;
- Studio is frozen until the code yields;
- the call can't be stopped, and the MCP connection may drop.

Heavy work should be split into chunks with one `task.wait()` per chunk. Large subtrees should be parented in small pieces, because the cost of a `.Parent` write grows with the size of the subtree being inserted. When a call times out, the client may retry it. So any code that isn't **idempotent** can run twice.

## Six rules
1. **Return data, don't print it.** Return a table. The result comes back as structured text, and `print` output goes to a log you then have to fetch.
2. **Make it idempotent.** Check before you create. Name anything temporary with a `ZZ` prefix and your task tag, so a second run finds and reuses it instead of duplicating it.
3. **Never `require` live game modules from MCP.** SMASH modules (FX135, Cues and others) yield on GameClock150. The call hangs, times out and is retried. To exercise runtime code, use Play mode ([07](07%20Play-mode%20testing%20with%20Client%20and%20Server%20datamodels.md)) or the QAUlt188 harness, which is designed to be required through `:Clone()`.
4. **Bound every loop.** Any wait-for-state loop needs both `task.wait()` and a deadline (`os.clock() + 5`).
5. **Chunk bulk writes.** Write about 1000 items per chunk, build each chunk in an unparented container, parent it, then call `task.wait()`.
6. **Separate read and write calls.** A probe call never writes. A write call reports exactly what it changed, so the receipt can be checked.

## Code shapes
Idempotent temporary object:
```lua
local SS = game:GetService("ServerStorage")
local tag = "ZZ_P_probe_20261025"
local f = SS:FindFirstChild(tag) or Instance.new("Folder")
f.Name = tag
f.Parent = SS
return { created = f:GetAttribute("n") == nil, path = f:GetFullName() }
```
Chunked creation:
```lua
local items, CHUNK = {}, 500 -- fill items from your data
local root = workspace:FindFirstChild("ZZ_Build") or Instance.new("Folder")
root.Name = "ZZ_Build"; root.Parent = workspace
for i = 1, #items, CHUNK do
    local box = Instance.new("Folder"); box.Name = "chunk" .. i
    for j = i, math.min(i + CHUNK - 1, #items) do
        local p = Instance.new("Part"); p.Anchored = true; p.CFrame = items[j]; p.Parent = box
    end
    box.Parent = root
    task.wait()
end
return { chunks = math.ceil(#items / CHUNK) }
```
Bounded wait:
```lua
local deadline = os.clock() + 5
while not workspace:FindFirstChild("Arena") and os.clock() < deadline do task.wait(0.1) end
return { found = workspace:FindFirstChild("Arena") ~= nil }
```

## Applying it to SMASH
- The lobby often holds more than 1500 tracked parts, which puts `F.Busy()` on and silently skips FX helpers. A probe should report that count instead of assuming effects will show.
- Long scripts (about 195k characters): return `#src` and a hash-like checksum (for example the sum of byte values modulo 2^31), not the whole source.
- Temporary objects get deleted at the end of the task, and the receipt records the deletion.

## Failure checklist
- Could a retry create a second copy? Then the code isn't idempotent.
- Is there an unbounded `while` loop?
- Does the code `require` a game module?
- Did the call return the evidence, or only print it?
- Was a large model parented in one write?
- Did you write to the place while Play was running? Edits made during Play are lost when it stops, and they mislead the owner.

## Sources
- `mcp__Roblox_Studio__execute_luau` schema description, loaded 2026-10-25: main thread, chunking, parent cost, `task.wait` in wait loops.
- Project memory and [Testing workflow](../../../10%20Optimization%20and%20QA/Production%20Guides/Testing.md): the FX135 duplicate incident and the rule against requiring game modules.

## Evidence limits
These patterns are derived from the tool's own guidance and past incidents. None was executed in this research session.

## Next exercise
Run the idempotent-folder snippet twice in a row through the official route. Confirm `created` is true and then false, and that only one folder exists. Delete it and record the result.

Related: [Track P index](INDEX.md) · [04 probe library](04%20execute_luau%20read-only%20probe%20library.md) · [17 installer](17%20Installer%20pattern%20anatomy%20-%20DRY_RUN%20anchors%20backups.md) · [66 failure catalogue](66%20Tool%20session%20failure%20catalogue.md)
