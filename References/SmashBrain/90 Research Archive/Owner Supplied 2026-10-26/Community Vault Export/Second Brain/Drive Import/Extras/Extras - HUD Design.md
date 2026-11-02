> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - extras
  - topic-hud-design
---
# Extras - HUD Design

Added on top of the Drive notes in [[skill_hud_design]]: fixes I checked against create.roblox.com/docs, gaps I filled, and an original example.

## Fixes, checks and gaps
- **Gap filled:** put the HUD inside the safe area. Set `ScreenGui.ScreenInsets = DeviceSafeInsets` so notches and the top bar never cover health bars.
- **Gap filled:** only update a bar when the value changes (an event like `HealthChanged`), never every frame.

## Original Luau example
```lua
-- LocalScript under a ScreenGui with Bar/Fill frames
local hum = game.Players.LocalPlayer.Character:WaitForChild("Humanoid")
local fill = script.Parent.Bar.Fill
local function update()
	fill.Size = UDim2.fromScale(math.clamp(hum.Health / hum.MaxHealth, 0, 1), 1)
end
hum.HealthChanged:Connect(update); update()
```

## Links
Drive hub: [[skill_hud_design]] · Second Brain: Skill - UI and GUI · Second Brain Home · Index: [[Drive Import Home]]
