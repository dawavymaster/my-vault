   -- Events
   local events = ServerStorage:WaitForChild("Events")
   local matchEnd = events:WaitForChild("MatchEnd")

   while true do
   	displayManager.updateStatus("Waiting for Players")

   	repeat
   		print("Starting intermission")
   		task.wait(gameSettings.intermissionDuration)
   	until #Players:GetPlayers() >= gameSettings.minimumPlayers

   	task.wait(gameSettings.transitionTime)

   	matchManager.prepareGame()
   	matchEnd.Event:Wait()
   end
   