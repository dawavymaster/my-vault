> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Coroutines

> [!warning] The two page renders name the type differently
> Checked 2026-10-22. [coroutine](https://create.roblox.com/docs/reference/engine/libraries/coroutine). The markdown signatures type the thread argument as `thread`, and `create` says it returns a `thread`. The HTML summary types that same argument as `coroutine`.

A coroutine is a `thread`. `create(f)` takes a Luau function, returns a thread that starts `suspended`, and does not run it. The first `resume` passes its extra arguments into `f`.

`resume` returns `true` plus the values passed to `yield`, or the values the body returned. On an error it returns `false` plus the error message. It does not raise. `wrap(f)` returns a function that resumes the same way and returns those values directly, without the boolean. An error is raised at that call.

`status` is one of four strings:

- `suspended` — not started yet, or waiting in `yield`.
- `running` — running right now.
- `normal` — active because it resumed another coroutine.
- `dead` — the body returned or threw. It cannot be used further.

`yield(...)` passes those values back to `resume`, and returns whatever the next `resume` passes in. Yielding inside a metamethod or a C function is prohibited. `pcall` and `xpcall` are the exception. `isyieldable` is true when the current coroutine can yield safely.

`running` returns the current coroutine, or `nil` on the main thread. The page says the main thread is not a coroutine, and that `running` only returns threads made by `create` or `wrap`.

`close` puts the coroutine in the dead state. It returns `true`, unless the coroutine is in an error state, in which case it returns `false` and the error message. A coroutine that is running cannot be closed. A closed coroutine cannot be resumed. The page does not publish a stack-depth limit.

`finally(co, callback)` runs when the coroutine reaches a terminal state, at most once, in reverse registration order. The callback is `("finished", ...results)`, `("error", err)`, or `("cancelled")` after `close` or `task.cancel`. During `resume` or `close`, those calls return only after the callbacks finish. Callbacks run on the calling thread and may yield. If one errors, later callbacks are skipped and the call returns `false` plus that error. Registering on a dead coroutine raises. A wrapped coroutine that still has callbacks raises `cannot run finalizers from a wrapped coroutine`. If the engine resumes it, or `task.cancel` closes it, callbacks run on a separate thread and errors are reported as script errors. See [[task Library]].

## Links
[[Luau Language]] · [[Luau debug Library]] · [[Luau Error Handling]] · [[task Library]] · [[Luau Data Types]]
