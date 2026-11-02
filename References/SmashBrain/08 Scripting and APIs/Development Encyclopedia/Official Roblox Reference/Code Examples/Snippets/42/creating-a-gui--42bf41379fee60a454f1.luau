   -- Module Functions
   function DisplayManager.updateStatus(newStatus)
   	status.Value = newStatus
   end

   playersLeft.Changed:Connect(updateRoundStatus)
   timeLeft.Changed:Connect(updateRoundStatus)

   return DisplayManager
   