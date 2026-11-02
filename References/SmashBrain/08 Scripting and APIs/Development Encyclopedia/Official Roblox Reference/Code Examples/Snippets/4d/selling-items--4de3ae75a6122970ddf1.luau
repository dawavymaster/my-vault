   local function sellItems(playerItems, playerGold)
   	local totalSell = playerItems.Value * 100
   	-- Add how much the player earns to their money
   	playerGold.Value += totalSell
   end
   