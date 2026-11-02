   function PlayerManager.resetPlayers()
   	for playerKey, whichPlayer in activePlayers do
   		respawnPlayerInLobby(whichPlayer)
   	end
   end

   -- Events
   Players.PlayerAdded:Connect(onPlayerJoin)

   return PlayerManager
   