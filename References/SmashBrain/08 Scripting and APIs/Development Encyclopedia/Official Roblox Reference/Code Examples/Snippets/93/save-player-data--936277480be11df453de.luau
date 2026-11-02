   local function saveGold(userId, value)
      local success, err = pcall(function()
         -- `userId` is the unique ID of the player
         -- `value` is the amount of gold to save for that player
         goldStore:SetAsync(userId, value)
      end)
      if not success then
         warn("[SAVE ERROR] Could not save gold for", userId, ":", err)
      end
   end
   