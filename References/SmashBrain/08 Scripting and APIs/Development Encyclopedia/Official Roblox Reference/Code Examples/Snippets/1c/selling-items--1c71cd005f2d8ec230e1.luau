   local Players = game:GetService("Players")

   local player = Players:GetPlayerFromCharacter(character)

   if player then
   	-- Gets the player's leaderboard. Needed to get items and money
   	local playerStats = player:FindFirstChild("leaderstats")

   	if playerStats then
   		-- Gets the player's items and money
   		local playerItems = playerStats:FindFirstChild("Items")
   		local playerGold = playerStats:FindFirstChild("Gold")

   		if playerItems and playerGold then
   			sellItems(playerItems, playerGold)
   		end
   	end
   end
   