> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Cyclic Module Require

> [!success] Checked 2026-10-22
> [Module scripts](https://create.roblox.com/docs/scripting/module).

`require` runs a ModuleScript once and returns one value. That value cannot be nil. Later requires on the same side of the client-server boundary get the same reference, so a change to a returned table is visible to every later require. The server and each client each get their own reference.

If two modules require each other while the first require is still running, the error is `Requested module was required recursively`. Require the other module inside a function that runs later, or pass the dependency in after both modules have returned.

A client should `WaitForChild` the module. The server copy and the client copy are not the same table.

## Links
[[ModuleScripts]] · [[Luau require Patterns]] · [[Client-Server Model]] · [[Luau Language]]
