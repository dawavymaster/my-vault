   finishLine.Touched:Connect(partTouched)

   while raceActive == true do
      task.wait(1)
      timePassed += 1
      print(timePassed)
   end
   