    local function onPlayerJoin(player)
      gold.Parent = leaderstats

      -- Create the Items stat
      local items = Instance.new("IntValue")
      items.Name = "Items"
      items.Value = 0
      items.Parent = leaderstats
    end
   