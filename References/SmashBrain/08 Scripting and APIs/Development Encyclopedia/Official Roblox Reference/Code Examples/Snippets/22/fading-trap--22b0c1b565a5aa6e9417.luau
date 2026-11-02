   local platform = script.Parent

   local function fade()
   	for count = 1, 10 do
   		platform.Transparency = count / 10
   		task.wait(0.1)
   	end
   end

   platform.Touched:Connect(fade)
   