   local function startTimer()
      timerActive = true
      bridge.Transparency = 0
      bridge.CanCollide = true

      -- For loop that counts down from timerDuration
      for count = timerDuration, 0, -1 do
         timerText.Text = count
         task.wait(1)
      end

      -- Make the bridge not walkable
      bridge.Transparency = 0.8
      bridge.CanCollide = false
   end
   