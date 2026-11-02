> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-studio-workflow
source: "Google Drive folder 'aihivemind' (brain/studio_workflow), imported 2026-10-23, scrubbed"
---
# Building Studio Plugins
Skills: [[skill_studio_workflow]] (+ [[skill_ui_gui]] · [[skill_scripting_luau]])
Source: `MaximumADHD/Roblox-Plugins (ToolGripEditor, StreamingDebugger, MeshOptimization)`, `Redon-Tech/Emergency-Vehicle-Creator (src/init.server.luau, settings, chassisHandler)`
- Build with Rojo: one folder per plugin, `default.project.json` -> build .rbxm straight into Studio's Plugins folder (VS Code task Ctrl+Shift+B).
- Toolbar: `plugin:CreateToolbar(name)` then `:CreateButton(id, tooltip, icon)`. Share one toolbar across your plugins via a `_G` table so they do not each make a new one.
- Local vs published copies: if `plugin.Name:find(".rbxm")` add " (LOCAL)" to widget ids/titles so both can load at once.
- Panel: `plugin:CreateDockWidgetPluginGui(id, DockWidgetPluginGuiInfo.new(Enum.InitialDockState.Left, enabled, override))`; destroy an old widget with the same id in PluginGuiService on reload.
- Theme: map UI props to `Enum.StudioStyleGuideColor` names (MainBackground, MainText, InputFieldBackground...), apply via `settings().Studio.Theme:GetColor()`, re-apply on `Studio.ThemeChanged`.
- Undo: call `ChangeHistoryService:SetWaypoint("Did X")` after every edit (newer API: TryBeginRecording/FinishRecording).
- Persist prefs with `plugin:GetSetting/SetSetting(key)`.
- 3D preview: ViewportFrame + own Camera inside the widget; lerp camera to a focus CFrame each frame.
- Custom tools: `plugin:Activate(true)` + `plugin:GetMouse()`; `plugin:Deactivate()` to return to the select tool.
- Tool grip math: arm CFrame = handle.CFrame * grip.C1 * grip.C0:Inverse().
- Use `Selection` service to react to what the user picks; check `RunService:IsEdit()` so the plugin behaves in Play.
Related: [[g_developer_modules_setup]] · [[g_explorer_properties_tricks]] · [[d_style_editor_tokens_themes]]
Linked from: [[m_api_dump_client_tracker]]
