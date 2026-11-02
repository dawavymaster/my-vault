   while true do
     displayManager.updateStatus("Waiting for Players")

     repeat
       task.wait(gameSettings.intermissionDuration)
     until #Players:GetPlayers() >= gameSettings.minimumPlayers

     displayManager.updateStatus("Get ready!")
     task.wait(gameSettings.transitionTime)

     matchManager.prepareGame()
     local endState = matchEnd.Event:Wait()

     local endStatus = matchManager.getEndStatus(endState)
     displayManager.updateStatus(endStatus)

     matchManager.cleanupMatch()
     task.wait(gameSettings.transitionTime)

     matchManager.resetMatch()
   end
   