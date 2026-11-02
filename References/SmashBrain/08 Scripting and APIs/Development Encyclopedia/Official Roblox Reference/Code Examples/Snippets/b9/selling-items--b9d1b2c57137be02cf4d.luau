   local function sellItems(playerItems, playerGold)
   	local totalSell = playerItems.Value * 100
   	playerGold.Value += totalSell
   	playerItems.Value = 0
   end
   