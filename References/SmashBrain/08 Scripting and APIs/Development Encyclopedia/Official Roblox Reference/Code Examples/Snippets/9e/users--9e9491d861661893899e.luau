local key = ("player_%d"):format(player.User.Id)
PlayerDataStore:SetAsync(key, data)
