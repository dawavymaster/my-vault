   local function onTouch(partTouched)
     local canHarvest = partTouched:FindFirstChild("CanHarvest")
     if canHarvest then
       print("Found an item")
     end
   end

   toolPart.Touched:Connect(onTouch)
   