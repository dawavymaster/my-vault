local Players = game:GetService("Players")

local function onPlayerAdded(player)
    -- Retrieve the join data
    local launchData = player:GetJoinData().LaunchData

    -- Check for the launch data parameters you defined when creating the campaign in Ads Manager
    if launchData then
        if launchData == "AdLaunchData" then
            -- Custom logic to tailor onboarding, offer rewards, trigger effects, etc
        end
    end
end

Players.PlayerAdded:Connect(onPlayerAdded)
