       local weaponRaycastResult = workspace:Raycast(tool.Handle.Position, directionVector, weaponRaycastParams)

       -- Check if any objects were hit between the start and end position
       local hitPosition
       if weaponRaycastResult then
           hitPosition = weaponRaycastResult.Position
       else
           -- Calculate the end position based on maximum laser distance
           hitPosition = tool.Handle.Position + directionVector
       end
   end
   