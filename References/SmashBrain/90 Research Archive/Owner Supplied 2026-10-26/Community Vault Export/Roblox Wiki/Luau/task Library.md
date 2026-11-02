> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# task Library

The `task` library talks directly to Roblox's task scheduler to run, delay and cancel threads; it replaces the old `wait`, `spawn` and `delay` globals.

- `task.spawn(f, ...)` resumes immediately in the same phase the caller is in, serial or parallel. It returns the thread. Checked 2026-10-22 on [task](https://create.roblox.com/docs/reference/engine/libraries/task).
- `task.defer(f, ...)` waits until the end of the current resume point in this frame. Same phase rule as spawn.
- `task.delay(seconds, f, ...)` resumes on the next Heartbeat after that many seconds. A duration of 0 is the next Heartbeat. It is not throttled. It returns the thread.
- `task.wait(seconds?)` yields until the next Heartbeat after the duration. The default is 0, which matches `Heartbeat:Wait()`. It returns only the elapsed time.
- `task.cancel(thread)` closes a thread so the scheduler cannot resume it. Cancelling the running thread, or a thread that has resumed another coroutine, errors today. Do not build logic that depends on that error staying.
- `task.desynchronize()` and `task.synchronize()` only work in a script under an [[Luau Parallel Luau and Actors|Actor]], or in a ModuleScript required by one. Calling them outside an Actor errors. `desynchronize` does nothing if you are already parallel. `synchronize` does nothing if you are already serial.
- Errors in a spawned thread do not stop the caller.
- For per-frame work use RunService events, not `while true do task.wait() end` loops.

```lua
local thread = task.delay(5, function()
    print("bomb exploded")
end)
-- defused early:
task.cancel(thread)
```

## Links
[[Luau Language]] - [[Coroutines]] - [[Luau Deprecated wait spawn delay]] - [[Luau Error Handling]] - RunService - [[Luau Parallel Luau and Actors]] - [[Roblox Wiki]]
