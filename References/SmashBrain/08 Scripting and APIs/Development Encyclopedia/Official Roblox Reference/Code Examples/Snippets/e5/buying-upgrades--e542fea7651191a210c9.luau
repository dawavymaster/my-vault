   local function giveUpgrade(player)
      local playerStats = player:FindFirstChild("leaderstats")

      if playerStats then
         local playerGold = playerStats:FindFirstChild("Gold")
         local playerSpaces = playerStats:FindFirstChild("Spaces")

         -- Checks if player has enough money to afford the upgrade
         if playerGold and playerSpaces and playerGold.Value >= upgradeCost then

         end
      end
   end
   