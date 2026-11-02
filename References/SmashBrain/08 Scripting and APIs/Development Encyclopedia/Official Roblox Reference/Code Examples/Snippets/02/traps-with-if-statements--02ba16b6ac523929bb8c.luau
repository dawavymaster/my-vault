   local trapPart = script.Parent

   local function onTouch(otherPart)
     local character = otherPart.Parent
     local humanoid = character:FindFirstChildWhichIsA("Humanoid")
   end
   trapPart.Touched:Connect(onTouch)
   