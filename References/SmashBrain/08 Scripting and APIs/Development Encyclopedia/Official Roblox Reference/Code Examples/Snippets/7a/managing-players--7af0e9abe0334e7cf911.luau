   function PlayerManager.sendPlayersToMatch()
   	local arenaSpawns = spawnLocations:GetChildren()

   	for playerKey, whichPlayer in Players:GetPlayers() do
   		table.insert(activePlayers, whichPlayer)
   	end
   end
   