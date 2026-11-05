--!strict
--[[
	Responsive (StarterPlayerScripts.Lib) - client helper, not a Controller.
	Responsive.attach(gui, maid) adds a UIScale to a ScreenGui and keeps it at
	UiConfig.scaleFor(viewport) as the window or device orientation changes.
	Standards: System/Luau-Architecture §1.4, System/Memory-Management (the UIScale and the
	viewport connection go into the caller's screen Maid).
]]

local ReplicatedStorage = game:GetService("ReplicatedStorage")

local UiConfig = require(ReplicatedStorage:WaitForChild("UiConfig"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))

local Responsive = {}

function Responsive.attach(gui: ScreenGui, maid: Maid.Maid): UIScale
	local scale = Instance.new("UIScale")
	scale.Name = "ResponsiveScale"
	local function update()
		local camera = workspace.CurrentCamera
		if camera then
			local v = camera.ViewportSize
			scale.Scale = UiConfig.scaleFor(v.X, v.Y)
		end
	end
	update()
	scale.Parent = gui
	maid:Give(scale)
	local camera = workspace.CurrentCamera
	if camera then
		maid:Give(camera:GetPropertyChangedSignal("ViewportSize"):Connect(update))
	end
	return scale
end

return Responsive
