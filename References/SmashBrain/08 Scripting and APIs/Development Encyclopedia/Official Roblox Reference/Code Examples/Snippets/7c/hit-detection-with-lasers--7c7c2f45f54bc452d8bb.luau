   function LaserRenderer.createLaser(toolHandle, endPosition)
   	local startPosition = toolHandle.Position

   	local laserDistance = (startPosition - endPosition).Magnitude
   	local laserCFrame = CFrame.lookAt(startPosition, endPosition) * CFrame.new(0, 0, -laserDistance / 2)
   end
   