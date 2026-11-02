   if canHarvest then
     if canHarvest.Value == true and playerItems.Value < playerSpaces.Value then
       playerItems.Value += 1
       canHarvest.Value = false
     end
   end
   