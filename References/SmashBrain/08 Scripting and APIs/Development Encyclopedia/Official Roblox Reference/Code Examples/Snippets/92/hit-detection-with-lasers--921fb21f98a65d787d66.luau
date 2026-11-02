           hitPosition = tool.Handle.Position + directionVector
       end

       timeOfPreviousShot = tick()

       LaserRenderer.createLaser(tool.Handle, hitPosition)
   end
   