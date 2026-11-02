       local targetDirection = (mouseLocation - tool.Handle.Position).Unit

       -- The direction to fire the weapon, multiplied by a maximum distance
       local directionVector = targetDirection * MAX_LASER_DISTANCE
   end
   