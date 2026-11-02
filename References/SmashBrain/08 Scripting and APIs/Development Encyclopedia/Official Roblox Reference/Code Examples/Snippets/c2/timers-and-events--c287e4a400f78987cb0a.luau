   local myTimer = timer.new()

   -- Local Functions
   local function timeUp()
   	print("Time is up!")
   end

   -- Module Functions
   function MatchManager.prepareGame()
   	playerManager.sendPlayersToMatch()
   end

   return MatchManager
   