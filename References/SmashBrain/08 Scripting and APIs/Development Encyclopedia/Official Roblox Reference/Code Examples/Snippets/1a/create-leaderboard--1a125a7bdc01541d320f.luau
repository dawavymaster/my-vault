   local function saveGold(player, value)
     local userId = player.UserId
    
     local success, err = pcall(function()
       goldStore:SetAsync(userId, value)
      
       leaderboardStore:SetAsync(tostring(userId), value)
     end)
     if not success then
       warn("Could not save gold for", player.Name, ":", err)
     end
   end
   