   local function onTouch(partTouched)
     local canHarvest = partTouched.Parent:FindFirstChild("CanHarvest")
     if canHarvest then
       if canHarvest.Value == true and playerItems.Value < playerSpaces.Value then

       end
     end
   end
   