   local Players = game:GetService("Players")

   local player = Players:GetPlayerFromCharacter(character)

   if player then
   	-- Gets the player's leaderboard. Needed to get items and money
   	local playerStats = player:FindFirstChild("leaderstats")
   end
   