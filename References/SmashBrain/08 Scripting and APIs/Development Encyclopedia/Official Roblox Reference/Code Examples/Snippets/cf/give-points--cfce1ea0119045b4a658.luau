   -- Loops through 3 colors, waiting between each color
   while true do
   	pointPart.Color = blue
   	task.wait(3)
   	pointPart.Color = green
   	task.wait(2)
   	pointPart.Color = red
   	task.wait(1)
   end
   