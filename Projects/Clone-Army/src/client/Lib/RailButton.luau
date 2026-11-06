--!strict
--[[
	RailButton (StarterPlayerScripts.Lib)
	Turns a 72 px side-rail TextButton into icon-over-caption: a glossy HUD icon (HudLayout.ICONS)
	filling the top, a short stroked caption along the bottom. Returns the caption so the owner
	can update it (vault count, REBIRTH / READY!).
	Standards: System/Luau-Architecture (Lib = small client helpers, no state).
]]

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local HudLayout = require(ReplicatedStorage:WaitForChild("HudLayout"))

local RailButton = {}

function RailButton.decorate(button: TextButton, image: string, caption: string): TextLabel
	button.Text = ""

	local icon = Instance.new("ImageLabel")
	icon.Name = "Icon"
	icon.BackgroundTransparency = 1
	icon.Image = image
	icon.ScaleType = Enum.ScaleType.Fit
	icon.AnchorPoint = Vector2.new(0.5, 0)
	icon.Position = UDim2.fromScale(0.5, 0.02)
	icon.Size = UDim2.fromScale(0.76, 0.76)
	icon.Parent = button

	local label = Instance.new("TextLabel")
	label.Name = "Caption"
	label.BackgroundTransparency = 1
	label.AnchorPoint = Vector2.new(0.5, 1)
	label.Position = UDim2.fromScale(0.5, 1)
	label.Size = UDim2.fromScale(1.12, 0.36) -- overhangs the 72 px button so 7-letter captions stay legible
	label.ZIndex = icon.ZIndex + 1
	label.Font = HudLayout.FONT
	label.TextScaled = true
	label.TextColor3 = HudLayout.COLORS.text
	label.TextStrokeTransparency = 1
	label.Text = caption
	local stroke = Instance.new("UIStroke")
	stroke.ApplyStrokeMode = Enum.ApplyStrokeMode.Contextual
	stroke.Color = HudLayout.COLORS.textStroke
	stroke.Thickness = 2
	stroke.Parent = label
	label.Parent = button
	return label
end

return table.freeze(RailButton)
