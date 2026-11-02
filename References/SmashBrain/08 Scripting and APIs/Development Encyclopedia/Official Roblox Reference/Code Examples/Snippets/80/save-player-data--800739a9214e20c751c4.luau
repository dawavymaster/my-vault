   coroutine.wrap(function()
      while player.Parent do
         task.wait(AUTOSAVE_INTERVAL)

         if playerGold[userId] then
            print("[AUTOSAVE] Saving", playerGold[userId], "gold for", player.Name)
            saveGold(userId, playerGold[userId])
         end
      end
   end)()
	