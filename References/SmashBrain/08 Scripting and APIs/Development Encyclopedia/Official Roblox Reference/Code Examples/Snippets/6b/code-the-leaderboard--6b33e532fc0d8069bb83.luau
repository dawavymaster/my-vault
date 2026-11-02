    local function onPlayerJoin(player)
      items.Parent = leaderstats

      -- Create the Spaces stat
      local spaces = Instance.new("IntValue")
      spaces.Name = "Spaces"
      spaces.Value = 2
      spaces.Parent = leaderstats
    end
   