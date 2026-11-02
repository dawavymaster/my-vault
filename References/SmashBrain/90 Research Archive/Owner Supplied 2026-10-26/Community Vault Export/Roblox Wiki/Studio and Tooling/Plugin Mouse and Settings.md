> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Plugin Mouse and Settings

> [!success] Checked 2026-10-22
> [Plugin](https://create.roblox.com/docs/reference/engine/classes/Plugin).

The `plugin` global exists only in a script that is running as a plugin. A ModuleScript does not receive it. Pass the reference in yourself.

`CreateToolbar(name)` builds the button group. `GetMouse` returns a `PluginMouse`, and that mouse is for use while the plugin is `Activate`d. `Unloading` fires when the plugin is disabled, uninstalled, about to update, or the place is closing. Clean up there, or the old copies stay in the place until Studio is reopened. `Deactivation` is a separate event.

`SetSetting` writes a JSON map that survives closing Studio. Arrays become string-keyed maps. A key or value with a backslash, a key with a newline, a quote, or a period can corrupt the file. Two copies of the same plugin writing at once can fail silently. Read the key back with `GetSetting` if the write matters.

## Links
[[Writing a Studio Plugin]] · [[Plugin Toolbar Buttons]] · [[StudioService]] · [[Plugin Security and Permissions]] · [[Studio and Tooling]]
