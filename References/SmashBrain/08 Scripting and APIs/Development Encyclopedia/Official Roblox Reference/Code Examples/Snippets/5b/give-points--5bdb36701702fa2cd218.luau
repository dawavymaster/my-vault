   if currentColor == blue then
   	playerPoints.Value += smallPoints
   elseif currentColor == green then
   	playerPoints.Value += largePoints
   else
   	playerPoints.Value -= losePoints
   end

   pointPart:Destroy()
   