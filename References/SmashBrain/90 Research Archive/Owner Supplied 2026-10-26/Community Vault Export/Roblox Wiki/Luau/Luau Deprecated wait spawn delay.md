> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau Deprecated wait spawn delay

The global `wait()`, `spawn()` and `delay()` are deprecated; use `task.wait`, `task.spawn`/`task.defer` and `task.delay` from the [[task Library]].

- **`wait(n)`** was throttled: minimum about 1/30 s, and under load it could resume much later than asked. `task.wait` resumes on the next Heartbeat after the time passes.
- **`spawn(f)`** did not run immediately - it waited a frame or more and was throttled. Use `task.spawn` (now) or `task.defer` (end of frame).
- **`delay(t, f)`** had the same throttling; use `task.delay`.
- Other legacy APIs to avoid: `Instance:remove()` (use `Destroy`), lowercase `:connect()` (use `:Connect()`), `tick()` (use `os.time`/`os.clock`), `game.Workspace` is fine but `workspace` is shorter, `getfenv`/`setfenv` (disable optimizations), `Debris` is fine but `task.delay` + `Destroy` is clearer.
- Old free models and tutorials still use these; replace them when you touch the code.
- Script Analysis flags deprecated calls.

```lua
-- old
spawn(function() wait(1) print("hi") end)
-- new
task.spawn(function() task.wait(1) print("hi") end)
```

## Links
[[Luau Language]] - [[task Library]] - [[Coroutines]] - [[Luau os and Time Functions]] - [[Luau Common Gotchas]] - [[Instance Destroy and Cleanup]] - [[Roblox Wiki]]
