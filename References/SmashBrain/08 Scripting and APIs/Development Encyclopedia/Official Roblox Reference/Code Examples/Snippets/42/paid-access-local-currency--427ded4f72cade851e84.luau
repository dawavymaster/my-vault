local MarketplaceService = game:GetService("MarketplaceService")
local Players = game:GetService("Players")

local PLACE_ID = game.PlaceId

local function onPlayerAdded(player: Player)
  local success, ownsAccess = pcall(function()
    return MarketplaceService:PlayerOwnsAssetAsync(player, PLACE_ID)
  end)

  if success then
    if ownsAccess then
      -- Grant full access to the experience
    else
      -- Player is in demo mode: show limited content or
      -- prompt them to purchase
    end
  else
    warn("Failed to check ownership for", player.Name)
  end
end

Players.PlayerAdded:Connect(onPlayerAdded)
