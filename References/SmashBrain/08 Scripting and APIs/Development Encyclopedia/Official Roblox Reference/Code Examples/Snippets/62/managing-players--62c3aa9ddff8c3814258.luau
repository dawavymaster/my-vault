   -- Module Functions
   function PlayerManager.sendPlayersToMatch()
   	print("Sending players to match")
   end

   -- Events
   Players.PlayerAdded:Connect(onPlayerJoin)
   