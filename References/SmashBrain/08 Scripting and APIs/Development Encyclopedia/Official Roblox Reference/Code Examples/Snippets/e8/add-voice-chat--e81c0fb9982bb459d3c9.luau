   local Players = game:GetService("Players")
   local muteAll = false

   local function toggleMuteAll()
	   muteAll = not muteAll
	   for _, player in Players:GetPlayers() do
		   local device : AudioDeviceInput = player:FindFirstChild("AudioDeviceInput")
		   if not device then
			   continue
		   end
		   device.Muted = muteAll
	   end
   end

   while true do
	   task.wait(15) -- every 15 seconds
	   toggleMuteAll() -- either allow people to speak, or prevent them from speaking
   end
   