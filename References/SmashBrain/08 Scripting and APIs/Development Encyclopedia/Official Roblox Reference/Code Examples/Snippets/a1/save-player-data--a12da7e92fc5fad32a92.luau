   local function onPlayerAdded(player)
      local userId = player.UserId

      local success, storedGold = pcall(function()
         return goldStore:GetAsync(userId)
      end)

      if success then
         local currentGold = storedGold or 0
         playerGold[userId] = currentGold

         uiEvent:FireClient(player, {
            gold = currentGold,
            doTween = false,
            showAlert = not success
         })
      else
         uiEvent:FireClient(player, { showAlert = true })
         warn("Could not load gold for", player.Name)
      end
   end
   