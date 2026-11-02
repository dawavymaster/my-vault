> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Parallel Luau Actors in Server Code

Parallel Luau lets scripts under an `Actor` instance run work on multiple threads, which can free server time for networking and physics.

- Place a Script under an `Actor`; call `task.desynchronize()` to run in parallel and `task.synchronize()` before touching most instances or firing remotes. Calling either method from a script that is not under an Actor errors. A ModuleScript may call them only when an Actor script required it. Checked 2026-10-22 on [task](https://create.roblox.com/docs/reference/engine/libraries/task).
- `RBXScriptSignal:ConnectParallel` runs a handler in the parallel phase directly.
- Share data between actors with `SharedTable` or `Actor:SendMessage` / `BindToMessage`.
- Good for heavy pure math: pathing, raycast batches, NPC AI, procedural generation.
- Remotes and most instance writes must happen in the serial phase, so network code stays serial.
- Measure with the [[MicroProfiler]] before adding actors; small jobs get slower due to overhead.

## Links
[[Networking and Security]] · [[Script vs LocalScript vs ModuleScript]] · [[Network Bandwidth Budgets]] · [[task Library]] · [[Luau]] · [[MicroProfiler]] · [[Roblox Wiki]]
