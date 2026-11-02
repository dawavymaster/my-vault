   -- Module Functions
   function MatchManager.prepareGame()
   	playerManager.sendPlayersToMatch()
   end

   matchStart.Event:Connect(startTimer)

   return MatchManager
   