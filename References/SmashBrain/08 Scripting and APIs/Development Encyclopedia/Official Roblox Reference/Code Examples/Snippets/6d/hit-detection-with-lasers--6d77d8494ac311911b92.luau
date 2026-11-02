           hitPosition = tool.Handle.Position + directionVector
       end

       timeOfPreviousShot = tick()

       eventsFolder.LaserFired:FireServer(hitPosition)
       LaserRenderer.createLaser(tool.Handle, hitPosition)
   end
   