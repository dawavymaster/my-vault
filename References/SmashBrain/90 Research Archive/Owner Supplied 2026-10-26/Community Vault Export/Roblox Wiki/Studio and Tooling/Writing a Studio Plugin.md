> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Writing a Studio Plugin

A plugin is a Script that uses the `plugin` global to add toolbar buttons, dock widgets and editor actions. Save it as a local plugin to test it.

- **Minimal button**:

```lua
local toolbar = plugin:CreateToolbar("My Tools")
local button = toolbar:CreateButton("Anchor All", "Anchor selected parts", "rbxassetid://0")
local Selection = game:GetService("Selection")
local CHS = game:GetService("ChangeHistoryService")

button.Click:Connect(function()
	local id = CHS:TryBeginRecording("AnchorAll")
	for _, p in Selection:Get() do
		if p:IsA("BasePart") then p.Anchored = true end
	end
	if id then CHS:FinishRecording(id, Enum.FinishRecordingOperation.Commit) end
end)
```
- **Save**: right-click the Script > Save as Local Plugin. Reloads on change.
- **Windows**: `plugin:CreateDockWidgetPluginGuiAsync(id, DockWidgetPluginGuiInfo.new(...))`. The sync `CreateDockWidgetPluginGui` is deprecated. See [[Dock Widget Plugin Gui]].
- **Settings**: `plugin:SetSetting(key, value)` / `GetSetting` persist per user.
- **Gotchas**: always wrap edits in ChangeHistoryService recording or Ctrl+Z won't undo them. Clean up connections in `plugin.Unloading`.
- **Publish**: right-click > Publish as Plugin, then list it on the Creator Store. Many devs build plugins with [[Rojo]].

## Links
[[Studio and Tooling]] | [[Dock Widget Plugin Gui]] | [[StudioService]] | [[Plugin Mouse and Settings]] | [[Plugin Toolbar Buttons]] | [[Roblox Wiki]] | [[Studio Plugins]] | [[Plugin Security and Permissions]] | [[Command Bar]] | [[Rojo]] | [[ModuleScripts]]
