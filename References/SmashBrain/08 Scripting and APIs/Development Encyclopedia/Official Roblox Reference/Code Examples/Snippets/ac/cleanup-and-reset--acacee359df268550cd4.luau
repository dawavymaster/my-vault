   function MatchManager.resetMatch()
   	playerManager.resetPlayers()
   end

   matchStart.Event:Connect(startTimer)
   matchEnd.Event:Connect(stopTimer)

   return MatchManager
   