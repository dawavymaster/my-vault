   local function startTimer()
   	print("Timer started")
   	myTimer:start(gameSettings.matchDuration)
   	myTimer.finished:Connect(timeUp)

   	while myTimer:isRunning() do
   		-- Adding +1 makes sure the timer display ends at 1 instead of 0.
   		timeLeft.Value = (myTimer:getTimeLeft() + 1) // 1
   		-- By not setting the time for wait, it offers more accurate looping
   		task.wait()
   	end
   end
   