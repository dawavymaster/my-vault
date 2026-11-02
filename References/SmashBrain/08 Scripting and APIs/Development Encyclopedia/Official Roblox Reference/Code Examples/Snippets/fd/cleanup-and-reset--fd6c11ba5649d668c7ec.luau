   local endStatus = matchManager.getEndStatus(endState)
   displayManager.updateStatus(endStatus)

   task.wait(gameSettings.transitionTime)
   