   while true do
   	repeat
   		task.wait(gameSettings.intermissionDuration)
   		print("Restarting intermission")
   	until #Players:GetPlayers() >= gameSettings.minimumPlayers

   	print("Intermission over")
   	task.wait(gameSettings.transitionTime)

   	matchManager.prepareGame()
   	-- Placeholder wait for the length of the game.
   	matchEnd.Event:Wait()
   end
   