  local ConfigService = game:GetService("ConfigService")
  local Players = game:GetService("Players")

  local function onPlayerAdded(player)
      local playerConfigSnapshot = ConfigService:GetConfigForPlayerAsync(player)
      local bossHealth = playerConfigSnapshot:GetValue("bossHealth")
  end

  Players.PlayerAdded:Connect(onPlayerAdded)
  