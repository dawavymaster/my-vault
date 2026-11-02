local Players = game:GetService("Players")
local PolicyService = game:GetService("PolicyService")
local Workspace = game:GetService("Workspace")

local player = Players.LocalPlayer


-- Get the policy info for the user
	local success, result = pcall(PolicyService.GetPolicyInfoForPlayerAsync, PolicyService, player)
	if success and result then
		if not result.AreAdsAllowed then

			-- Remove ineligible user from accessing the game
			player:Kick("You are ineligible to access the game.")
		end
	else
		print("Failed to get policy for player", player.Name, "Exception:", result)
	end
