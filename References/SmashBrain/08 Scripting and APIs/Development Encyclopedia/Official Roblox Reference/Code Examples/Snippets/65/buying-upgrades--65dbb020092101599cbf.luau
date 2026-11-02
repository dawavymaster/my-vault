   if playerGold and playerSpaces and playerGold.Value >= upgradeCost then
      -- Subtract the item's cost from the player's money
      playerGold.Value -= upgradeCost
   end
   