   -- Creating a new leaderboard
   local function setupLeaderboard(player)
     local leaderstats = Instance.new("Folder")
     -- 'leaderstats' is a reserved name Roblox recognizes for creating a leaderboard
     leaderstats.Name = "leaderstats"
     leaderstats.Parent = player
     return leaderstats
   end

   -- Creating a new leaderboard stat value
   local function setupStat(leaderstats, statName)
     local stat = Instance.new("IntValue")
     stat.Name = statName
     stat.Value = 0
     stat.Parent = leaderstats
     return stat
   end
   