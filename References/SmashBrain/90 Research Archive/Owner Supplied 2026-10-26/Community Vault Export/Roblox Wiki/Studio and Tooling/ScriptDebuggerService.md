> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# ScriptDebuggerService

> [!warning] Checked 2026-10-22
> [ScriptDebuggerService](https://create.roblox.com/docs/reference/engine/classes/ScriptDebuggerService). The page says these APIs are in beta and can break. Every listed member is PluginSecurity and thread-unsafe. Behavior with parallel Luau is undefined.

This is the programmatic Studio debugger for a playtest. The click-to-break workflow is still [[Luau Debugger Breakpoints and Watch]]. This page does not say it replaces the deprecated [[DebuggerManager]] global.

- `AddBreakpoint` takes a script and a dictionary. `Line` is required and 1-based. `Enabled` defaults to true. `ContinueExecution` defaults to false, and true means the play session does not pause. A condition is a Luau expression. A log message is a comma-separated list of expressions. The same script and line is replaced, not stacked. The result is `Verified`, `Line`, and an optional `Message`.
- An edit-place breakpoint stays on that script instance and does not copy onto clones. It is copied onto the matching scripts in play data models when the playtest starts. A breakpoint set during play copies onto clones in that same data model and onto matching scripts in other data models.
- `RemoveBreakpoint` returns false when that line has no breakpoint. `ClearBreakpoints` removes every breakpoint in every script.
- `Pause` returns immediately and pauses at the next safe point. It does nothing if the session is already stopped. `OnStopped` then reports the pause reason.
- `GetThreads`, `GetRootVariables`, and `GetVariables` are empty unless the session is stopped on a breakpoint or an exception. They are also empty when the stop came from `Pause`.
- `GetStackTrace` is innermost frame first. `startFrame` is an optional 1-based page index. `Evaluate` runs in that frame, or globally when `frameId` is omitted.
- After `Resumed`, frame ids and variable references from those threads are invalid. Do not change the data model, throw, or yield inside `Resumed` or `OnStopped`.
- Only one `OnStopped` callback exists per data model, and the play model does not inherit the edit model's callback. Returning nothing, or throwing, is treated as resume. If you set the callback while already stopped and the previous value was nil, it runs immediately. A step action must include `threadId`.

The page publishes no cap on breakpoints, frames, or variable depth.

## Links
[[Studio and Tooling]] · [[DebuggerManager]] · [[Luau Debugger Breakpoints and Watch]] · [[Actor Thread Safety]]
