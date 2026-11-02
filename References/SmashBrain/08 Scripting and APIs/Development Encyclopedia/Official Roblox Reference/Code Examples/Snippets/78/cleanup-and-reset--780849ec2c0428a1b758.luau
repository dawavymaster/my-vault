   function MatchManager.cleanupMatch()
     playerManager.removeAllWeapons()
   end

   matchStart.Event:Connect(startTimer)
   matchEnd.Event:Connect(stopTimer)

   return MatchManager

   