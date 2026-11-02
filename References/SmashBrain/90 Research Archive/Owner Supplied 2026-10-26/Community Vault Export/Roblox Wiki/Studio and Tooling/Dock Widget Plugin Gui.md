> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Dock Widget Plugin Gui

> [!success] Checked 2026-10-22
> [DockWidgetPluginGui](https://create.roblox.com/docs/reference/engine/classes/DockWidgetPluginGui) and [Plugin](https://create.roblox.com/docs/reference/engine/classes/Plugin).

Create the panel with `plugin:CreateDockWidgetPluginGuiAsync(pluginGuiId, info)`. `CreateDockWidgetPluginGui` is deprecated. `pluginGuiId` must stay the same across sessions. Studio uses it to restore the dock position and whether the widget was open.

`DockWidgetPluginGuiInfo.new` defaults to docked on the right, enabled false, and it does not override a restored enabled state. `FloatingXSize` and `FloatingYSize` are the starting size only while the dock state is `Float`. `MinWidth` and `MinHeight` are your minimums, in pixels. Each platform also enforces its own floor. The page's example is about 80 pixels wide on a Mac so the title-bar buttons fit. The page does not publish a maximum size.

`HostWidgetWasRestored` is true when Studio reopened a widget that already had a saved state. `Title` is the window title. `Enabled` shows or hides it.

## Links
[[Writing a Studio Plugin]] · [[Plugin Mouse and Settings]] · [[StudioService]] · [[Studio and Tooling]]
