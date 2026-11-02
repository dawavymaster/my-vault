local GuiService = game:GetService("GuiService")
local Players = game:GetService("Players")

-- Get user ID by username
local success, userId = pcall(function()
	return Players:GetUserIdFromNameAsync("RobloxUser")
end)

if success then
	GuiService:InspectPlayerFromUserId(userId)
end
