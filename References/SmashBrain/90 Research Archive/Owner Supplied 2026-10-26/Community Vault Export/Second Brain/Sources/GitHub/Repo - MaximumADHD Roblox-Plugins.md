> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/repo]
source: "https://github.com/MaximumADHD/Roblox-Plugins"
---
# Repo - MaximumADHD Roblox-Plugins

**Source:** https://github.com/MaximumADHD/Roblox-Plugins

## What it is
A set of Studio plugins by MaximumADHD (a long-time Roblox engineer/community dev), built with Rojo.

## Key concepts and lessons
- Plugins: CelestialBodyDragger (drag the sun/moon to set lighting time), DecalProjector, MeshOptimization, QuickInsert, RojoMeshParts, StreamingDebugger (see what streams in), TerrainImporter (heightmap PNG to terrain), ToolGripEditor (visually set tool grips), VMFImporter (Source maps into Roblox).
- Each plugin is its own Rojo project (`default.project.json`), a clean template for making your own plugins.
- Build flow from the README: open the folder in VS Code with the Rojo extension, press Ctrl+Shift+B to deploy to the local Plugins folder.
- Safety: the repo includes `build.ps1` scripts. Read them before running anything; this vault only summarizes them.

## APIs and patterns
- `plugin:CreateToolbar()`, `toolbar:CreateButton()`
- `plugin:CreateDockWidgetPluginGui()` for panel UIs
- `ChangeHistoryService` so plugin edits can be undone

## Snippet (written for this vault, not copied)
```lua
local tb = plugin:CreateToolbar("My Tools")
local btn = tb:CreateButton("Snap", "Snap to grid", "")
btn.Click:Connect(function() print("clicked") end)
```

## Skills
- Skill - Tooling (Rojo, CI, Testing)
- Skill - Map Building
- Skill - Studio Basics

## Related
- [[Repo - Rojo]]
- [[Repo - RBXLX2VMF]]

## In my existing vault
- Studio Workflow and Tools
- Rojo
- Dock Widget Plugin Gui
- Terrain Editor Tool
- StreamingEnabled

Back to Second Brain Home
