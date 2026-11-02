> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Plugin Toolbar Buttons

> [!success] Checked 2026-10-22
> [PluginToolbar](https://create.roblox.com/docs/reference/engine/classes/PluginToolbar), [PluginToolbarButton](https://create.roblox.com/docs/reference/engine/classes/PluginToolbarButton), and [Plugin](https://create.roblox.com/docs/reference/engine/classes/Plugin).

`plugin:CreateToolbar(name)` creates the ribbon group. The name is the visible label. `CreateButton(buttonId, tooltip, iconname, text)` adds one button. `text` is optional and draws under the icon. The page publishes no button cap. A shortcut can be assigned later from File > Customize Shortcuts. `CreateToolbar`, `CreateButton`, `SetActive`, and `Click` are `PluginSecurity`.

`Click` is the user action. The button can stay visually pressed. `SetActive(true)` sets that pressed state. `SetActive(false)` clears it. `Enabled` defaults to true. `false` greys the button out and blocks `Click`. Turning `Enabled` back on does not restore the state the user left. It uses the last `SetActive` value, or inactive if `SetActive` was never called. While the 3D view is hidden, buttons act as if `Enabled` were false unless `ClickableWhenViewportHidden` is true. `Enabled`, `ClickableWhenViewportHidden`, `Icon`, and `IconContent` do not save. `IconContent` accepts only asset URIs and is `PluginSecurity`.

`Activate(exclusiveMouse)` is the plugin lifecycle call. At most one plugin is activated. Activating one deactivates every other plugin, and those plugins receive `Deactivation`. `Deactivate()` turns this plugin off and disengages its `PluginMouse` if that mouse was activated. The button page adds a separate rule: `Activate()` toggles off the buttons on every other toolbar, and if every button on a toolbar is off, that toolbar's plugin is deactivated.

`Unloading` fires immediately before the plugin stops. The event body lists disabled, uninstalled, about to be updated, and the place closing. Toolbar buttons, dock widgets, and plugin GUIs are removed for you. Other instances you inserted are not.

> [!warning] The pages disagree
> The button intro says `Click` fires when the button is pressed. The event says it fires when the button is pressed and released. `Deactivation` lists `Deactivate()` and another plugin's `Activate()` as the causes. It does not mention the all-buttons-off rule. The `Unloading` see-also lines say unload happens through uninstallation, deactivation, or updating. The event body does not list deactivation, and it does list disabled and the place closing. `Activate` says activation allows mouse control through `GetMouse`. The `exclusiveMouse` parameter and `IsActivatedWithExclusiveMouse` say a `PluginMouse` can be retrieved when that flag is true. `IconContent` is described as read-only, and its write security is `PluginSecurity`.

## Links
[[Plugin Mouse and Settings]] · [[Writing a Studio Plugin]] · [[Dock Widget Plugin Gui]] · [[Plugin Security and Permissions]] · [[Studio and Tooling]]
