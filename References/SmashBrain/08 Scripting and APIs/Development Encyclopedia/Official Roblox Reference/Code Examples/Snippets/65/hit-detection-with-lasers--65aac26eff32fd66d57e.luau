       laserPart.Parent = workspace

       -- Add laser beam to the Debris service to be removed & cleaned up
       Debris:AddItem(laserPart, SHOT_DURATION)

       -- Play the weapon's shooting sound
       local shootingSound = toolHandle:FindFirstChild("Activate")
       if shootingSound then
           shootingSound:Play()
       end
   end
   