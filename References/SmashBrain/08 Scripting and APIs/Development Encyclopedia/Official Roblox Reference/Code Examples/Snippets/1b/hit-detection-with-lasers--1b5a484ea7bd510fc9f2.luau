           -- Calculate the end position based on maximum laser distance
           hitPosition = tool.Handle.Position + directionVector
       end

       LaserRenderer.createLaser(tool.Handle, hitPosition)
   end
   