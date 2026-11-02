   if playerGold and playerSpaces and playerGold.Value >= upgradeCost then
      playerGold.Value -= upgradeCost
      playerSpaces.Value += newSpaces
   end
   