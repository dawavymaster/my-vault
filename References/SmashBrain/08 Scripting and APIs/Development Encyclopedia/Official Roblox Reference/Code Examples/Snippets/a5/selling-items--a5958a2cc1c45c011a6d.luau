   local Players = game:GetService("Players")

   local function onTouch(partTouched)
   	local character = partTouched.Parent
   	local player = Players:GetPlayerFromCharacter(character)
   	if player then
   		-- Gets the player's leaderboard. Needed to get items and money
   		local playerStats = player:FindFirstChild("leaderstats")

   		if playerStats then
   			-- Gets the player's items and money
   			local playerItems = playerStats:FindFirstChild("Items")
   			local playerGold = playerStats:FindFirstChild("Gold")

   			print("A player touched sellPart")
   		end
   	end
   end

   sellPart.Touched:Connect(onTouch)
   