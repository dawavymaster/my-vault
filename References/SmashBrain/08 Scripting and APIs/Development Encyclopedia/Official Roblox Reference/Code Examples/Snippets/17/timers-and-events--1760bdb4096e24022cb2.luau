   local gameSettings = require(moduleScripts:WaitForChild("GameSettings"))
   local timer = require(moduleScripts:WaitForChild("Timer"))

   -- Creates a new timer object to be used to keep track of match time.
   local myTimer = timer.new()
   