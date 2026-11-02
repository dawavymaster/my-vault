   local trap = script.Parent

   local function onTouch(objectTouched)
       print("Something touched the trap")
   end

   -- Connect the function to the Touched event
   trap.Touched:Connect(onTouch)
   