> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Require Cache

> [!success] Checked 2026-10-22
> [Module scripts](https://create.roblox.com/docs/scripting/module). [ModuleScript](https://create.roblox.com/docs/reference/engine/classes/ModuleScript).

A `ModuleScript` runs once in a Luau environment. The first `require` returns one value. A later `require` of that same module in that environment returns the same value, and the module does not run again.

The guide calls that return a reference. If the caller changes a returned table or `Instance`, the next `require` returns that same changed reference.

The server and a client are different environments, so each gets its own return. The class page also names the command bar as its own environment.

Neither page says that editing `Source` after the first `require` changes what a later `require` returns. Neither page names a way to run the module again.

## Links

[[Cyclic Module Require]] · [[Linked Source]] · [[ModuleScripts]]
