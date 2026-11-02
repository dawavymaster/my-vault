   if canHarvest.Value == true and playerItems.Value < playerSpaces.Value then
     playerItems.Value += 1
     canHarvest.Value = false
     partTouched.Transparency = 1
     partTouched.CanCollide = false
     task.wait(5)
   end
   