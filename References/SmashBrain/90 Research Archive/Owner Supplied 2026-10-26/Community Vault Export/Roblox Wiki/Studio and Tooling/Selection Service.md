> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Selection Service

> [!success] Checked 2026-10-22
> [Selection](https://create.roblox.com/docs/reference/engine/classes/Selection).

`Selection` is the Studio selection. It does nothing in a live game.

`Get` returns the current array, or an empty array. `Set` replaces the whole selection. `Add` and `Remove` change it. `Get`, `Set`, `Add`, and `Remove` are PluginSecurity. Use them from a plugin or the command bar.

`SelectionChanged` does not pass the new selection. Call `Get` inside the handler. The event can be connected outside a plugin, and it still only describes the Studio selection.

`SelectionThickness` is read-only. The default is 0.02. A script cannot set it.

## Links
[[Writing a Studio Plugin]] · [[ChangeHistoryService]] · [[Command Bar]] · [[Studio and Tooling]]
