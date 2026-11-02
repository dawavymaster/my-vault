> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Actor Thread Safety

> [!success] Checked 2026-10-22
> [Parallel Luau](https://create.roblox.com/docs/scripting/multithreading).

A script under an `Actor` still runs serially until it calls `task.desynchronize()` or the connection was made with `ConnectParallel`. `desynchronize` yields until the next parallel opportunity. `synchronize` returns to serial.

Scripts in the same Actor always run one after another. You need more than one Actor to use more than one core. A script nested under several Actors belongs to the closest ancestor. Do not parent an Actor to another Actor unless that is the ownership you want.

`require` is not allowed in the parallel phase. Require the module while the thread is still serial. Each Actor gets its own module state. See [[ModuleScripts]].

If an API member has no thread-safety tag, it is Unsafe. Unsafe cannot be read or called in parallel. Read Parallel can be read, not written. Local Safe can be used inside the same Actor and only read by other Actors. Safe can be read, written, and called. The engine blocks an illegal parallel access.

`SendMessage` does not wait for the receiver. A message goes to one Actor, and only scripts under that Actor can bind it. `BindToMessage` runs the callback in serial. `BindToMessageParallel` runs it in parallel. A `SharedTable` is not copied when you send it. An update is visible to every Actor immediately.

## Links
[[Luau Parallel Luau and Actors]] · [[SharedTable]] · [[task Library]] · [[ModuleScripts]] · [[Luau Language]]
