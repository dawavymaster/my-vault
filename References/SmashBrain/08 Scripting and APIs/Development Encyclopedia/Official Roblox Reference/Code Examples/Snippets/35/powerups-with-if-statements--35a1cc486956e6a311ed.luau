   local speedBoost = script.Parent

   local function onTouch(otherPart)
   	print("Something touched speedBoost")
   end

   speedBoost.Touched:Connect(onTouch)
   