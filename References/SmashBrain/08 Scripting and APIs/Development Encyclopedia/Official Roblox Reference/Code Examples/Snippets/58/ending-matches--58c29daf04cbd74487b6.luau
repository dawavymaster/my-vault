   -- Values
   local displayValues = ReplicatedStorage:WaitForChild("DisplayValues")
   local timeLeft = displayValues:WaitForChild("TimeLeft")

   -- Creates a new timer object to be used to keep track of match time.
   local myTimer = timer.new()

   -- Local Functions
   local function timeUp()
   	matchEnd:Fire(gameSettings.endStates.TimerUp)
   end
   