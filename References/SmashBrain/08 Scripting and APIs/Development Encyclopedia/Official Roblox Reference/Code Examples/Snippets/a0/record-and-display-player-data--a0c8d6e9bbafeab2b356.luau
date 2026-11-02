   function PlayerData.getValue(player, key)
    return getData(player)[key]
   end

   function PlayerData.updateValue(player, key, updateFunction)
     local data = getData(player)
     local oldValue = data[key]
     local newValue = updateFunction(oldValue)

     data[key] = newValue
     return newValue
   end
   