   local function defaultPlayerData()
     return {
       [PlayerData.COIN_KEY_NAME] = 0
     }
   end

   local function getData(player)
     local data = playerData[tostring(player.UserId)] or defaultPlayerData()
     playerData[tostring(player.UserId)] = data
     return data
   end
   