   while true do
      -- Make a part disappear from the array in order
   	for partIndex = 1, #pathArray  do
   		task.wait(VANISH_RATE)
   		local whichPart = pathArray[partIndex]
   		whichPart.CanCollide = false
   		whichPart.Transparency = 1
   	end

   	-- Wait for a second before making the path reappear
   	task.wait(1)

   	-- Reset the path by making all parts walkable again
   	for partIndex = 1, #pathArray do
   		local whichPart = pathArray[partIndex]
   		whichPart.CanCollide = true
   		whichPart.Transparency = 0
   	end
   end
   