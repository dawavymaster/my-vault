> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau Error Handling

Luau raises errors with `error` and catches them with `pcall` or `xpcall`; there is no try/catch syntax.

- `error(msg, level?)` - throws. `level = 2` blames the caller, useful in validation helpers. Can throw any value, including tables.
- `assert(cond, msg)` - errors if `cond` is falsy, otherwise returns its arguments.
- `pcall(f, ...)` returns `true` plus every result, or `false` plus the error message. Checked 2026-10-22 on [Luau globals](https://create.roblox.com/docs/reference/engine/globals/LuaGlobals).
- `xpcall(f, handler, ...)` returns `true` plus every result, or `false` plus whatever `handler` returns. The handler receives the original error object and keeps the stack of `f`, which `debug.info` or `debug.traceback` can read. `pcall` does not do that.
- **Always pcall** web/engine calls that can fail: DataStoreService, [[HttpService]], MarketplaceService, `TeleportService`, `GetUserIdFromNameAsync`. Retry with backoff.
- Do **not** wrap everything in pcall - hiding bugs makes them harder to find.
- An error in a connection handler or spawned thread only kills that thread.
- Error messages from the engine are strings with "Script:Line:" prefixes.

```lua
local ok, result = pcall(function()
    return store:GetAsync(key)
end)
if not ok then
    warn("Load failed:", result)
end

xpcall(riskyFn, function(err)
    warn(debug.traceback(tostring(err), 2))
end)
```

## Links
[[Luau Language]] - DataStoreService - [[HttpService]] - [[task Library]] - [[Coroutines]] - [[Luau __index and __newindex]] - [[Roblox Wiki]]
