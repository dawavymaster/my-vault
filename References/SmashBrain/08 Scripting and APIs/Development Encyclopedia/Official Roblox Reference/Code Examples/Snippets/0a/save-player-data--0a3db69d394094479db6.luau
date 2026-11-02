   local function onPlayerRemoving(player)
      local userId = player.UserId

      if playerGold[userId] then
         saveGold(userId, playerGold[userId])
      end
   end
	