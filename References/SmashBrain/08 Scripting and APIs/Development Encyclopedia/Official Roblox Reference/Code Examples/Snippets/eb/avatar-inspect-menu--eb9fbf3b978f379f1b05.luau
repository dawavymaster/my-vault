local GuiService = game:GetService("GuiService")
local Players = game:GetService("Players")
local player = Players.LocalPlayer

-- Make profile-based Inspect Menu inaccessible
GuiService:SetInspectMenuEnabled(false)

local humanoid = player.Character and player.Character:FindFirstChildWhichIsA("Humanoid")
if humanoid then
	-- Get current HumanoidDescription from a player character
	local humanoidDescription = humanoid:GetAppliedDescription()

	-- Load the inspect menu from a humanoid description
	GuiService:InspectPlayerFromHumanoidDescription(humanoidDescription, player.Name)
end
