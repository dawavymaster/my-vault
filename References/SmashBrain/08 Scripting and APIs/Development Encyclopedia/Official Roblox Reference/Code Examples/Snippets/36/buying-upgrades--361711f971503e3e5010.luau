   local function giveUpgrade(player)
      print("Someone clicked the button")
      -- Get's the player's leaderboard to get other IntValues
      local playerStats = player:FindFirstChild("leaderstats")

      if playerStats then
         -- Gets the player's money and spaces to make changes
         local playerGold = playerStats:FindFirstChild("Gold")
         local playerSpaces = playerStats:FindFirstChild("Spaces")
      end
   end
   