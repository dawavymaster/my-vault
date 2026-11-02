   for playerKey, whichPlayer in Players:GetPlayers() do
   	table.insert(activePlayers, whichPlayer)
   	local spawnLocation = table.remove(arenaSpawns, 1)
   	preparePlayer(whichPlayer, spawnLocation)
   end
   