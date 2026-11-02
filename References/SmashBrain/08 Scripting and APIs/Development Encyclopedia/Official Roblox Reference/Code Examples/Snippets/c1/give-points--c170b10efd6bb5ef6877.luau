   --In ServerScriptService, create a script named PlayerSetup with the contents below.

   local Players = game:GetService("Players")

   local function onPlayerJoin(player)
   	local leaderstats = Instance.new("Folder")
   	leaderstats.Name = "leaderstats"
   	leaderstats.Parent = player

   	-- Example of an IntValue
   	local points = Instance.new("IntValue")
   	points.Name = "Points"
   	points.Value = 0
   	points.Parent = leaderstats
   end

   -- Run onPlayerJoin when the PlayerAdded event fires
   Players.PlayerAdded:Connect(onPlayerJoin)
   