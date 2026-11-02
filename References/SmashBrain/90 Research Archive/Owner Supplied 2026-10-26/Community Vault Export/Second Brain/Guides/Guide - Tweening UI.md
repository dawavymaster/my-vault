> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, guide]
---
# Guide - Tweening UI

**Use this for:** opening/closing menus, button bounces, notifications, fading text. Do it in a **LocalScript**; tweening UI on the server is pointless and costs network.

## Steps (official pattern)
1. Set the object's **AnchorPoint** (e.g. `Vector2.new(0.5, 0.5)` to scale/rotate from the centre).
2. Make a `TweenInfo.new(time, EasingStyle, EasingDirection, repeatCount, reverses, delay)`.
3. `TweenService:Create(object, tweenInfo, { Property = target })`, then `:Play()`.
4. Use `tween.Completed:Wait()` or `:Connect` to chain or clean up.

## Code: a pop-open menu and a bouncy button
```lua
local TweenService = game:GetService("TweenService")
local menu = script.Parent.ShopFrame
local openButton = script.Parent.OpenButton

menu.AnchorPoint = Vector2.new(0.5, 0.5)
menu.Position = UDim2.fromScale(0.5, 0.5)
local OPEN_SIZE = UDim2.fromScale(0.5, 0.6)

local popInfo = TweenInfo.new(0.25, Enum.EasingStyle.Back, Enum.EasingDirection.Out)
local closeInfo = TweenInfo.new(0.15, Enum.EasingStyle.Quad, Enum.EasingDirection.In)
local isOpen = false

local function setOpen(open: boolean)
	isOpen = open
	if open then
		menu.Size = UDim2.fromScale(0, 0)
		menu.Visible = true
		TweenService:Create(menu, popInfo, { Size = OPEN_SIZE }):Play()
	else
		local t = TweenService:Create(menu, closeInfo, { Size = UDim2.fromScale(0, 0) })
		t.Completed:Once(function()
			if not isOpen then menu.Visible = false end
		end)
		t:Play()
	end
end

openButton.Activated:Connect(function() setOpen(not isOpen) end)

-- hover bounce with a UIScale (keeps layouts intact)
local scale = Instance.new("UIScale")
scale.Parent = openButton
local hoverInfo = TweenInfo.new(0.1)
openButton.MouseEnter:Connect(function() TweenService:Create(scale, hoverInfo, { Scale = 1.1 }):Play() end)
openButton.MouseLeave:Connect(function() TweenService:Create(scale, hoverInfo, { Scale = 1 }):Play() end)
```

## What you can tween
Any number-like property: `Position`, `Size` (UDim2), `Rotation`, `BackgroundTransparency`, `TextTransparency`, `ImageTransparency`, `BackgroundColor3`, `UIScale.Scale`, `UIStroke.Transparency`, `UIGradient.Offset`. Not booleans or strings (`Visible`, `Text`).

## Gotchas
- A new tween on the same property cancels the old one, which is fine. Don't run two loops fighting over it.
- `GuiObject:TweenSize` / `TweenPosition` are legacy; use TweenService.
- Use **Scale** UDim2 values so menus fit phones (UDim2 Scale vs Offset).
- `EasingStyle.Back` / `Elastic` overshoot, which suits pop-ins. Use `Quad`/`Sine` for subtle fades.

## Official / source docs
- https://create.roblox.com/docs/ui/animation
- https://create.roblox.com/docs/reference/engine/classes/TweenService

## Related notes
- [[Guide - Game Passes and Developer Products Shop]]
- [[Guide - Round System]]

## Skills
- Skill - UI and GUI
- Skill - Animation
- Skill - Performance

## In my existing vault
- TweenService
- Tweening UI
- UI Animation Juice
- UDim2 Scale vs Offset
- GuiButton Activated Event

Back to Second Brain Home
