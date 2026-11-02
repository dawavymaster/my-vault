> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - extras
  - topic-ui-gui
---
# Extras - UI GUI

Added on top of the Drive notes in [[skill_ui_gui]]: fixes I checked against create.roblox.com/docs, gaps I filled, and an original example.

## Fixes, checks and gaps
- **Checked:** "use Scale sizes plus AnchorPoint, not Offset" and "UIAspectRatioConstraint for squares" are correct and the #1 fix for UI that breaks on phones.
- **Gap filled:** one reusable button-feedback function (hover/press scale) so every button feels alive.

## Original Luau example
```lua
-- LocalScript (ModuleScript recommended): button juice
local TweenService = game:GetService("TweenService")
local function juice(btn: GuiButton)
	local scale = btn:FindFirstChildOfClass("UIScale")
	if not scale then scale = Instance.new("UIScale"); scale.Parent = btn end
	local function to(s) TweenService:Create(scale, TweenInfo.new(0.08), { Scale = s }):Play() end
	btn.MouseEnter:Connect(function() to(1.06) end)
	btn.MouseLeave:Connect(function() to(1) end)
	btn.MouseButton1Down:Connect(function() to(0.94) end)
	btn.MouseButton1Up:Connect(function() to(1.06) end)
end
```

## Links
Drive hub: [[skill_ui_gui]] · Second Brain: Skill - UI and GUI · Second Brain Home · Index: [[Drive Import Home]]
